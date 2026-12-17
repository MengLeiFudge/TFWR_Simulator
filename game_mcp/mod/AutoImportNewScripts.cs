using System;
using System.Collections.Generic;
using System.IO;
using System.Runtime.Serialization;
using System.Runtime.Serialization.Json;
using System.Text;
using HarmonyLib;
using UnityEngine;

namespace TFWROracleRunner;

// 自动导入直接复制到存档目录的新增 .py 文件：
// 1. 启动读档时（Saver.Load）：仅把 save.json 中未记录的新脚本在初始位置按序叠放并默认折叠，绝不改动原有窗口。
// 2. 游戏运行空闲期：定时扫描当前存档目录，把新复制进来的 .py 批量收集（防抖 0.5s）、在初始位置按序叠放并默认折叠，不复活用户手动关闭的窗口。
public sealed partial class Plugin
{
    private const float AutoImportScanIntervalSeconds = 1.5f;
    private const float AutoImportBatchSettleSeconds = 0.5f;

    private HashSet<string>? preLoadKnownScripts;
    private string? watchedSaveDir;
    private readonly HashSet<string> knownDiskScripts = new HashSet<string>(StringComparer.OrdinalIgnoreCase);
    private readonly Dictionary<string, string> pendingImportPaths = new Dictionary<string, string>(StringComparer.OrdinalIgnoreCase);
    private float lastNewFileDetectedAt = -1f;
    private float nextAutoImportScanAt;

    private static string ResolveActiveSaveDirectory()
    {
        string activeSave = OptionHolder.GetString("activeSave", "Save0");
        return Saver.GetPathOfSaveDirectory(activeSave);
    }

    [DataContract]
    private sealed class SaveFilePositionsDto
    {
        [DataMember(Name = "openFilePositions")]
        public List<SaveKeyEntryDto>? OpenFilePositions { get; set; }
    }

    [DataContract]
    private sealed class SaveKeyEntryDto
    {
        [DataMember(Name = "key")]
        public string? Key { get; set; }
    }

    private void OnBeforeSaverLoad()
    {
        preLoadKnownScripts = null;
        if (!runnerConfig.Enabled.Value || !runnerConfig.AutoImportNewScripts.Value)
        {
            return;
        }
        try
        {
            string saveDir = ResolveActiveSaveDirectory();
            string saveJsonPath = Path.Combine(saveDir, "save.json");
            if (!File.Exists(saveJsonPath))
            {
                return;
            }
            var serializer = new DataContractJsonSerializer(typeof(SaveFilePositionsDto));
            SaveFilePositionsDto? dto;
            using (var stream = new FileStream(saveJsonPath, FileMode.Open, FileAccess.Read, FileShare.ReadWrite | FileShare.Delete))
            {
                dto = serializer.ReadObject(stream) as SaveFilePositionsDto;
            }
            if (dto == null)
            {
                return;
            }
            var known = new HashSet<string>(StringComparer.OrdinalIgnoreCase);
            if (dto.OpenFilePositions != null)
            {
                foreach (var pair in dto.OpenFilePositions)
                {
                    if (!string.IsNullOrEmpty(pair?.Key))
                    {
                        known.Add(pair.Key);
                    }
                }
            }
            preLoadKnownScripts = known;
        }
        catch (Exception ex)
        {
            Log.LogWarning($"读取 save.json 已有脚本列表失败，跳过启动折叠：{ex.Message}");
        }
    }

    private void OnAfterSaverLoad(MainSim mainSim)
    {
        try
        {
            string saveDir = ResolveActiveSaveDirectory();
            ResetKnownSaveScripts(saveDir, mainSim.workspace);

            if (!runnerConfig.Enabled.Value || !runnerConfig.AutoImportNewScripts.Value)
            {
                return;
            }
            if (preLoadKnownScripts == null || mainSim.workspace == null)
            {
                return;
            }

            var newItems = new List<(string Name, Window Window)>();
            foreach (var item in mainSim.workspace.codeWindows)
            {
                if (item.Value == null || preLoadKnownScripts.Contains(item.Key))
                {
                    continue;
                }
                Window? window = item.Value.GetComponent<Window>();
                if (window != null)
                {
                    newItems.Add((item.Key, window));
                }
            }

            if (newItems.Count == 0)
            {
                return;
            }

            StackAndFoldWindows(newItems);
            Log.LogInfo(
                $"启动读档检测到 {newItems.Count} 个新增脚本，已在初始位置按序叠放并默认折叠：" +
                string.Join(", ", ExtractNames(newItems))
            );
        }
        catch (Exception ex)
        {
            Log.LogWarning($"启动折叠新增脚本失败：{ex.Message}");
        }
        finally
        {
            preLoadKnownScripts = null;
        }
    }

