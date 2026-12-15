# 按榜研究与历史

[English](README.md) | 简体中文

每个 `lb_xxx/README.md` 记录当前策略、淘汰方案、正式版本演进与下一步。接入固定生成的榜单在同一目录保存母版、生成器和配方，重建步骤见[固定脚本生成器](codegen.md)。

`lb_xxx/history/` 保留旧正式版与有参考价值且无法重建的候选。[历史清单](history_manifest.json)中的 `path` 相对于仓库根目录，其他字段保留来源、原实验路径和 Git 提交。可执行版本由[排行榜脚本目录](../scripts/README.zh-CN.md)提供。
