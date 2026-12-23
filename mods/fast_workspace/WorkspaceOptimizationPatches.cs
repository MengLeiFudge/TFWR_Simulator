using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Reflection;
using System.Runtime.CompilerServices;
using System.Text;
using HarmonyLib;
using TMPro;
using UnityEngine;

namespace TFWRFastWorkspace;

[HarmonyPatch]
internal static class WorkspaceOptimizationPatches
{
    private sealed class WindowUiState
    {
        public bool InputRenderDeferred;
        public bool HighlightDeferred;
        public bool ReadOnlyByLargeGuard;
    }

    private static readonly ConditionalWeakTable<CodeWindow, WindowUiState> WindowStates = new();
    private static readonly ConditionalWeakTable<CodeInputField, CodeWindow> InputOwners = new();

    private static readonly AccessTools.FieldRef<CodeWindow, TextMeshProUGUI> CodeTextRef =
        AccessTools.FieldRefAccess<CodeWindow, TextMeshProUGUI>("codeText");
    private static readonly AccessTools.FieldRef<CodeWindow, string> SearchWordRef =
        AccessTools.FieldRefAccess<CodeWindow, string>("searchWord");
    private static readonly AccessTools.FieldRef<CodeWindow, int> SelectedSearchIndexRef =
        AccessTools.FieldRefAccess<CodeWindow, int>("selectedSearchIndex");
    private static readonly AccessTools.FieldRef<CodeWindow, float> MinWidthRef =
        AccessTools.FieldRefAccess<CodeWindow, float>("minWidth");
    private static readonly AccessTools.FieldRef<CodeWindow, float> ScrollingStartSizeRef =
        AccessTools.FieldRefAccess<CodeWindow, float>("scrollingStartSize");
    private static readonly AccessTools.FieldRef<CodeWindow, Vector2> ExtraSizeRef =
        AccessTools.FieldRefAccess<CodeWindow, Vector2>("extraSize");
    private static readonly AccessTools.FieldRef<CodeWindow, ErrorMessage> ErrorMessageRef =
        AccessTools.FieldRefAccess<CodeWindow, ErrorMessage>("errorMessage");

    private static readonly AccessTools.FieldRef<CodeInputField, TMP_Text> InputTextComponentRef =
        AccessTools.FieldRefAccess<CodeInputField, TMP_Text>("m_TextComponent");
    private static readonly AccessTools.FieldRef<CodeInputField, bool> InputUpdateRequiredRef =
        AccessTools.FieldRefAccess<CodeInputField, bool>("m_IsTextComponentUpdateRequired");

    private static readonly MethodInfo UpdateLabelMethod =
        AccessTools.Method(typeof(CodeInputField), "UpdateLabel");
    private static readonly MethodInfo UpdateSizeMethod =
        AccessTools.Method(typeof(CodeWindow), "UpdateSize");
    private static readonly MethodInfo UpdateErrorPositionMethod =
        AccessTools.Method(typeof(CodeWindow), "UpdateErrorPosition");
    private static readonly MethodInfo GetCurrentSaveGameMethod =
        AccessTools.Method(typeof(Saver), "GetCurrentSaveGame");

    private static bool isLoadingSave;
    private static HashSet<string>? loadingMinimizedFiles;
    private static Stopwatch? loadStopwatch;
    private static int loadWindowCount;
    private static int loadDeferredRenderCount;
    private static int loadDeferredParseCount;
    private static int loadLargePreviewCount;

    private static CodeWindow? activeThemeWindow;

    private static FastWorkspaceConfig? Settings =>
        Plugin.Instance is { Settings: { Enabled.Value: true } settings } ? settings : null;

    private static WindowUiState GetState(CodeWindow window) => WindowStates.GetOrCreateValue(window);

    private static bool IsMinimizedOrQueued(CodeWindow window)
    {
        if (window.IsMinimized())
        {
            return true;
        }
        return isLoadingSave
            && loadingMinimizedFiles != null
            && !string.IsNullOrEmpty(window.fileName)
            && loadingMinimizedFiles.Contains(window.fileName);
    }