    private void ResetKnownSaveScripts(string saveDir, Workspace? workspace)
    {
        watchedSaveDir = saveDir;
        knownDiskScripts.Clear();
        pendingImportPaths.Clear();
        lastNewFileDetectedAt = -1f;

        if (workspace != null)
        {
            foreach (string key in workspace.codeWindows.Keys)
            {
                knownDiskScripts.Add(key);
            }
        }
        if (Directory.Exists(saveDir))
        {
            foreach (string file in Directory.GetFiles(saveDir, "*.py", SearchOption.TopDirectoryOnly))
            {
                string stem = Path.GetFileNameWithoutExtension(file);
                if (!string.IsNullOrEmpty(stem))
                {
                    knownDiskScripts.Add(stem);
                }
            }
        }
    }

    private void ObserveNewSaveScripts(MainSim mainSim)
    {
        if (!runnerConfig.AutoImportNewScripts.Value)
        {
            return;
        }
        if (mainSim.workspace == null || !mainSim.workspace.gameObject.activeInHierarchy)
        {
            return;
        }
        if (mainSim.IsExecuting() || Saver.IsSaving || activeRequest != null || savingRequest != null)
        {
            return;
        }
        if (mainSim.leaderboardManager != null &&
            (mainSim.leaderboardManager.IsRunning || mainSim.leaderboardManager.IsLeaderBoardScreenOpen))
        {
            return;
        }

        float now = Time.realtimeSinceStartup;
        if (now < nextAutoImportScanAt)
        {
            return;
        }
        nextAutoImportScanAt = now + (pendingImportPaths.Count > 0 ? 0.25f : AutoImportScanIntervalSeconds);

        try
        {
            string saveDir = ResolveActiveSaveDirectory();
            if (!Directory.Exists(saveDir))
            {
                return;
            }
            if (!string.Equals(watchedSaveDir, saveDir, StringComparison.OrdinalIgnoreCase))
            {
                ResetKnownSaveScripts(saveDir, mainSim.workspace);
                return;
            }

            // 保持已知集合覆盖所有当前已打开窗口；手动关闭的窗口在磁盘文件被删除前不移出集合，避免误复活。
            foreach (string openKey in mainSim.workspace.codeWindows.Keys)
            {
                knownDiskScripts.Add(openKey);
            }

            var currentDiskStems = new HashSet<string>(StringComparer.OrdinalIgnoreCase);
            foreach (string file in Directory.GetFiles(saveDir, "*.py", SearchOption.TopDirectoryOnly))
            {
                string fileName = Path.GetFileName(file);
                if (string.Equals(fileName, "__builtins__.py", StringComparison.OrdinalIgnoreCase))
                {
                    continue;
                }
                string stem = Path.GetFileNameWithoutExtension(file);
                if (string.IsNullOrEmpty(stem))
                {
                    continue;
                }
                currentDiskStems.Add(stem);

                if (knownDiskScripts.Contains(stem) || FindWindow(mainSim.workspace, stem) != null)
                {
                    continue;
                }
                if (!mainSim.workspace.IsValidFileName(stem))
                {
                    knownDiskScripts.Add(stem);
                    continue;
                }
                if (!pendingImportPaths.ContainsKey(stem))
                {
                    pendingImportPaths[stem] = file;
                    lastNewFileDetectedAt = now;
                }
            }

            // 若磁盘文件已真实删除且窗口未打开，则从 knownDiskScripts 移除，允许日后再次复制同名新文件时自动导入。
            knownDiskScripts.RemoveWhere(stem =>
                !currentDiskStems.Contains(stem) && FindWindow(mainSim.workspace, stem) == null);

            if (pendingImportPaths.Count == 0)
            {
                return;
            }
            if (now - lastNewFileDetectedAt < AutoImportBatchSettleSeconds)
            {
                return;
            }

            ImportPendingScriptsBatch(mainSim);
        }
        catch (Exception ex)
        {
            Log.LogWarning($"扫描存档新增脚本失败：{ex.Message}");
        }
    }

