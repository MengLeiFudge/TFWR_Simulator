# TFWR FastWorkspace

[English](README.md) | 简体中文

轻量级 BepInEx 5 性能优化模组，用于解决《编程农场》（*The Farmer Was Replaced*）存档内包含大量或超大 `.py` 脚本时，点击开始游戏进入工作区假死、内存暴涨（数 GB 至 10+ GB）的问题。

## 解决的问题

原版 `Saver.Load()` 启动存档时会扫描 `Save0` 目录下的全部 `.py` 文件，在调用 `SetMinmized(true)` 之前对每个窗口同步执行：

1. `CodeInputField.UpdateLabel()` 强制调用 `ForceMeshUpdate()` 生成全量不可见 TextMeshPro 网格；
2. `CodeUtilities.SyntaxColor2()` 用全量正则为每个 token 拼接富文本标签（膨胀 4～6 倍）再生成第二套 TextMeshPro 顶点网格；
3. 对全部脚本同步执行 `CodeWindow.Parse()`，且 `"tabs to spaces"` 关闭时 `ConvertSpacesToTabs()` 存在 $O(N^2)$ 字符串删插。

本模组仅在 Unity 编辑器 UI 层做四项最小补丁，**零触碰模拟引擎、执行器或排行榜计费**：

- **最小化延迟渲染**：读档时先读取 `minimizedFiles`，对最小化窗口跳过 TMP 网格生成与正则着色，点击展开时按需恢复；最小化窗口时同步释放渲染网格。
- **超大脚本只读预览保护**：源码超过 `MaxFullRenderChars`（默认 `65536` 字符）时，内存中 `CodeInputField.text` 完整保留原文（运行、`import`、`Saver.Save` 与外部文件监听不受影响），展开窗口仅渲染前 `8192` 字符只读纯文本预览，避免 TMP 与正则卡死。
- **启动期延迟解析**：读档期间跳过非执行窗口的同步 `Parse()`，脚本在运行、`import` 或编辑提交时由原版流程自动解析。
- **线性缩进转换**：用单趟 $O(N)$ 实现替换原版 $O(N^2)$ 的 `ConvertSpacesToTabs()`，并避免改写超大只读生成脚本。

## 构建与安装

需使用目标游戏安装的 `Core.dll` / `Utils.dll` 与 BepInEx 5 `core/` 程序集编译：

```powershell
dotnet build mods/fast_workspace/TFWRFastWorkspace.csproj -c Release `
  -p:TFWRGameRoot="D:/Steam/steamapps/common/The Farmer Was Replaced" `
  -p:TFWRBepInExRoot="$env:APPDATA/r2modmanPlus-local/TheFarmerWasReplaced/profiles/Default/BepInEx"
```

将生成的 `TFWRFastWorkspace.dll` 复制到目标 BepInEx 配置目录的 `plugins/TFWRFastWorkspace/` 即可生效。首次启动后会在 `BepInEx/config/mlj.tfwr.fast-workspace.cfg` 生成开关与阈值配置。