    private static bool IsLargeForFullRender(string? code, FastWorkspaceConfig settings) =>
        code != null && settings.MaxFullRenderChars.Value > 0 && code.Length > settings.MaxFullRenderChars.Value;

    private static bool IsLargeForHighlight(string? code, FastWorkspaceConfig settings) =>
        code != null && settings.MaxSyntaxHighlightChars.Value > 0 && code.Length > settings.MaxSyntaxHighlightChars.Value;

    private static string BuildSafePreviewRichText(string code, int maxPreviewChars)
    {
        int cap = Math.Max(256, maxPreviewChars);
        int lineCount = 1;
        for (int i = 0; i < code.Length; i++)
        {
            if (code[i] == '\n')
            {
                lineCount++;
            }
        }

        int sliceLen = Math.Min(code.Length, cap);
        if (sliceLen < code.Length)
        {
            int lastNewline = code.LastIndexOf('\n', sliceLen);
            if (lastNewline > cap / 2)
            {
                sliceLen = lastNewline;
            }
        }

        double kb = code.Length / 1024.0;
        string header =
            $"# [TFWR FastWorkspace] Large script read-only preview ({kb:F1} KB, {lineCount} lines; showing first {sliceLen} chars)\n" +
            "# Full source stays in memory for execution, import, and saving. Edit externally if needed.\n\n";
        string body = code.Substring(0, sliceLen).Replace("</noparse>", "</\u200bnoparse>");
        return "<noparse>" + header + body + "</noparse>";
    }

    private static string BuildPlainRichText(string code)
    {
        return "<noparse>" + code.Replace("</noparse>", "</\u200bnoparse>") + "</noparse>";
    }

    private static void ClearRenderedTmpText(CodeWindow window)
    {
        TMP_Text? inputTmp = window.CodeInput != null ? InputTextComponentRef(window.CodeInput) : null;
        if (inputTmp != null && !string.IsNullOrEmpty(inputTmp.text))
        {
            inputTmp.text = string.Empty;
        }
        TextMeshProUGUI? codeText = CodeTextRef(window);
        if (codeText != null && !string.IsNullOrEmpty(codeText.text))
        {
            codeText.text = string.Empty;
        }
    }

    private static void RenderLargePreview(CodeWindow window, string code, FastWorkspaceConfig settings)
    {
        if (window.CodeInput != null)
        {
            TMP_Text? inputTmp = InputTextComponentRef(window.CodeInput);
            if (inputTmp != null && !string.IsNullOrEmpty(inputTmp.text))
            {
                inputTmp.text = string.Empty;
            }
            InputUpdateRequiredRef(window.CodeInput) = false;
        }

        TextMeshProUGUI? codeText = CodeTextRef(window);
        if (codeText != null)
        {
            codeText.text = BuildSafePreviewRichText(code, settings.LargeFilePreviewChars.Value);
        }
    }

    [HarmonyPrefix]
    [HarmonyPatch(typeof(Saver), nameof(Saver.Load))]
    private static void SaverLoadPrefix()
    {
        FastWorkspaceConfig? settings = Settings;
        if (settings == null)
        {
            return;
        }

        isLoadingSave = true;
        loadWindowCount = 0;
        loadDeferredRenderCount = 0;
        loadDeferredParseCount = 0;
        loadLargePreviewCount = 0;
        loadingMinimizedFiles = new HashSet<string>(StringComparer.OrdinalIgnoreCase);

        SaveGame? save = GetCurrentSaveGameMethod?.Invoke(null, null) as SaveGame;
        if (save?.minimizedFiles != null)
        {
            foreach (string file in save.minimizedFiles)
            {
                if (!string.IsNullOrEmpty(file))
                {
                    loadingMinimizedFiles.Add(file);
                }
            }
        }

        loadStopwatch = Stopwatch.StartNew();
    }