    private void ImportPendingScriptsBatch(MainSim mainSim)
    {
        Workspace workspace = mainSim.workspace;
        var orderedNames = new List<string>(pendingImportPaths.Keys);
        orderedNames.Sort(StringComparer.OrdinalIgnoreCase);

        var imported = new List<(string Name, Window Window)>();
        var retryLater = new Dictionary<string, string>(StringComparer.OrdinalIgnoreCase);
        Vector2 origin = workspace.farmPosition != null ? workspace.farmPosition.anchoredPosition : Vector2.zero;

        foreach (string name in orderedNames)
        {
            string path = pendingImportPaths[name];
            if (!File.Exists(path) || FindWindow(workspace, name) != null)
            {
                knownDiskScripts.Add(name);
                continue;
            }
            if (!TryReadStableScriptFile(path, out string code, out bool tooLarge))
            {
                if (tooLarge)
                {
                    knownDiskScripts.Add(name);
                    Log.LogWarning($"跳过超大新增脚本（>{MaxCodeFileBytes} 字节）：{path}");
                }
                else
                {
                    retryLater[name] = path;
                }
                continue;
            }

            workspace.OpenCodeWindow(name, code, origin);
            CodeWindow? created = FindWindow(workspace, name);
            knownDiskScripts.Add(name);
            if (created != null)
            {
                Window? window = created.GetComponent<Window>();
                if (window != null)
                {
                    imported.Add((name, window));
                }
            }
        }

        pendingImportPaths.Clear();
        foreach (var kv in retryLater)
        {
            pendingImportPaths[kv.Key] = kv.Value;
        }
        if (retryLater.Count > 0)
        {
            lastNewFileDetectedAt = Time.realtimeSinceStartup;
        }

        if (imported.Count == 0)
        {
            return;
        }

        StackAndFoldWindows(imported);
        mainSim.dirty = true;
        Log.LogInfo(
            $"自动导入 {imported.Count} 个新增脚本（初始位置按序叠放并默认折叠）：" +
            string.Join(", ", ExtractNames(imported))
        );
    }

    private static void StackAndFoldWindows(List<(string Name, Window Window)> items)
    {
        items.Sort((left, right) => StringComparer.OrdinalIgnoreCase.Compare(left.Name, right.Name));
        foreach (var item in items)
        {
            item.Window.Undock();
        }
        Window head = items[0].Window;
        for (int i = 1; i < items.Count; i++)
        {
            items[i].Window.DockOnto(head.LeastDockedChild ?? head);
        }
        foreach (var item in items)
        {
            item.Window.SetMinmized(true);
        }
    }

    private static List<string> ExtractNames(List<(string Name, Window Window)> items)
    {
        var names = new List<string>(items.Count);
        foreach (var item in items)
        {
            names.Add(item.Name);
        }
        return names;
    }

    private static bool TryReadStableScriptFile(string path, out string code, out bool tooLarge)
    {
        code = string.Empty;
        tooLarge = false;
        try
        {
            var info = new FileInfo(path);
            if (!info.Exists)
            {
                return false;
            }
            if (info.Length > MaxCodeFileBytes)
            {
                tooLarge = true;
                return false;
            }
            long len = info.Length;
            DateTime mtime = info.LastWriteTimeUtc;
            using var stream = new FileStream(path, FileMode.Open, FileAccess.Read, FileShare.ReadWrite | FileShare.Delete);
            using var reader = new StreamReader(stream, Encoding.UTF8, detectEncodingFromByteOrderMarks: true);
            string text = reader.ReadToEnd();
            var infoAfter = new FileInfo(path);
            if (!infoAfter.Exists || infoAfter.Length != len || infoAfter.LastWriteTimeUtc != mtime)
            {
                return false;
            }
            code = text.Replace("\r\n", "\n").Replace("\r", "\n");
            return true;
        }
        catch (IOException)
        {
            return false;
        }
        catch (UnauthorizedAccessException)
        {
            return false;
        }
    }

    [HarmonyPatch(typeof(Saver), nameof(Saver.Load))]
    private static class SaverLoadAutoFoldPatch
    {
        private static void Prefix()
        {
            Instance?.OnBeforeSaverLoad();
        }

        private static void Postfix(MainSim mainSim)
        {
            Instance?.OnAfterSaverLoad(mainSim);
        }
    }
}
