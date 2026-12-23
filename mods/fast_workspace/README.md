# TFWR FastWorkspace

English | [简体中文](README.zh-CN.md)

Lightweight BepInEx 5 UI performance mod for *The Farmer Was Replaced* that eliminates startup freezes and multi-gigabyte memory spikes when a save directory contains many or very large `.py` scripts.

## What It Fixes

On save load, vanilla `Saver.Load()` opens every `.py` file in `Save0` as an expanded window before applying `minimizedFiles`, synchronously running:

1. `CodeInputField.UpdateLabel()` -> `ForceMeshUpdate()` on the full text of every script;
2. `CodeUtilities.SyntaxColor2()` regex highlighting (expanding source 4–6× with rich-text tags) + a second full TextMeshPro vertex mesh rebuild;
3. Synchronous `CodeWindow.Parse()` for all scripts and an $O(N^2)$ `ConvertSpacesToTabs()` loop when tabs-to-spaces is disabled.

This mod patches only the Unity editor UI layer (**zero changes to simulation, interpreter, or leaderboard tick accounting**):

- **Deferred minimized rendering**: skips TMP mesh generation and regex syntax highlighting for minimized windows until expanded, and releases TMP meshes when minimized.
- **Oversized script read-only preview guard**: files exceeding `MaxFullRenderChars` (default `65536`) keep their exact full source in `CodeInputField.text` (for execution, `import`, saving, and file watching) while displaying a lightweight plain-text read-only preview when expanded.
- **Deferred startup parse**: skips eager `CodeWindow.Parse()` during `Saver.Load()`; scripts parse automatically on run, `import`, or edit commit.
- **Linear indentation conversion**: replaces vanilla $O(N^2)$ `ConvertSpacesToTabs()` with a single $O(N)$ pass and skips mutating oversized read-only scripts.

## Build & Install

```powershell
dotnet build mods/fast_workspace/TFWRFastWorkspace.csproj -c Release `
  -p:TFWRGameRoot="D:/Steam/steamapps/common/The Farmer Was Replaced" `
  -p:TFWRBepInExRoot="$env:APPDATA/r2modmanPlus-local/TheFarmerWasReplaced/profiles/Default/BepInEx"
```

Copy `TFWRFastWorkspace.dll` to `<BepInExRoot>/plugins/TFWRFastWorkspace/`. Configuration is written to `BepInEx/config/mlj.tfwr.fast-workspace.cfg` on first launch.
