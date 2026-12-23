# Changelog

English | [简体中文](CHANGELOG.zh-CN.md)

## 0.1.0 — 2026-12-24

- Initial release of `TFWR_FastWorkspace` (BepInEx 5 + Harmony pure UI optimization plugin).
- Deferred minimized window TMP layout/mesh rendering (`DeferMinimizedRendering`).
- Read-only truncated preview guard for large scripts (`MaxFullRenderChars`, `LargeFilePreviewChars`, `MaxSyntaxHighlightChars`) while keeping the full source in memory (`m_Text`) for execution and saving.
- Deferred startup syntax parsing (`DeferStartupParse`) until execution or window expansion.
- Linear `O(N)` `ConvertSpacesToTabs()` replacement eliminating quadratic string allocation spikes on large code-generated files.
- Verified on a 46-script / ~15 MB save: load time dropped from >375s freeze / 11.6 GB RAM to ~1s / 728 MB RAM with zero gameplay or simulation changes.