    [HarmonyFinalizer]
    [HarmonyPatch(typeof(Saver), nameof(Saver.Load))]
    private static Exception? SaverLoadFinalizer(Exception? __exception)
    {
        if (isLoadingSave)
        {
            loadStopwatch?.Stop();
            long elapsedMs = loadStopwatch?.ElapsedMilliseconds ?? 0;
            long managedHeapMb = GC.GetTotalMemory(false) / (1024 * 1024);
            Plugin.Instance?.Log.LogInfo(
                $"Saver.Load completed in {elapsedMs} ms (windows={loadWindowCount}, " +
                $"deferred_render={loadDeferredRenderCount}, large_guard={loadLargePreviewCount}, " +
                $"deferred_parse={loadDeferredParseCount}, managed_heap={managedHeapMb} MB)");
        }

        isLoadingSave = false;
        loadingMinimizedFiles = null;
        loadStopwatch = null;
        return __exception;
    }

    [HarmonyPrefix]
    [HarmonyPatch(typeof(CodeWindow), nameof(CodeWindow.Load))]
    private static void CodeWindowLoadPrefix(CodeWindow __instance)
    {
        if (__instance.CodeInput != null)
        {
            InputOwners.Remove(__instance.CodeInput);
            InputOwners.Add(__instance.CodeInput, __instance);
        }
        if (isLoadingSave)
        {
            loadWindowCount++;
        }
    }

    [HarmonyPrefix]
    [HarmonyPatch(typeof(CodeWindow), nameof(CodeWindow.Parse))]
    private static bool CodeWindowParsePrefix(ref Node? __result)
    {
        FastWorkspaceConfig? settings = Settings;
        if (settings != null && isLoadingSave && settings.DeferStartupParse.Value)
        {
            loadDeferredParseCount++;
            __result = null;
            return false;
        }
        return true;
    }

    [HarmonyPrefix]
    [HarmonyPatch(typeof(CodeInputField), "UpdateLabel")]
    private static bool CodeInputFieldUpdateLabelPrefix(CodeInputField __instance)
    {
        FastWorkspaceConfig? settings = Settings;
        if (settings == null)
        {
            return true;
        }

        if (!InputOwners.TryGetValue(__instance, out CodeWindow? window) || window == null)
        {
            window = __instance.GetComponentInParent<CodeWindow>();
            if (window == null)
            {
                return true;
            }
            InputOwners.Add(__instance, window);
        }

        WindowUiState state = GetState(window);
        string code = __instance.text ?? string.Empty;
        bool minimized = settings.DeferMinimizedRendering.Value && IsMinimizedOrQueued(window);
        bool large = IsLargeForFullRender(code, settings);

        if (large)
        {
            if (!__instance.readOnly)
            {
                __instance.readOnly = true;
                state.ReadOnlyByLargeGuard = true;
            }
        }
        else if (state.ReadOnlyByLargeGuard)
        {
            __instance.readOnly = false;
            state.ReadOnlyByLargeGuard = false;
        }

        if (!minimized && !large)
        {
            state.InputRenderDeferred = false;
            return true;
        }

        state.InputRenderDeferred = true;
        InputUpdateRequiredRef(__instance) = false;

        if (minimized)
        {
            state.HighlightDeferred = true;
            ClearRenderedTmpText(window);
            if (isLoadingSave)
            {
                loadDeferredRenderCount++;
                if (large)
                {
                    loadLargePreviewCount++;
                }
            }
        }
        else
        {
            state.HighlightDeferred = false;
            RenderLargePreview(window, code, settings);
            if (isLoadingSave)
            {
                loadLargePreviewCount++;
            }
        }

        return false;
    }

