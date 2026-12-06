using System.Security.Cryptography;
using System.Text.Json;
using System.Text.RegularExpressions;

public sealed class GameVersionMismatchException : Exception
{
    public GameVersionMismatchException(string message) : base(message) { }
}

/// <summary>每次启动无界面模拟器时核对本机游戏 DLL、反编译清单、Native 源码与资源表指纹。</summary>
public static class GameVersionGuard
{
    public sealed record Fingerprint(string? SteamBuildId, IReadOnlyDictionary<string, string> Assemblies);

    public static Fingerprint EnsureUpToDate()
    {
        string? repoRoot = FindRepoRoot();
        string assetsPath = Path.Combine(AppContext.BaseDirectory, "data", "assets.json");
        var issues = new List<string>();
        string? recordedBuild = null;
        string? installedBuild = null;

        Dictionary<string, (string AssemblySha, string SourceSha)> manifestAssemblies = new(StringComparer.OrdinalIgnoreCase);
        if (repoRoot != null)
        {
            string manifestPath = Path.Combine(repoRoot, "references", "DecompiledSource", "source-manifest.json");
            if (!File.Exists(manifestPath))
            {
                issues.Add($"缺少反编译清单: {manifestPath}");
            }
            else
            {
                using var doc = JsonDocument.Parse(File.ReadAllText(manifestPath));
                if (doc.RootElement.TryGetProperty("steam_build_id", out var buildEl) && buildEl.ValueKind == JsonValueKind.String)
                {
                    recordedBuild = buildEl.GetString();
                }
                if (doc.RootElement.TryGetProperty("assemblies", out var arr) && arr.ValueKind == JsonValueKind.Array)
                {
                    foreach (var item in arr.EnumerateArray())
                    {
                        string? name = item.TryGetProperty("assembly", out var a) ? a.GetString() : null;
                        string? asha = item.TryGetProperty("assembly_sha256", out var s1) ? s1.GetString() : null;
                        string? ssha = item.TryGetProperty("source_sha256", out var s2) ? s2.GetString() : null;
                        if (!string.IsNullOrEmpty(name) && !string.IsNullOrEmpty(asha) && !string.IsNullOrEmpty(ssha))
                        {
                            manifestAssemblies[name] = (asha, ssha);
                        }
                    }
                }
            }

            string nativeSourcePath = Path.Combine(repoRoot, "local_simulator", "headless", "Native", "source.json");
            if (!File.Exists(nativeSourcePath))
            {
                issues.Add($"缺少 Native 源码清单: {nativeSourcePath}");
            }
            else if (manifestAssemblies.TryGetValue("Core.dll", out var coreEntry))
            {
                using var nativeDoc = JsonDocument.Parse(File.ReadAllText(nativeSourcePath));
                string? nativeCore = nativeDoc.RootElement.TryGetProperty("Core", out var c) ? c.GetString() : null;
                if (!string.Equals(nativeCore, coreEntry.SourceSha, StringComparison.OrdinalIgnoreCase))
                {
                    issues.Add($"Native/source.json Core ({ShortHash(nativeCore)}) ≠ source-manifest.json ({ShortHash(coreEntry.SourceSha)})");
                }
            }
        }

        Dictionary<string, string> assetAssemblies = new(StringComparer.OrdinalIgnoreCase);
        if (!File.Exists(assetsPath))
        {
            issues.Add($"缺少模拟器资源表: {assetsPath}");
        }
        else
        {
            using var assetsDoc = JsonDocument.Parse(File.ReadAllText(assetsPath));
            if (assetsDoc.RootElement.TryGetProperty("source_assemblies", out var srcAsm) && srcAsm.ValueKind == JsonValueKind.Object)
            {
                foreach (var prop in srcAsm.EnumerateObject())
                {
                    string? hash = prop.Value.GetString();
                    if (!string.IsNullOrEmpty(hash))
                    {
                        assetAssemblies[prop.Name] = hash;
                    }
                }
            }
        }

        string? gameRoot = ResolveConfiguredGameRoot(repoRoot);
        if (!string.IsNullOrEmpty(gameRoot))
        {
            installedBuild = ReadSteamBuildId(gameRoot);
            string managedDir = Path.Combine(gameRoot, "TheFarmerWasReplaced_Data", "Managed");
            if (!Directory.Exists(managedDir))
            {
                issues.Add($"未找到本机游戏 Managed 目录: {managedDir}");
            }
            else
            {
                foreach (string name in new[] { "Core.dll", "Utils.dll" })
                {
                    string dllPath = Path.Combine(managedDir, name);
                    if (!File.Exists(dllPath))
                    {
                        issues.Add($"缺少本机游戏程序集: {dllPath}");
                        continue;
                    }
                    string actualSha = ComputeSha256(dllPath);
                    if (assetAssemblies.TryGetValue(name, out string? assetSha))
                    {
                        if (!string.Equals(actualSha, assetSha, StringComparison.OrdinalIgnoreCase))
                        {
                            issues.Add($"{name}: 本机 {ShortHash(actualSha)} ≠ 模拟器 assets.json {ShortHash(assetSha)}");
                        }
                    }
                    else
                    {
                        issues.Add($"模拟器 assets.json 未记录 {name} 的源哈希");
                    }

                    if (name == "Core.dll" && manifestAssemblies.TryGetValue(name, out var mf))
                    {
                        if (!string.Equals(actualSha, mf.AssemblySha, StringComparison.OrdinalIgnoreCase))
                        {
                            issues.Add($"{name}: 本机 {ShortHash(actualSha)} ≠ 反编译清单 {ShortHash(mf.AssemblySha)}");
                        }
                    }
                }

                string asmCSharpPath = Path.Combine(managedDir, "Assembly-CSharp.dll");
                if (File.Exists(asmCSharpPath) && manifestAssemblies.TryGetValue("Assembly-CSharp.dll", out var acEntry))
                {
                    string actualAc = ComputeSha256(asmCSharpPath);
                    if (!string.Equals(actualAc, acEntry.AssemblySha, StringComparison.OrdinalIgnoreCase))
                    {
                        issues.Add($"Assembly-CSharp.dll: 本机 {ShortHash(actualAc)} ≠ 反编译清单 {ShortHash(acEntry.AssemblySha)}");
                    }
                }
            }
        }

        if (issues.Count > 0)
        {
            string buildInfo = (installedBuild, recordedBuild) switch
            {
                (not null, not null) => $"（本机 Steam 构建 {installedBuild}，记录构建 {recordedBuild}）",
                (not null, null) => $"（本机 Steam 构建 {installedBuild}）",
                (null, not null) => $"（记录构建 {recordedBuild}）",
                _ => string.Empty,
            };
            string detail = string.Join("\n  - ", issues);
            throw new GameVersionMismatchException(
                $"检测到本机游戏与模拟器版本不一致{buildInfo}，禁止继续运行：\n  - {detail}\n\n" +
                "请先执行以下指令同步反编译源码、模拟器与资源表，再重新运行：\n" +
                "  1. 刷新反编译事实源：python game_mcp/tools/refresh_decompiled_sources.py\n" +
                "  2. 反编译 Utils.dll 并将新版 Core.cs / Utils.cs 导入模拟器：python local_simulator/headless/import_native.py <decompiled_dir>\n" +
                "  3. 重新导出资源表：python local_simulator/headless/export_assets.py local_simulator/headless/data/assets.json\n" +
                "  4. 重新构建模拟器：dotnet build local_simulator/headless/TFWRSimulator.csproj -c Release");
        }
        var assemblies = manifestAssemblies.ToDictionary(p => p.Key, p => p.Value.AssemblySha, StringComparer.OrdinalIgnoreCase);
        foreach (var assembly in assetAssemblies) assemblies[assembly.Key] = assembly.Value;
        return new Fingerprint(recordedBuild ?? installedBuild, assemblies);
    }

