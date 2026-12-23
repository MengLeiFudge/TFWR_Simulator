using BepInEx;
using BepInEx.Logging;
using HarmonyLib;

namespace TFWRFastWorkspace;

[BepInPlugin(PluginGuid, PluginName, PluginVersion)]
public sealed class Plugin : BaseUnityPlugin
{
    internal const string PluginGuid = "mlj.tfwr.fast-workspace";
    internal const string PluginName = "TFWR FastWorkspace";
    internal const string PluginVersion = "0.1.0";

    private Harmony? harmony;

    internal static Plugin? Instance { get; private set; }

    internal FastWorkspaceConfig Settings { get; private set; } = null!;

    internal ManualLogSource Log => Logger;

    private void Awake()
    {
        Instance = this;
        Settings = new FastWorkspaceConfig(Config);

        harmony = new Harmony(PluginGuid);
        harmony.PatchAll(typeof(WorkspaceOptimizationPatches));

        Log.LogInfo(
            $"enabled={Settings.Enabled.Value} defer_minimized={Settings.DeferMinimizedRendering.Value} " +
            $"defer_parse={Settings.DeferStartupParse.Value} max_highlight={Settings.MaxSyntaxHighlightChars.Value} " +
            $"max_full_render={Settings.MaxFullRenderChars.Value} preview_chars={Settings.LargeFilePreviewChars.Value}");
    }

    private void OnDestroy()
    {
        harmony?.UnpatchSelf();
        if (Instance == this)
        {
            Instance = null;
        }
    }
}