    [HarmonyPrefix]
    [HarmonyPatch(typeof(CodeWindow), nameof(CodeWindow.UpdateSearch))]
    private static bool CodeWindowUpdateSearchPrefix(CodeWindow __instance, string word, int selectedIndex)
    {
        FastWorkspaceConfig? settings = Settings;
        if (settings == null)
        {
            return true;
        }

        SearchWordRef(__instance) = word;
        SelectedSearchIndexRef(__instance) = selectedIndex;

        WindowUiState state = GetState(__instance);
        string code = __instance.CodeInput != null ? __instance.CodeInput.text ?? string.Empty : string.Empty;

        if (settings.DeferMinimizedRendering.Value && IsMinimizedOrQueued(__instance))
        {
            state.HighlightDeferred = true;
            TextMeshProUGUI? codeText = CodeTextRef(__instance);
            if (codeText != null && !string.IsNullOrEmpty(codeText.text))
            {
                codeText.text = string.Empty;
            }
            return false;
        }

        if (IsLargeForFullRender(code, settings))
        {
            state.HighlightDeferred = false;
            RenderLargePreview(__instance, code, settings);
            return false;
        }

        if (IsLargeForHighlight(code, settings))
        {
            state.HighlightDeferred = false;
            TextMeshProUGUI? codeText = CodeTextRef(__instance);
            if (codeText != null)
            {
                codeText.text = BuildPlainRichText(__instance.CodeInput?.TextWithComposition ?? code);
            }
            return false;
        }

        state.HighlightDeferred = false;
        return true;
    }

    [HarmonyPrefix]
    [HarmonyPatch(typeof(CodeWindow), "OnThemeChanged")]
    private static void CodeWindowOnThemeChangedPrefix(CodeWindow __instance)
    {
        activeThemeWindow = __instance;
    }

    [HarmonyFinalizer]
    [HarmonyPatch(typeof(CodeWindow), "OnThemeChanged")]
    private static Exception? CodeWindowOnThemeChangedFinalizer(Exception? __exception)
    {
        activeThemeWindow = null;
        return __exception;
    }

    [HarmonyPrefix]
    [HarmonyPatch(typeof(CodeUtilities), nameof(CodeUtilities.SyntaxColor2))]
    private static bool SyntaxColor2Prefix(string code, ref string __result)
    {
        FastWorkspaceConfig? settings = Settings;
        if (settings == null || string.IsNullOrEmpty(code))
        {
            return true;
        }

        if (activeThemeWindow != null && settings.DeferMinimizedRendering.Value && IsMinimizedOrQueued(activeThemeWindow))
        {
            GetState(activeThemeWindow).HighlightDeferred = true;
            __result = string.Empty;
            return false;
        }

        if (IsLargeForFullRender(code, settings))
        {
            __result = BuildSafePreviewRichText(code, settings.LargeFilePreviewChars.Value);
            return false;
        }

        if (IsLargeForHighlight(code, settings))
        {
            __result = BuildPlainRichText(code);
            return false;
        }

        return true;
    }

    [HarmonyPostfix]
    [HarmonyPatch(typeof(Window), nameof(Window.SetMinmized))]
    private static void WindowSetMinimizedPostfix(Window __instance, bool minimized)
    {
        FastWorkspaceConfig? settings = Settings;
        if (settings == null || !__instance.TryGetComponent<CodeWindow>(out var codeWindow))
        {
            return;
        }

        WindowUiState state = GetState(codeWindow);
        string code = codeWindow.CodeInput != null ? codeWindow.CodeInput.text ?? string.Empty : string.Empty;

        if (minimized)
        {
            if (settings.DeferMinimizedRendering.Value)
            {
                ClearRenderedTmpText(codeWindow);
                state.InputRenderDeferred = true;
                state.HighlightDeferred = true;
            }
            return;
        }

        if (IsLargeForFullRender(code, settings))
        {
            RenderLargePreview(codeWindow, code, settings);
            state.HighlightDeferred = false;
            UpdateSizeMethod?.Invoke(codeWindow, null);
            return;
        }

        if (state.InputRenderDeferred && codeWindow.CodeInput != null)
        {
            state.InputRenderDeferred = false;
            UpdateLabelMethod?.Invoke(codeWindow.CodeInput, null);
        }

        if (state.HighlightDeferred)
        {
            state.HighlightDeferred = false;
            codeWindow.UpdateSearch(SearchWordRef(codeWindow), SelectedSearchIndexRef(codeWindow));
            UpdateSizeMethod?.Invoke(codeWindow, null);
        }
    }

