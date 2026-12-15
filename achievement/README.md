# Achievement Scripts

English | [简体中文](README.zh-CN.md)

Achievement entrypoints run as single files for up to 300 game seconds and return as soon as completed. The sole exception is "Circular Import", which requires placing the [entrypoint](circular_import.py), [module A](circular_import_a.py), and [module B](circular_import_b.py) in the same game workspace. Routine resource accumulation and leaderboard submissions reuse existing entrypoints.

## Achievements and Runtime

Official names are taken from the [Steam Simplified Chinese achievements page](https://steamcommunity.com/achievements/2060160?l=schinese) (translated into English below), and the [raw schema](../references/achievements/steam-schinese.json) preserves the API IDs, source URL, and fetch timestamp. The timings below come from C# local simulations with full unlocks, ample materials, and seeds 0 / 1 / 2. Timings for randomized achievements vary by seed, and actual Steam unlock status is governed by the live game.

| Steam Achievement | Script | Est. Game Time | Completion Condition / Notes |
| --- | --- | ---: | --- |
| Acrobat, Master Acrobat | [acrobatics.py](acrobatics.py) | ~32.3s | 32 drones perform 1,000 flips, also earning the first-flip achievement. |
| Good Boy | [pet_piggy.py](pet_piggy.py) | ~1.0s | Pets the piggy. |
| Error | [cause_runtime_error.py](cause_runtime_error.py) | <1s | Triggers an intentional division-by-zero error. |
| Infinite Loop | [infinite_loop.py](infinite_loop.py) | ~1.0s | Enters a literal `while True` loop and exits cleanly via `break`, requiring no manual stop. |
| Fashion Show | [fashion_show.py](fashion_show.py) | ~2.2s | 5 drones simultaneously wear 5 different normal hats. |
| Giant Pumpkin | [giant_pumpkin.py](giant_pumpkin.py) | 13.0–14.5s | Merges the full 32×32 farm and harvests once. |
| Wrong Order | [wrong_order.py](wrong_order.py) | 4.8–5.7s | Sorts mature 3×3 cacti in descending order by row and column. |
| Mud Farm | [mud_farm.py](mud_farm.py) | ~4.3s | 32 drones water simultaneously; requires 4,096 Water. |
| Healer | [healer.py](healer.py) | <1s | Infects a carrot with Fertilizer, then cures it with Weird Substance. |
| Circular Import | [circular_import.py](circular_import.py) | <1s | Depends on `circular_import_a.py` and `circular_import_b.py` in the same directory. |
| Higher-Order Programming | [higher_order_programming.py](higher_order_programming.py) | <1s | Passes a function as an argument to another function. |
| Stack Overflow | [stack_overflow.py](stack_overflow.py) | <1s | Triggers an intentional recursion overflow. |
| Rice Terrace | [rice_terrace.py](rice_terrace.py) | ~2.1s | Plants a 3×3 farm without harvesting until the entire farm is covered in rice. |
| Place, Builder, Big Builder, Picasso | [block_builder.py](block_builder.py) | ~47.0s | 16 drones place 10,000 colored blocks cumulatively and mine them back one by one. |
| Skyscraper | [reach_height.py](reach_height.py) | ~5.7s | 9 drones stack a 3×3 farm up to +150; requires 1,350 blocks. |
| Prospector | [prospector.py](prospector.py) | ~1.8s | Actually spends Iron to prospect 1,000 times. |
| Colorful Pyramid | [power_pyramids_color.py](power_pyramids_color.py) | 6.0–7.3s | Fully dismantles the smallest native 5×5 pyramid and rebuilds it with 35 colored blocks. |
| Mushroom Blocked | [push_mushroom_blocked.py](push_mushroom_blocked.py) | 6.0–13.3s | Deliberately performs one blocked mushroom push. |
| Matchmaker | [mushroom_matchmaker.py](mushroom_matchmaker.py) | 150.5–236.9s | Achieves an actual pairing ratio strictly above 95% and reclaims child drones. |
| Long-Distance Friendship | [mushroom_cross_stratum.py](mushroom_cross_stratum.py) | 22.5–228.9s | Pairs same-colored mushrooms originating from different strata. |
| Dynamite Disarm, Dynamite Expert | [dynamite_expert.py](dynamite_expert.py) | 63.2–239.2s | 32×32 farm at depth ≤ -600, full board solve; switches farms if no guaranteed safe tile remains. |
| Unsafe Code | [mining_helmet_unsafe.py](mining_helmet_unsafe.py) | <1s | Mines while wearing a non-mining hat. |
| Broken Hoe | [till_rock.py](till_rock.py) | 1.0–1.2s | Calls `till()` on rock. |
| Treasure Hunter | [treasure_hunter.py](treasure_hunter.py) | 20.9–70.2s | Solves a maze covering the full 32×32 farm to find and harvest the treasure. |
| Pyramid, Egyptologist, Great Pyramid | [pyramids.py](pyramids.py) | Continuous | Locates pyramids underground, measures their bounds, and repairs them with blocks; covers 200 cumulative pyramids and the 29×29 Great Pyramid. |
| Treasure Map, Big Treasure, Treasure Map Master | [treasure_map.py](treasure_map.py) | Continuous | Finds loop-free paths and digs treasure maps; covers single no-revisit maps and 200 cumulative maps. |

The smallest native pyramid has base 5 and effective volume 35. Colorful Pyramid uses a 5-wide native pyramid inside a 6-tile farm; farms of size ≤ 5 do not spawn pyramids, and an artificial 3-wide pyramid cannot be used as a substitute.

## Reusable Achievements

Out of 111 achievements, 35 are handled by 26 dedicated entrypoints, 70 reuse resource-farming workflows, 2 reuse leaderboards, and 4 are completed manually. See the [full mapping](#full-achievement-mapping) for an item-by-item classification.

| Achievement or Group | Reused Entrypoint | Timing & Boundaries |
| --- | --- | --- |
| Block Master | [ores.py](../resource_farming/ores.py) | Deep-drilling with the explosive drill nets over 1,000,000 blocks within ~49s, and ~1,470,000 blocks in 60s. |
| Resource Farmer, Big Farmer, Miner, Big Miner, and Master tiers | Corresponding resource entrypoints in the [production rate table](../resource_farming/README.md) | Accumulated from actual harvests; completion time depends on existing progress, initialization, and batch settlement, so a flat 5-minute figure does not apply. |
| Dinosaur, Long Dinosaur, Size Matters, Dino Master | [bone_dinosaur.py](../resource_farming/bone_dinosaur.py) | Current seed 1 full cycle takes ~684 game seconds and settles 33.4889M bones; this is routine production and is not subject to the 5-minute dedicated-entrypoint limit. |
| Maze, Recycling | [gold_maze.py](../resource_farming/gold_maze.py) | Pre-disperses drones across a full-farm maze with mutually exclusive sectors and auto-harvests after 301 reuses. |
| Deep Mining, Persistent Miner, Tireless Miner, Blast Master | [ores.py](../resource_farming/ores.py) | Continuous deep mining; absolute depth and cumulative depth are tracked separately and cannot be substituted with block counts. |
| Multiple Drones, Swarm, first-plant achievements, Fashionista, Hello World | Corresponding multi-drone, planting, or hat-switching routine entrypoints | Already perform the required trigger actions; no duplicate entrypoints are maintained. |
| Competitive Farming, Full Automation | [Leaderboard scripts directory](../leaderboard/scripts/README.md) | Requires an actual live submission to the corresponding leaderboard; local simulation does not trigger public rankings. |
| Expanding, Big Farm, What Now? | Tech tree | Correspond to expanding the farm, reaching max farm size, and unlocking everything. |
| Chaos | Game workspace | Manually open 20 code windows. |

## Running and Verification

- Assumes full unlocks including DLC, ample materials, and a fresh standalone launch with only the main drone. Most entrypoints clear the farm or resize it; the minimum configurable world size is 3, and the game may restore world size upon exit, so verify state prior to completion.
- `dynamite_expert.py` descends with the explosive drill, then dispatches child drones to partition, deduce, and excavate guaranteed safe tiles. Re-verification used `--preset all --item Dynamite=2000 --seconds 300`; all three seeds achieved a full solve and exited with only the main drone remaining.
- Deadlines are enforced across drone dispatch, mining, board solving, and cleanup. Across 72 local benchmark runs, 22 entrypoints exited normally and 2 raised the expected division-by-zero / stack-overflow errors, all in under 300 game seconds with only the main drone left on exit. Intentional errors are not used as production-efficiency evidence.
- Infinite Loop triggers using a literal `while True` and then exits via `break`. Special conditions and recorded evidence are documented in [rate and achievement conditions](../docs/script-rate-validation.md#成就条件), and the actual block-mining window plus `request491` live-game evidence are in [block mining notes](../docs/block-mining.md#采矿大师的窗口).
- Whenever new source code or dependencies change, re-run bounded simulations and record the version, scenario, seed, actual duration, and stop reason. Never add files to the real save directory; temporary entrypoints follow the project [save constraints](../AGENTS.md#存档与部署).

## Full Achievement Mapping

Official names and descriptions are translated directly from the raw schema (see `steam-schinese.json` for the original Simplified Chinese strings and API IDs); categories and entrypoints are maintained by this project. This table inherits the full 111-item achievement audit—update this table directly whenever a classification changes. Dedicated entrypoint runtimes are listed above; cumulative achievements do not guarantee a fixed completion duration.

| Official Achievement | Description | Category | Entrypoint / Action |
| --- | --- | --- | --- |
| Acrobat | Do a flip. | Dedicated | [acrobatics.py](acrobatics.py) |
| Good Boy | Pet the piggy. | Dedicated | [pet_piggy.py](pet_piggy.py) |
| Master Acrobat | Do 1,000 flips. | Dedicated | [acrobatics.py](acrobatics.py) |
| Hello World | Run your first program. | Routine reuse | Any game script |
| Error | Cause a runtime error. | Dedicated | [cause_runtime_error.py](cause_runtime_error.py) |
| Infinite Loop | Create an infinite loop. | Dedicated | [infinite_loop.py](infinite_loop.py) |
| Fashionista | Equip a new hat. | Routine reuse | [ores.py](../resource_farming/ores.py) |
| Bush | Plant a bush. | Routine reuse | [gold_maze.py](../resource_farming/gold_maze.py) |
| Carrots | Plant carrots. | Routine reuse | [carrot.py](../resource_farming/carrot.py) |
| Tree | Plant a tree. | Routine reuse | [wood.py](../resource_farming/wood.py) |
| Sunflower | Plant a sunflower. | Routine reuse | [power_sunflower.py](../resource_farming/power_sunflower.py) |
| Cactus | Plant a cactus. | Routine reuse | [cactus.py](../resource_farming/cactus.py) |
| Maze | Spawn a maze. | Routine reuse | [gold_maze.py](../resource_farming/gold_maze.py) |
| Dinosaur | Equip the Dinosaur Hat. | Routine reuse | [bone_dinosaur.py](../resource_farming/bone_dinosaur.py) |
| Pumpkin | Plant a pumpkin. | Routine reuse | [pumpkin.py](../resource_farming/pumpkin.py) |
| What Now? | Unlock everything. | Manual | Tech tree: unlock all |
| Multiple Drones | Use multiple drones. | Routine reuse | [hay.py](../resource_farming/hay.py) |
| Swarm | Use 32 drones at the same time. | Routine reuse | [hay.py](../resource_farming/hay.py) |
| Expanding | Expand the farm. | Manual | Tech tree: Expand |
| Big Farm | Expand the farm to its maximum size. | Manual | Tech tree: max expansion |
| Giant Pumpkin | Harvest a 32x32 pumpkin. | Dedicated | [giant_pumpkin.py](giant_pumpkin.py) |
| Fashion Show | Equip 5 different hats on 5 drones. | Dedicated | [fashion_show.py](fashion_show.py) |
| Long Dinosaur | Fill the entire farm with a dinosaur. | Routine reuse | [bone_dinosaur.py](../resource_farming/bone_dinosaur.py) |
| Size Matters | Reach a dinosaur length of 1,000. | Routine reuse | [bone_dinosaur.py](../resource_farming/bone_dinosaur.py) |
| Treasure Hunter | Solve a maze that fills the entire farm. | Dedicated | [treasure_hunter.py](treasure_hunter.py) |
| Recycling | Reuse the same maze 300 times. | Routine reuse | [gold_maze.py](../resource_farming/gold_maze.py) |
| Competitive Farming | Get onto a leaderboard. | Leaderboard reuse | [lb_start.py](../leaderboard/scripts/lb_start.py) |
| Full Automation | Get onto the "Fastest Reset" leaderboard. | Leaderboard reuse | [lb_fastest_reset.py](../leaderboard/scripts/lb_fastest_reset.py) |
| Hay Farmer | Harvest 1,000 Hay. | Routine reuse | [hay.py](../resource_farming/hay.py) |
| Wood Farmer | Harvest 1,000 Wood. | Routine reuse | [wood.py](../resource_farming/wood.py) |
| Carrot Farmer | Harvest 1,000 Carrots. | Routine reuse | [carrot.py](../resource_farming/carrot.py) |
| Power Farmer | Harvest 1,000 Power. | Routine reuse | [power_sunflower.py](../resource_farming/power_sunflower.py) |
| Pumpkin Farmer | Harvest 1,000 Pumpkins. | Routine reuse | [pumpkin.py](../resource_farming/pumpkin.py) |
| Gold Farmer | Harvest 1,000 Gold. | Routine reuse | [gold_maze.py](../resource_farming/gold_maze.py) |
| Cactus Farmer | Harvest 1,000 Cacti. | Routine reuse | [cactus.py](../resource_farming/cactus.py) |
| Bone Farmer | Harvest 1,000 Bones. | Routine reuse | [bone_dinosaur.py](../resource_farming/bone_dinosaur.py) |
| Big Hay Farmer | Harvest 1,000,000,000 Hay. | Routine reuse | [hay.py](../resource_farming/hay.py) |
| Big Wood Farmer | Harvest 1,000,000,000 Wood. | Routine reuse | [wood.py](../resource_farming/wood.py) |
| Big Carrot Farmer | Harvest 1,000,000,000 Carrots. | Routine reuse | [carrot.py](../resource_farming/carrot.py) |
| Big Power Farmer | Harvest 100,000 Power. | Routine reuse | [power_sunflower.py](../resource_farming/power_sunflower.py) |
| Big Pumpkin Farmer | Harvest 100,000,000 Pumpkins. | Routine reuse | [pumpkin.py](../resource_farming/pumpkin.py) |
| Big Cactus Farmer | Harvest 100,000,000 Cacti. | Routine reuse | [cactus.py](../resource_farming/cactus.py) |
| Big Gold Farmer | Harvest 100,000,000 Gold. | Routine reuse | [gold_maze.py](../resource_farming/gold_maze.py) |
| Big Bone Farmer | Harvest 100,000,000 Bones. | Routine reuse | [bone_dinosaur.py](../resource_farming/bone_dinosaur.py) |
| Wrong Order | Sort an entire field of cacti in the wrong order. | Dedicated | [wrong_order.py](wrong_order.py) |
| Mud Farm | Bring the farm's overall water level above 0.5. | Dedicated | [mud_farm.py](mud_farm.py) |
| Healer | Cure an infected plant. | Dedicated | [healer.py](healer.py) |
| Circular Import | Create an import cycle. | Dedicated | [circular_import.py](circular_import.py) |
| Higher-Order Programming | Pass a function as an argument to another function. | Dedicated | [higher_order_programming.py](higher_order_programming.py) |
| Stack Overflow | Cause a stack overflow. | Dedicated | [stack_overflow.py](stack_overflow.py) |
| Chaos | Open 20 code windows. | Manual | Open 20 code windows in workspace |
| Dino Master | Harvest 1,000,000 Bones in 1 minute. | Routine reuse | [bone_dinosaur.py](../resource_farming/bone_dinosaur.py) |
| Maze Master | Harvest 2,000,000 Gold in 1 minute. | Routine reuse | [gold_maze.py](../resource_farming/gold_maze.py) |
| Hay Master | Harvest 200,000,000 Hay in 1 minute. | Routine reuse | [hay.py](../resource_farming/hay.py) |
| Carrot Master | Harvest 200,000,000 Carrots in 1 minute. | Routine reuse | [carrot.py](../resource_farming/carrot.py) |
| Wood Master | Harvest 1,000,000,000 Wood in 1 minute. | Routine reuse | [wood.py](../resource_farming/wood.py) |
| Sunflower Master | Harvest 12,000 Power in 1 minute. | Routine reuse | [power_sunflower.py](../resource_farming/power_sunflower.py) |
| Pumpkin Master | Harvest 20,000,000 Pumpkins in 1 minute. | Routine reuse | [pumpkin.py](../resource_farming/pumpkin.py) |
| Cactus Master | Harvest 20,000,000 Cacti in 1 minute. | Routine reuse | [cactus.py](../resource_farming/cactus.py) |
| Dig Down | Mine 1 block. | Routine reuse | [ores.py](../resource_farming/ores.py) |
| Block Miner | Mine 1,000 blocks. | Routine reuse | [ores.py](../resource_farming/ores.py) |
| Big Block Miner | Mine 500,000 blocks. | Routine reuse | [ores.py](../resource_farming/ores.py) |
| Block Master | Mine 1,000,000 blocks in 1 minute. | Routine reuse | [ores.py](../resource_farming/ores.py) |
| Iron | Find 1 Iron block. | Routine reuse | [ores.py](../resource_farming/ores.py) |
| Iron Miner | Mine 1,000 Iron. | Routine reuse | [ores.py](../resource_farming/ores.py) |
| Big Iron Miner | Mine 500,000 Iron. | Routine reuse | [ores.py](../resource_farming/ores.py) |
| Coal | Find 1 Coal block. | Routine reuse | [ores.py](../resource_farming/ores.py) |
| Coal Miner | Mine 1,000 Coal. | Routine reuse | [ores.py](../resource_farming/ores.py) |
| Big Coal Miner | Mine 500,000 Coal. | Routine reuse | [ores.py](../resource_farming/ores.py) |
| Quartz | Find 1 Quartz block. | Routine reuse | [ores.py](../resource_farming/ores.py) |
| Quartz Miner | Mine 1,000 Quartz. | Routine reuse | [ores.py](../resource_farming/ores.py) |
| Big Quartz Miner | Mine 500,000 Quartz. | Routine reuse | [ores.py](../resource_farming/ores.py) |
| Rice Terrace | Plant rice covering the entire surface of the farm. | Dedicated | [rice_terrace.py](rice_terrace.py) |
| Rice Farmer | Harvest 1,000 Rice. | Routine reuse | [rice.py](../resource_farming/rice.py) |
| Big Rice Farmer | Harvest 1,000,000 Rice. | Routine reuse | [rice.py](../resource_farming/rice.py) |
| Pumpkin Paleontologist | Mine 1,000 Petrified Pumpkins. | Routine reuse | [ores.py](../resource_farming/ores.py) |
| Professor of Pumpkin Paleontology | Mine 500,000 Petrified Pumpkins. | Routine reuse | [ores.py](../resource_farming/ores.py) |
| Bamboo | Plant Bamboo. | Routine reuse | [bamboo.py](../resource_farming/bamboo.py) |
| Bamboo Farmer | Harvest 1,000 Bamboo. | Routine reuse | [bamboo.py](../resource_farming/bamboo.py) |
| Big Bamboo Farmer | Harvest 1,000,000,000 Bamboo. | Routine reuse | [bamboo.py](../resource_farming/bamboo.py) |
| Bamboo Master | Harvest 15,000,000 Bamboo in 1 minute. | Routine reuse | [bamboo.py](../resource_farming/bamboo.py) |
| Mushroom | Find 1 Mushroom. | Routine reuse | [mushroom.py](../resource_farming/mushroom.py) |
| Mushroom Miner | Harvest 1,000 Mushrooms. | Routine reuse | [mushroom.py](../resource_farming/mushroom.py) |
| Big Mushroom Miner | Harvest 500,000 Mushrooms. | Routine reuse | [mushroom.py](../resource_farming/mushroom.py) |
| Dynamite | Find 1 Dynamite stratum. | Routine reuse | [dynamite.py](../resource_farming/dynamite.py) |
| Dynamite Miner | Mine 1,000 Dynamite. | Routine reuse | [dynamite.py](../resource_farming/dynamite.py) |
| Big Dynamite Miner | Mine 50,000,000 Dynamite. | Routine reuse | [dynamite.py](../resource_farming/dynamite.py) |
| Place | Place 1 block. | Dedicated | [block_builder.py](block_builder.py) |
| Builder | Place 1,000 blocks. | Dedicated | [block_builder.py](block_builder.py) |
| Big Builder | Place 10,000 blocks. | Dedicated | [block_builder.py](block_builder.py) |
| Picasso | Place 1,000 colored blocks. | Dedicated | [block_builder.py](block_builder.py) |
| Deep Mining | Reach a depth of z = -10,000. | Routine reuse | [ores.py](../resource_farming/ores.py) |
| Persistent Miner | Reach an accumulated mining depth of 1,000. | Routine reuse | [ores.py](../resource_farming/ores.py) |
| Tireless Miner | Reach an accumulated mining depth of 100,000. | Routine reuse | [ores.py](../resource_farming/ores.py) |
| Skyscraper | Place blocks to reach a height of z = +150. | Dedicated | [reach_height.py](reach_height.py) |
| Broken Hoe | Try to till rock. | Dedicated | [till_rock.py](till_rock.py) |
| Prospector | Prospect with Iron 1,000 times. | Dedicated | [prospector.py](prospector.py) |
| Pyramid | Find and restore 1 pyramid. | Dedicated | [pyramids.py](pyramids.py) |
| Egyptologist | Find and restore 200 pyramids. | Dedicated | [pyramids.py](pyramids.py) |
| Great Pyramid | Find and restore 1 pyramid with a 29×29 base. | Dedicated | [pyramids.py](pyramids.py) |
| Colorful Pyramid | Restore 1 pyramid using colored blocks. | Dedicated | [power_pyramids_color.py](power_pyramids_color.py) |
| Treasure Map | Use a map to find treasure. | Dedicated | [treasure_map.py](treasure_map.py) |
| Big Treasure | Use 200 treasure maps to find each corresponding treasure. | Dedicated | [treasure_map.py](treasure_map.py) |
| Treasure Map Master | Find treasure without visiting the same tile twice. | Dedicated | [treasure_map.py](treasure_map.py) |
| Mushroom Blocked | Try to push a mushroom, but fail. | Dedicated | [push_mushroom_blocked.py](push_mushroom_blocked.py) |
| Matchmaker | Pair 95% of the mushrooms in the same stratum. | Dedicated | [mushroom_matchmaker.py](mushroom_matchmaker.py) |
| Long-Distance Friendship | Pair a mushroom with a same-colored mushroom from a deeper mushroom stratum. | Dedicated | [mushroom_cross_stratum.py](mushroom_cross_stratum.py) |
| Dynamite Disarm | Mine all dud blocks in a Dynamite stratum. | Dedicated | [dynamite_expert.py](dynamite_expert.py) |
| Dynamite Expert | In a 32×32 farm, mine all dud blocks in a Dynamite stratum at z = -600 or deeper. | Dedicated | [dynamite_expert.py](dynamite_expert.py) |
| Blast Master | Use the explosive drill. | Routine reuse | [ores.py](../resource_farming/ores.py) |
| Unsafe Code | Take off the mining helmet and keep mining. | Dedicated | [mining_helmet_unsafe.py](mining_helmet_unsafe.py) |
