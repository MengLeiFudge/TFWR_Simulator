# 更新记录

[English](CHANGELOG.md) | 简体中文

## 0.1.0 — 2026-12-24

- 首次发布 `TFWR_FastWorkspace`（BepInEx 5 + Harmony 纯 UI 性能优化插件）。
- 延迟折叠窗口的 TMP 排版与网格渲染（`DeferMinimizedRendering`）。
- 超大脚本截断只读预览保护（`MaxFullRenderChars`、`LargeFilePreviewChars`、`MaxSyntaxHighlightChars`），完整源码始终保留在内存 `m_Text` 中供执行与保存。
- 延迟启动阶段语法解析（`DeferStartupParse`），推迟到执行或展开编辑窗口时进行。
- 将 `ConvertSpacesToTabs()` 替换为线性 `O(N)` 实现，消除大文件下的二次方字符串分配峰值。
- 实测 46 脚本 / ~15 MB 存档：载入耗时从 >375 秒假死 / 11.6 GB 内存降至 ~1 秒 / 728 MB 内存，零改动游戏逻辑与模拟 tick。
