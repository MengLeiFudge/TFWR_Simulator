# 资源生产脚本

[English](README.md) | 简体中文

本目录收录 **14 个**单文件高速资源生产脚本，每种主要可刷资源只保留速度高、走正常游戏机制、人能轻松读懂且可持续运行的那一个入口。

- **单文件即贴即跑**：除首行 `from __builtins__ import *` 外零跨文件导入。
- **自动最大农场清场**：每个入口起手统一执行 `set_world_size(0); clear()`，先恢复当前扩张科技允许的最大农场并清场，再按实际 `get_world_size()` 与 `max_drones()` 动态分工。
- **持续运行**：默认无参调用即持续循环产出；绝大部分直接沿用成熟多机高速算法，不引入榜单“靠无限初始物料疯狂建拆 roll 宝藏”的极端套路。
- **藏宝图与金字塔**：因产金/产能明显低于大迷宫与向日葵，已迁入成就目录 [treasure_map.py](../achievement/treasure_map.py) 与 [pyramids.py](../achievement/pyramids.py) 专供累计成就使用；石化南瓜已并入 [ores.py](ores.py) 同步开采。

## 当前产出速率

以下为 C# 模拟器在 32×32 / 32 机满配（`--preset all --seed 1`、充足物料与补水）下的实测结果，全部通过原版 `--syntax-only` 校验且 `error=null`：

| 脚本 | 主要资源与策略 | 实测净产出 / 游戏秒 | 墙钟秒 |
| --- | --- | ---: | ---: |
| [hay.py](hay.py) | 干草：多机双锚点伴生高速收割 | 1,005,642,240 / 60s | 2.33 |
| [wood.py](wood.py) | 木材：多机 4×8 区域级联棋盘树与伴生 | 2,199,580,672 / 60s | 2.24 |
| [carrot.py](carrot.py) | 胡萝卜：多机 4×8 区域级联伴生 | 535,592,960 / 60s | 2.20 |
| [pumpkin.py](pumpkin.py) | 南瓜：多机全田合种巨型南瓜与坏瓜复检 | 35,750,400 / 65s | 6.90 |
| [cactus.py](cactus.py) | 仙人掌：多机并行行列排序一次连锁全收 | 67,108,864 / 80s | 1.41 |
| [bone_dinosaur.py](bone_dinosaur.py) | 骨头：恐龙帽全图高效环路满尾结算 | 33,488,928 / ~684s | ~24 |
| [weird_substance.py](weird_substance.py) | 怪异物质：伴生树苗圃 + 施肥感染 | 906,444,800 / 60s | 2.23 |
| [power_sunflower.py](power_sunflower.py) | 能量：多机全田向日葵按花瓣档位收割 | 34,807.07 / 60s | 5.57 |
| [gold_maze.py](gold_maze.py) | 金币：基于 `v09` 开局空地预分散多机并行画整田大迷宫 → 互斥分区驻守 → `use_item` 返回 `False`（301 次）自动 `harvest()` 开下一座 | 9,863,168 / 121.52s（首座完整 301 次） | 7.33（含第 2 座启动，150s 累计 10,059,776） |
| [rice.py](rice.py) | 水稻：多机粘土两层高水位流水收种 | 1,074,176 / 60s | 2.15 |
| [bamboo.py](bamboo.py) | 竹子：多机分行留起降格定高截收 | 236,492,160 / 155s | 1.95 |
| [mushroom.py](mushroom.py) | 蘑菇：多机地下分片推合配对 | 48,272 / 110s | 9.00 |
| [dynamite.py](dynamite.py) | 炸药：多机分区扫雷解盘拆弹 | 213,968 / 70s | 5.78 |
| [ores.py](ores.py) | 地下四矿（建材 / 煤 / 铁 / 石英）：已解锁爆破钻且有炸药时走爆破钻连续深钻（撞硬度上限自动换新图续钻，60s 内满足百万建材成就窗口）；未解锁爆破钻或缺炸药时自动回退为多机采矿帽分列挖掘 | 爆破钻：1,608,424 建材、238,176 铁、153,016 石英、13,902 煤 / 60s；无爆破钻回退：13,690 建材、2,480 铁、1,104 石英、208 煤 / 60s | 6.15 / 1.71 |

## 许可与本地复现

木材、胡萝卜和南瓜保留 [enihsyou 的 MIT 许可](enihsyou_LICENSE.txt)，恐龙保留 [lywlucas 的 MIT 许可](lywlucas_LICENSE.txt)。本地运行与语法校验示例：

```bash
dotnet local_simulator/headless/bin/Release/net10.0/TFWRSimulator.dll resource_farming/gold_maze.py --syntax-only
dotnet local_simulator/headless/bin/Release/net10.0/TFWRSimulator.dll resource_farming/gold_maze.py --preset all --seed 1 --item Weird_Substance=10000000 --seconds 150 --wall-seconds 25
```

准备替换真实存档已有脚本前，请遵守 [脚本验证与替换规则](../docs/script-validation.md)。
