using System.Diagnostics;
using System.Text.Json;
using System.Text.Json.Nodes;

public static class SimulationWorker
{
    public sealed class Batch(SimulationOptions options, double validationSeconds, GameVersionGuard.Fingerprint gameVersion)
    {
        private readonly Dictionary<string, Workspace.Source> sources = new(StringComparer.Ordinal);
        private SimulationScenario? scenario;
        private string? assemblyHash;
        private string? resourcesHash;
        private bool first = true;

        public JsonObject Run(int seed)
        {
            var watch = Stopwatch.StartNew();
            double validation = first ? validationSeconds : 0;
            first = false;
            if (assemblyHash == null)
            {
                string dataPath = Path.Combine(AppContext.BaseDirectory, "data", "assets.json");
                AssetLoader.Load(dataPath);
                resourcesHash = Hash(dataPath);
                assemblyHash = Hash(typeof(SimulationWorker).Assembly.Location);
            }

            // Only assets, text and tokens persist. The game mutates syntax nodes while executing.
            MainSim.Inst = new MainSim();
            Achievements.Unlocked.Clear();
            GroundData.defaultGround = default;
            BufferedCryptoRandom.ResetInstances();
            var workspace = MainSim.Inst.workspace;
            Node syntax = workspace.Load(options.Script, options.WorkerBatch ? sources : null);
            string? output = options.SeedOutput(options.Output, seed);
            string? trace = options.SeedOutput(options.Trace, seed);
            string? profile = options.SeedOutput(options.HotSpots, seed);
            string? barrier = options.SeedOutput(options.BarrierTrace, seed);
            if (new[] { options.Output, options.Trace, options.HotSpots, options.BarrierTrace, output, trace, profile, barrier }
                .Any(path => path != null && workspace.SourceHashes.ContainsKey(path)))
                throw new ArgumentException("Diagnostic outputs cannot overwrite a source module");
            if (options.SyntaxOnly)
                return JsonSerializer.SerializeToNode(new { backend = "csharp-native", stop_reason = "syntax_valid", script = options.Script,
                    dependencies = workspace.SourceHashes, wall_seconds = watch.Elapsed.TotalSeconds, error = (string?)null })!.AsObject();
            scenario ??= SimulationScenario.Load(options.Scenario, options.Preset, options.Leaderboard, options.Save, options.Items, options.Unlocks);
            return RunRound(options, seed, watch, validation, scenario, syntax, workspace, assemblyHash, resourcesHash!, gameVersion, trace, profile, barrier);
        }

        private static string Hash(string path) => Convert.ToHexStringLower(
            System.Security.Cryptography.SHA256.HashData(File.ReadAllBytes(path)));
    }

