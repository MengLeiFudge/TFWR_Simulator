using System.Diagnostics;
using System.Reflection;
using System.Text.Json.Nodes;

public static class SimulationSupervisor
{
    private const int SeedsPerWorker = 8;

    public static async Task<JsonObject> Run(SimulationOptions options)
    {
        var clock = Stopwatch.StartNew();
        var reports = new JsonObject[options.Seeds.Length];
        int lanes = Math.Min(options.Jobs, reports.Length);
        await Task.WhenAll(Enumerable.Range(0, lanes).Select(async lane =>
        {
            var indices = Enumerable.Range(0, reports.Length).Where(i => i % lanes == lane);
            foreach (int[] chunk in indices.Chunk(options.SyntaxOnly ? 1 : SeedsPerWorker))
            {
                int next = 0;
                while (next < chunk.Length)
                {
                    double remaining = options.WallSeconds - clock.Elapsed.TotalSeconds;
                    if (remaining <= 0)
                    {
                        foreach (int i in chunk[next..])
                            reports[i] = Failure(options.Seeds[i], "not_started", "Shared wall budget exhausted");
                        break;
                    }
                    int[] seeds = chunk[next..].Select(i => options.Seeds[i]).ToArray();
                    JsonObject[] results = await RunWorker(options, seeds, remaining);
                    foreach (JsonObject result in results) reports[chunk[next++]] = result;
                }
            }
        }));
        if (reports.Length == 1)
        {
            reports[0]["shared_wall_limit"] = options.WallSeconds;
            return reports[0];
        }
        return new JsonObject
        {
            ["backend"] = "csharp-native", ["kind"] = "seed_batch", ["wall_seconds"] = clock.Elapsed.TotalSeconds,
            ["shared_wall_limit"] = options.WallSeconds,
            ["reports"] = new JsonArray(reports.Select(r => (JsonNode)r).ToArray())
        };
    }

    private static async Task<JsonObject[]> RunWorker(SimulationOptions options, int[] seeds, double seconds)
    {
        string executable = Environment.ProcessPath ?? throw new InvalidOperationException("Cannot locate the simulator process");
        var start = new ProcessStartInfo(executable)
        {
            UseShellExecute = false, CreateNoWindow = true, RedirectStandardOutput = true, RedirectStandardError = true,
            StandardOutputEncoding = System.Text.Encoding.UTF8, StandardErrorEncoding = System.Text.Encoding.UTF8
        };
        if (Path.GetFileNameWithoutExtension(executable).Equals("dotnet", StringComparison.OrdinalIgnoreCase))
            start.ArgumentList.Add(Assembly.GetExecutingAssembly().Location);
        foreach (string arg in options.WorkerArguments(seeds, seconds)) start.ArgumentList.Add(arg);
        using var process = Process.Start(start) ?? throw new InvalidOperationException("Cannot start simulation worker");
        var errors = new List<string>();
        Task errorPump = Task.Run(async () =>
        {
            while (await process.StandardError.ReadLineAsync() is string line)
            {
                if (errors.Count < 20) errors.Add(line);
                if (line.StartsWith("progress ", StringComparison.Ordinal)) Console.Error.WriteLine($"worker={seeds[0]} {line}");
            }
        });
        var results = new List<JsonObject>(seeds.Length);
        using var timeout = new CancellationTokenSource(TimeSpan.FromSeconds(seconds + 1));
        string reason = "worker_error";
        string? error = null;
        JsonObject? startupFailure = null;
        bool recycle = false;
        try
        {
            if (seeds.Length == 1)
            {
                string text = await process.StandardOutput.ReadToEndAsync(timeout.Token);
                await process.WaitForExitAsync(timeout.Token);
                var report = ParseReport(text);
                report["worker_exit_code"] = process.ExitCode;
                return [report];
            }
            while (results.Count < seeds.Length && await process.StandardOutput.ReadLineAsync(timeout.Token) is string line)
            {
                var report = ParseReport(line);
                if (report["seed"] == null && report["error"] != null && results.Count == 0)
                {
                    startupFailure = report;
                    break;
                }
                if (report["seed"]?.GetValue<int>() != seeds[results.Count])
                    throw new InvalidDataException("Worker report seed does not match the input order");
                report["worker_exit_code"] = report["error"] != null ? 1 : 0;
                recycle = report.Remove("worker_recycle");
                results.Add(report);
                if (recycle) break;
            }
            await process.WaitForExitAsync(timeout.Token);
        }
        catch (OperationCanceledException)
        {
            reason = "hard_timeout";
            error = "Worker exceeded the wall budget; no complete state snapshot";
        }
        catch (Exception ex) when (ex is System.Text.Json.JsonException or InvalidDataException or InvalidOperationException)
        {
            error = ex.Message;
        }
        finally
        {
            if (!process.HasExited) process.Kill(entireProcessTree: true);
            await process.WaitForExitAsync();
            await errorPump;
        }
        if (startupFailure != null)
            return seeds.Select(seed => Failure(seed, startupFailure["stop_reason"]!.GetValue<string>(), startupFailure["error"]!.GetValue<string>())).ToArray();
        if (!recycle && results.Count < seeds.Length)
            results.Add(Failure(seeds[results.Count], reason, error ?? string.Join("\n", errors.Append("Missing worker report"))));
        return results.ToArray();
    }

    private static JsonObject ParseReport(string text) => JsonNode.Parse(text)?.AsObject()
        ?? throw new InvalidDataException("Empty worker report");

    internal static JsonObject Failure(int seed, string reason, string message) => new()
    {
        ["backend"] = "csharp-native", ["seed"] = seed, ["stop_reason"] = reason,
        ["error"] = message, ["state_complete"] = false, ["worker_exit_code"] = 1
    };
}