    private static string? FindRepoRoot()
    {
        foreach (string seed in new[] { AppContext.BaseDirectory, Environment.CurrentDirectory })
        {
            if (string.IsNullOrWhiteSpace(seed))
            {
                continue;
            }
            var dir = new DirectoryInfo(Path.GetFullPath(seed));
            while (dir != null)
            {
                if (File.Exists(Path.Combine(dir.FullName, "local_simulator", "headless", "Native", "source.json")) &&
                    File.Exists(Path.Combine(dir.FullName, "references", "DecompiledSource", "source-manifest.json")))
                {
                    return dir.FullName;
                }
                dir = dir.Parent;
            }
        }
        return null;
    }

    private static string? ResolveConfiguredGameRoot(string? repoRoot)
    {
        string? envValue = Environment.GetEnvironmentVariable("TFWR_GAME_ROOT");
        if (!string.IsNullOrWhiteSpace(envValue))
        {
            return NormalizeConfiguredPath(envValue.Trim());
        }
        if (repoRoot == null)
        {
            return null;
        }
        string envFile = Path.Combine(repoRoot, ".env");
        if (!File.Exists(envFile))
        {
            return null;
        }
        foreach (string rawLine in File.ReadAllLines(envFile))
        {
            string line = rawLine.Trim();
            if (line.Length == 0 || line.StartsWith('#') || !line.Contains('='))
            {
                continue;
            }
            int eq = line.IndexOf('=');
            string key = line[..eq].Trim();
            if (key != "TFWR_GAME_ROOT")
            {
                continue;
            }
            string value = StripWrappingQuotes(line[(eq + 1)..].Trim());
            return string.IsNullOrWhiteSpace(value) ? null : NormalizeConfiguredPath(value);
        }
        return null;
    }

    private static string StripWrappingQuotes(string value)
    {
        if (value.Length >= 2 && value[0] == value[^1] && (value[0] == '\'' || value[0] == '"'))
        {
            return value[1..^1];
        }
        return value;
    }

    private static string NormalizeConfiguredPath(string rawPath)
    {
        if (!OperatingSystem.IsWindows())
        {
            Match match = Regex.Match(rawPath, @"^([A-Za-z]):[\\/](.*)$");
            if (match.Success)
            {
                string drive = match.Groups[1].Value.ToLowerInvariant();
                string tail = Regex.Replace(match.Groups[2].Value, @"[\\/]+", "/");
                return $"/mnt/{drive}/{tail}";
            }
        }
        return Path.GetFullPath(rawPath);
    }

    private static string? ReadSteamBuildId(string gameRoot)
    {
        var dir = new DirectoryInfo(gameRoot);
        while (dir != null)
        {
            string candidate = Path.Combine(dir.FullName, "steamapps", "appmanifest_2060160.acf");
            if (File.Exists(candidate))
            {
                try
                {
                    Match m = Regex.Match(File.ReadAllText(candidate), "\"buildid\"\\s+\"(\\d+)\"");
                    if (m.Success)
                    {
                        return m.Groups[1].Value;
                    }
                }
                catch (IOException)
                {
                    return null;
                }
            }
            dir = dir.Parent;
        }
        return null;
    }

    private static string ComputeSha256(string path)
    {
        using FileStream stream = File.OpenRead(path);
        return Convert.ToHexStringLower(SHA256.HashData(stream));
    }

    private static string ShortHash(string? hash) =>
        string.IsNullOrEmpty(hash) ? "未记录" : (hash.Length <= 12 ? hash : hash[..12]);
}