    [HarmonyPrefix]
    [HarmonyPatch(typeof(CodeWindow), "UpdateSize")]
    private static bool CodeWindowUpdateSizePrefix(CodeWindow __instance)
    {
        FastWorkspaceConfig? settings = Settings;
        if (settings == null)
        {
            return true;
        }

        if (settings.DeferMinimizedRendering.Value && IsMinimizedOrQueued(__instance))
        {
            return false;
        }

        string code = __instance.CodeInput != null ? __instance.CodeInput.text ?? string.Empty : string.Empty;
        if (!IsLargeForFullRender(code, settings))
        {
            return true;
        }

        // Large files render their preview into codeText rather than codeInput.textComponent.
        TextMeshProUGUI? codeText = CodeTextRef(__instance);
        Window? window = __instance.GetComponent<Window>();
        if (codeText == null || window == null)
        {
            return false;
        }

        Vector2 rendered = codeText.GetRenderedValues(onlyVisibleCharacters: false) + ExtraSizeRef(__instance);
        window.minSize.x = Mathf.Max(rendered.x, MinWidthRef(__instance), 0f);
        window.automaticSize.y = Mathf.Min(rendered.y, ScrollingStartSizeRef(__instance));
        window.UpdateSize();
        __instance.UpdateCodeInputSize();

        ErrorMessage? errorMessage = ErrorMessageRef(__instance);
        if (errorMessage != null && errorMessage.IsShowing())
        {
            UpdateErrorPositionMethod?.Invoke(__instance, new object[] { false });
        }
        return false;
    }

    [HarmonyPrefix]
    [HarmonyPatch(typeof(CodeWindow), "ConvertSpacesToTabs")]
    private static bool CodeWindowConvertSpacesToTabsPrefix(CodeWindow __instance)
    {
        FastWorkspaceConfig? settings = Settings;
        if (settings == null || !settings.FastSpaceToTabConversion.Value || __instance.CodeInput == null)
        {
            return true;
        }

        string text = __instance.CodeInput.text ?? string.Empty;
        if (text.Length == 0)
        {
            return false;
        }

        // Never mutate read-only oversized generated scripts in-place.
        if (GetState(__instance).ReadOnlyByLargeGuard || IsLargeForFullRender(text, settings))
        {
            return false;
        }

        // Linear O(N) replacement for vanilla's O(N^2) StringBuilder.Remove/Insert loop.
        bool changed = false;
        bool atIndent = true;
        int spaceRun = 0;
        int caret = __instance.CodeInput.stringPosition;
        int caretDelta = 0;
        var sb = new StringBuilder(text.Length);

        for (int i = 0; i < text.Length; i++)
        {
            char c = text[i];
            if (c == ' ' && atIndent)
            {
                spaceRun++;
                if (spaceRun == 4)
                {
                    sb.Append('\t');
                    spaceRun = 0;
                    changed = true;
                    if (i < caret)
                    {
                        caretDelta += 3;
                    }
                }
            }
            else
            {
                if (spaceRun > 0)
                {
                    sb.Append(' ', spaceRun);
                    spaceRun = 0;
                }
                sb.Append(c);
                atIndent = c == '\n' || c == '\t';
            }
        }

        if (spaceRun > 0)
        {
            sb.Append(' ', spaceRun);
        }

        if (changed)
        {
            __instance.CodeInput.stringPosition = Math.Max(0, caret - caretDelta);
            __instance.CodeInput.text = sb.ToString();
        }
        return false;
    }
}