    private static JsonObject RunRound(SimulationOptions options, int seed, Stopwatch watch, double validation,
        SimulationScenario scenario, Node syntax, Workspace workspace, string assemblyHash, string resourcesHash,
        GameVersionGuard.Fingerprint gameVersion, string? trace, string? profile, string? barrierPath)
    {
        double[] initial = (double[])scenario.Items.items.Clone();
        var runner = new HeadlessRunner();
        var oracle = options.HasCounterfactual ? new Counterfactual(options.ActionCosts, options.PollRipe, options.VmScale, options.VmScaleSpec) : null;
        using var barrier = barrierPath != null ? new BarrierTrace(barrierPath, seed, options.Script) : null;
        using var monitor = new SimulationMonitor(watch, options.WallSeconds, options.MaxCalls, options.MaxNodes, trace, profile, oracle, barrier);
        SimulationMonitor.Current = monitor;
        var sim = scenario.Create(runner, seed, options.Size, options.LeaderboardRandom == "seeded");
        var farm = sim.farm;
        var initialState = new
        {
            width = farm.grid.WorldSize.x, height = farm.grid.WorldSize.y,
            unlocks = ResourceManager.GetAllUnlocks().ToDictionary(u => u.unlockName, u => farm.NumUnlocked(u)),
            items = ResourceManager.GetAllItems().ToDictionary(x => x.itemName, x => initial[x.itemId])
        };
        var execution = new Execution(sim, syntax, 1);
        double prepared = watch.Elapsed.TotalSeconds;
        sim.StartProgramExecution(execution);
        var goal = Duration.FromSeconds(options.GameSeconds);
        object gate = new();
        double nextProgress = 2;
        long steps = 0;
        string? internalError = null;
        try
        {
            while (sim.IsExecuting() && sim.CurrentTime < goal && !sim.Paused && watch.Elapsed.TotalSeconds < options.WallSeconds)
            {
                sim.RunNextStep(goal, gate);
                steps++;
                if (watch.Elapsed.TotalSeconds >= nextProgress)
                {
                    Console.Error.WriteLine($"progress game={sim.CurrentTime.Seconds:F6}s wall={watch.Elapsed.TotalSeconds:F2}s calls={monitor.CallCount}");
                    nextProgress = watch.Elapsed.TotalSeconds + 2;
                }
            }
        }
        catch (Exception ex) { internalError = ex.ToString(); }
        double executed = watch.Elapsed.TotalSeconds;
        string? error = monitor.LimitReason != null ? null : internalError ?? runner.Logger.Error;
        string reason = monitor.LimitReason ?? (error != null ? "error" : !sim.IsExecuting() ? "finished" : sim.CurrentTime >= goal ? "game_time_limit" : sim.Paused ? "paused" : "wall_time_limit");
        bool stateComplete = error == null && monitor.LimitReason == null;
        double elapsed = sim.CurrentTime.Seconds;
        bool validRate = stateComplete && elapsed > 0;
        var inventory = ResourceManager.GetAllItems().ToDictionary(x => x.itemName, x => farm.Items.items[x.itemId]);
        var net = ResourceManager.GetAllItems().ToDictionary(x => x.itemName, x => farm.Items.items[x.itemId] - initial[x.itemId]);
        var grid = farm.grid;
        monitor.WriteProfile(sim, stateComplete, workspace.SourceHashes);
        var report = new
        {
            schema_version = 1, backend = "csharp-native", kind = options.HasCounterfactual ? "counterfactual" : "local_prediction",
            script = options.Script, seed, preset = scenario.Preset,
            leaderboard = scenario.Leaderboard?.leaderboardName,
            random_mode = scenario.Leaderboard == null ? "seeded_simulate" : options.LeaderboardRandom == "game" ? "game_leaderboard_random" : "seeded_leaderboard_screening",
            dependencies = workspace.SourceHashes, input_hashes = scenario.InputHashes,
            scenario_parameters = new { world_size_override = options.Size, item_overrides = options.Items, unlock_overrides = options.Unlocks },
            goal = scenario.Goal,
            leaderboard_has_overrides = scenario.Leaderboard == null ? (bool?)null : scenario.HasOverrides || options.Size > 0,
            leaderboard_goal = scenario.Leaderboard == null ? null : new
            {
                items = ResourceManager.GetAllItems().Where(x => scenario.Leaderboard.goalItems.items[x.itemId] > 0)
                    .ToDictionary(x => x.itemName, x => scenario.Leaderboard.goalItems.items[x.itemId]),
                unlock = scenario.Leaderboard.leaderboardType != LeaderboardType.reset ? null
                    : scenario.Leaderboard.dlc == Platforms.EDlcType.Mining ? "underground_leaderboard" : "leaderboard"
            },
            assembly_sha256 = assemblyHash, resources_sha256 = resourcesHash,
            game_assemblies = gameVersion.Assemblies, game_build_id = gameVersion.SteamBuildId,
            diagnostics = new { trace = trace != null, hot_spots = profile != null, barrier_trace = barrierPath != null },
            barrier_trace = barrierPath,
            counterfactual = options.HasCounterfactual,
            counterfactual_rules = options.HasCounterfactual ? options.CounterfactualRules : null,
            counterfactual_hits = oracle?.Hits,
            initial_state = initialState,
            stop_reason = reason, state_complete = stateComplete,
            goal_reached = scenario.GoalReached(farm),
            game_seconds = sim.CurrentTime.Seconds, nanoseconds = sim.CurrentTime.nanoseconds,
            world_nanoseconds = sim.CurrentTime.nanoseconds,
            wall_seconds = watch.Elapsed.TotalSeconds, steps, interpreter_nodes = monitor.NodeCount,
            api_calls = monitor.Calls, api_ticks = monitor.ApiTicks, total_calls = monitor.CallCount,
            hot_spots = profile,
            inventory, net_inventory = net,
            efficiency = new
            {
                elapsed_game_seconds = elapsed, valid = validRate,
                items = net.ToDictionary(p => p.Key, p => new
                {
                    net_change = p.Value, net_per_game_second = validRate ? p.Value / elapsed : (double?)null
                })
            },
            state = new
            {
                width = grid.WorldSize.x, height = grid.WorldSize.y,
                unlocks = ResourceManager.GetAllUnlocks().ToDictionary(u => u.unlockName, u => farm.NumUnlocked(u.unlockName)),
                used_power = farm.UsedPower,
                drones = farm.drones.Where(d => d != null).Select(d => new { id = d.DroneId, x = d.pos.x, y = d.pos.y, depth = d.depth, hover = d.fleightHeight, hat = d.hat.hatSO.hatName }).ToArray(),
                cells = grid.cells.Select(c => new { depth = c.depth, water = c.waterVolume, entity = c.entity?.objectSO.objectName }).ToArray()
            },
            depths = grid.cells.Select(c => c.depth).ToArray(),
            messages = runner.Logger.Messages, output_dropped = runner.Logger.Dropped, error,
            limits = new { game_seconds = options.GameSeconds, wall_seconds = options.WallSeconds, api_calls = options.MaxCalls, nodes = options.MaxNodes },
            achievement_verification = "not_recorded"
        };
        var result = JsonSerializer.SerializeToNode(report)!.AsObject();
        result["wall_phases"] = new JsonObject
        {
            ["validation"] = validation, ["prepare"] = prepared, ["execute"] = executed - prepared,
            ["report"] = watch.Elapsed.TotalSeconds - executed
        };
        return result;
    }
}
