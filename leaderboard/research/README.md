# Per-Leaderboard Research and History

English | [简体中文](README.zh-CN.md)

Each `lb_xxx/README.md` documents the current strategy, eliminated approaches, official version history, and next steps for its leaderboard. Leaderboards integrated with fixed code generation store their master source, generator, and recipe in the same directory; see [Fixed Script Generator](codegen.md) for rebuild instructions.

`lb_xxx/history/` preserves older official versions and noteworthy candidates that cannot be reconstructed from codegen inputs. In the [History Manifest](history_manifest.json), `path` is relative to the repository root, while the other fields record the source, original experiment path, and Git commit. Current executable versions live in the [Leaderboard Scripts Directory](../scripts/README.md).
