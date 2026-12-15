# 排行榜脚本

[English](README.md) | 简体中文

本目录保存 `lb_*.py` 可执行策略，按 `lb_榜单名.py` 命名。单无人机榜通常使用 `_single` 后缀。脚本针对对应榜单的初始条件和成功目标，不承诺适用于普通存档的各科技阶段。

本目录每榜只保留当前确认最快的可执行实现。未接入固定生成的脚本直接在此维护；已接入者人工维护 `leaderboard/research/<lb_xxx>/` 内的母版、生成器及配方，`*.codegen.json` 保存选中参数和指纹，本目录产物只由工具重建。母版、规则、当前配方和最好产物一起入Git，临时变体留`.codex/`，目录按实际接入创建。完整步骤归[母版与固定代码生成](../interpreter_cost_notes.md#母版与固定代码生成)。

完整轮时间写在执行版顶部，尚无完整实测时明确标注，生成物第3行起按[固定溯源头](../interpreter_cost_notes.md#文件存放与人工修改)标明母版、配方及修改提示；结构见[共用方法](../README.zh-CN.md#lb_py-注释边界)。策略文档位于[按榜研究](../research/README.zh-CN.md)对应目录的 `README.md`，固定“当前策略与成绩 / 淘汰与未采用方案 / 历史正式版本演进 / 下一步优化方向”四节。

旧正式版及有价值且无法重建的淘汰候选归 `research/<lb_xxx>/history/`，按日期、版本／方向及有效成绩命名；[历史清单](../research/history_manifest.json)提供原`.codex`路径和Git提交映射。可从母版／转换器Git版本及参数重建的临时变体不重复归档展开代码。淘汰表注明表现、失败原因及归档链接或重建依据，原始回执留`.codex/`，不新增阶段过程文档。归档不参与类型检查或存档同步。

[lb_start.py](lb_start.py) 是随公开缓存在线刷新或离线重建的人工总览面板。每榜三行，默认注释启动命令。用 `cur2save --sync-lb-start` 同步到存档后，在游戏里取消所选榜单启动行的注释即可手动打榜。AI 单榜部署使用存档 `test.py`，命令见[游戏控制](../../game_mcp/README.zh-CN.md#sync_leaderboard_scriptspy)。

外部代码的来源、commit和适用规则记录在对应策略文档中；[enihsyou_LICENSE.txt](enihsyou_LICENSE.txt)与恐龙来源的[lywlucas_LICENSE.txt](lywlucas_LICENSE.txt)随相关脚本保留。

全科技下持续生产资源的普通脚本见 [功能脚本约定](../../resource_farming/README.zh-CN.md)。它们优先迁入成熟功能或多机榜算法，遵守[本地效率与替换准入](../../docs/script-validation.md)。
