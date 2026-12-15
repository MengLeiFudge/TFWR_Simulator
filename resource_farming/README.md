# Resource Farming Scripts

English | [简体中文](README.zh-CN.md)

This directory contains **14** single-file high-speed resource production scripts, keeping exactly one fast, normal-mechanics, human-readable, sustainably runnable entry point for each primary farmable resource.

- **Single-file drop-in**: Zero cross-file imports beyond the leading `from __builtins__ import *`.
- **Automatic max-farm clear**: Every entry point starts with `set_world_size(0); clear()`, restoring the maximum farm size allowed by current Expand unlocks and clearing the field before dynamically dividing work by actual `get_world_size()` and `max_drones()`.
- **Continuous operation**: Calling with default no-arg parameters loops indefinitely to produce resources; most scripts directly reuse mature multi-drone high-speed algorithms without extreme leaderboard tactics (such as burning unlimited starting supplies to repeatedly spawn/reset treasure rolls).
- **Treasure Maps & Pyramids**: Because their Gold/Power yields are much lower than large Mazes and Sunflowers, they have been moved to the achievement directory as [treasure_map.py](../achievement/treasure_map.py) and [pyramids.py](../achievement/pyramids.py) for cumulative achievement tracking; Petrified Pumpkins are mined alongside ores in [ores.py](ores.py).

## Current Production Rates

Measured in the C# simulator at max 32×32 / 32-drone unlocks (`--preset all --seed 1`, ample materials and watering), all passing native `--syntax-only` checks with `error=null`:

| Script | Primary Resource & Strategy | Measured Net Yield / Game Seconds | Wall Seconds |
| --- | --- | ---: | ---: |
| [hay.py](hay.py) | Hay: multi-drone dual-anchor polyculture high-speed harvesting | 1,005,642,240 / 60s | 2.33 |
| [wood.py](wood.py) | Wood: multi-drone 4×8 region cascading checkerboard trees & companions | 2,199,580,672 / 60s | 2.24 |
| [carrot.py](carrot.py) | Carrot: multi-drone 4×8 region cascading polyculture | 535,592,960 / 60s | 2.20 |
| [pumpkin.py](pumpkin.py) | Pumpkin: multi-drone full-field giant pumpkin merging with bad-pumpkin recheck | 35,750,400 / 65s | 6.90 |
| [cactus.py](cactus.py) | Cactus: multi-drone parallel row/column sort for single chain-harvest | 67,108,864 / 80s | 1.41 |
| [bone_dinosaur.py](bone_dinosaur.py) | Bone: Dinosaur Hat full-map efficient cycle with full-tail settlement | 33,488,928 / ~684s | ~24 |
| [weird_substance.py](weird_substance.py) | Weird Substance: companion tree nursery + fertilizer infection | 906,444,800 / 60s | 2.23 |
| [power_sunflower.py](power_sunflower.py) | Power: multi-drone full-field sunflowers harvested by petal tier | 34,807.07 / 60s | 5.57 |
| [gold_maze.py](gold_maze.py) | Gold: based on `v09`, pre-spread drones on open ground to map full-field maze in parallel → station in disjoint partitions → auto `harvest()` on `use_item` returning `False` (301st use) to start the next maze | 9,863,168 / 121.52s (first full 301-use maze) | 7.33 (incl. 2nd maze start; 10,059,776 cumulative in 150s) |
| [rice.py](rice.py) | Rice: multi-drone clay two-tier high-water pipelined harvest & replant | 1,074,176 / 60s | 2.15 |
| [bamboo.py](bamboo.py) | Bamboo: multi-drone row-partitioned fixed-height cutting with landing tiles | 236,492,160 / 155s | 1.95 |
| [mushroom.py](mushroom.py) | Mushroom: multi-drone underground partitioned push-and-merge pairing | 48,272 / 110s | 9.00 |
| [dynamite.py](dynamite.py) | Dynamite: multi-drone partitioned minesweeper solving and defusal | 213,968 / 70s | 5.78 |
| [ores.py](ores.py) | All 4 underground ores (Block / Coal / Iron / Quartz): uses Blast Drill continuous deep drilling when unlocked with Dynamite (auto-switches map at hardness cap, clearing the 1M Block achievement window within 60s); automatically falls back to multi-drone Mining Helmet column mining when Blast Drill is locked or Dynamite is unavailable | Blast Drill: 1,608,424 Block, 238,176 Iron, 153,016 Quartz, 13,902 Coal / 60s; Mining Helmet fallback: 13,690 Block, 2,480 Iron, 1,104 Quartz, 208 Coal / 60s | 6.15 / 1.71 |

## Licenses and Local Reproduction

Wood, Carrot, and Pumpkin retain [enihsyou's MIT License](enihsyou_LICENSE.txt), and Dinosaur retains [lywlucas's MIT License](lywlucas_LICENSE.txt). Example local syntax check and simulation commands:

```bash
dotnet local_simulator/headless/bin/Release/net10.0/TFWRSimulator.dll resource_farming/gold_maze.py --syntax-only
dotnet local_simulator/headless/bin/Release/net10.0/TFWRSimulator.dll resource_farming/gold_maze.py --preset all --seed 1 --item Weird_Substance=10000000 --seconds 150 --wall-seconds 25
```

Before replacing any existing script in the real save folder, follow the [Script Validation and Replacement Rules](../docs/script-validation.md).
