using BepInEx.Configuration;

namespace TFWRFastWorkspace;

internal sealed class FastWorkspaceConfig
{
    public ConfigEntry<bool> Enabled { get; }
    public ConfigEntry<bool> DeferMinimizedRendering { get; }
    public ConfigEntry<bool> DeferStartupParse { get; }
    public ConfigEntry<int> MaxSyntaxHighlightChars { get; }
    public ConfigEntry<int> MaxFullRenderChars { get; }
    public ConfigEntry<int> LargeFilePreviewChars { get; }
    public ConfigEntry<bool> FastSpaceToTabConversion { get; }

    public FastWorkspaceConfig(ConfigFile config)
    {
        Enabled = config.Bind(
            "General",
            "Enabled",
            true,
            "Enable TFWR FastWorkspace UI/load optimizations (zero impact on simulation or leaderboard ticks).");

        DeferMinimizedRendering = config.Bind(
            "Rendering",
            "DeferMinimizedRendering",
            true,
            "Skip TextMeshPro mesh generation and regex syntax highlighting for minimized CodeWindows until expanded.");

        DeferStartupParse = config.Bind(
            "Loading",
            "DeferStartupParse",
            true,
            "Defer synchronous CodeWindow.Parse() during Saver.Load(); scripts still parse automatically on run, import, or edit.");

        MaxSyntaxHighlightChars = config.Bind(
            "Rendering",
            "MaxSyntaxHighlightChars",
            65536,
            "Files longer than this many characters skip regex SyntaxColor2 highlighting to avoid rich-text expansion and stalls.");

        MaxFullRenderChars = config.Bind(
            "Rendering",
            "MaxFullRenderChars",
            65536,
            "Files longer than this many characters skip full TMP CodeInputField mesh building and show a read-only preview while keeping full source in memory.");

        LargeFilePreviewChars = config.Bind(
            "Rendering",
            "LargeFilePreviewChars",
            8192,
            "Maximum number of source characters shown in the read-only preview for files exceeding MaxFullRenderChars.");

        FastSpaceToTabConversion = config.Bind(
            "Editor",
            "FastSpaceToTabConversion",
            true,
            "Replace vanilla O(N^2) ConvertSpacesToTabs with an O(N) single pass and skip mutating oversized read-only scripts.");
    }
}
