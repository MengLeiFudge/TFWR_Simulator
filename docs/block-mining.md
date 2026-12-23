# Deep Block Mining & Ore Prospecting

English | [简体中文](block-mining.zh-CN.md)

The general farming entrypoint [ores.py](../resource_farming/ores.py) uses single-drone explosive drilling at full tech (falling back to multi-drone mining-hat excavation when explosive drilling is unlocked or dynamite is empty). `ores()` runs continuously and yields Blocks, Coal, Iron, and Quartz simultaneously. Full-tech general mining and leaderboard runs are budgeted separately due to differing initial inventories, unlocks, and terrain rules.

## Deep-Drilling Path

Drilling continues straight down the same shaft so the drone enters deeper strata through already-opened tunnels instead of returning to shallow layers. After clearing the field, the script calls `jump(Unlocks.Dynamite)` to locate the target band. Each blast consumes 1 Dynamite and `Dynamite.Explode(..., collectDrops: true)` credits actually destroyed blocks; native mines and coal ash boost blast propagation, whereas blocks removed by cave-ins do not grant drops.

The entrypoint checks dynamite stock before each blast and samples target, hardness, and window progress every 16 digs. Because the game may still permit plain hand-digging at 0 dynamite, a bare `True` return does not prove sustained explosive drilling.

## Master Miner 60-Second Window

The achievement requires collecting **1,000,000 Blocks within 60 game-seconds** (~16,666.67 Blocks/s). `Simulation.RecordCollectedItem` passes `CurrentTime` into `Achievements.CollectItem`, which tracks a 60-game-second sliding window.

| Sample | Game-sec / Window | Net Blocks Gained | Notes |
| --- | ---: | ---: | --- |
| Early local seed 0 | 47.41 / 47.41 | 1,000,035 | Full tech, 1M Block & Dynamite, ample Power |
| Early local seed 1 | 52.35 / 52.35 | 1,044,395 | Same setup, timed from init |
| Early local seed 2 | 56.50 / 56.50 | 1,003,687 | Same setup, finite target |
| Live request 491 | Window 42.42s | 1,050,173 | Dynamic target, clean return, 0 errors |
| Current C# seed 1 | Window 49.37s (60s total) | 1,044,581 (1,474,855 total) | Includes dynamite-depletion check |

Earlier shallow-shaft scripts yielded only ~500.9 Blocks/s over 300s, whereas continuous deep drilling achieves ~17,700–24,600 Blocks/s. Deep blasts and minefield clears arrive in bursts, so linear extrapolation from the first 10 seconds underestimates full 60-second throughput.

## Iron & Quartz Prospecting

- **`prospect_iron()`** costs 1 Coal and returns the non-wrapping horizontal direction toward the nearest Iron ore (or `None`). Target choice also accounts for unexcavated overburden; `None` can mean either already aligned on the target column or no Iron in range, so digging is required to confirm.
- **`prospect_quartz()`** costs 1 Iron and returns the 3D Euclidean distance to the nearest Quartz within a 32-tile radius (or `None`). It does not return coordinates or direction.
- **Altitude sensitivity**: digging changes current altitude, terrain, and which ore is closest. Multi-point triangulation must account for each anchor's real altitude and re-read after preparing all anchors; because different anchors may lock onto different ore deposits, triangulation only guides the next drill hole and requires bounded fallback.

Verified against `Drone.ProspectIron`, `Drone.ProspectQuartz`, and `FindClosestOre*` (mirrored in [World.cs](../local_simulator/headless/Native/World.cs)). In full-tech open fields, continuous sparse explosive drilling outperforms multi-hole prospecting setups because repeated shaft openings, shifting nearest targets, and multi-drone straggler recovery cost more than continuous deep blasts. Leaderboard runs without free dynamite or jumps follow per-board strategies in [lb_ores](../leaderboard/research/lb_ores/README.md), [lb_ores_single](../leaderboard/research/lb_ores_single/README.md), and [lb_fastest_underground_reset](../leaderboard/research/lb_fastest_underground_reset/README.md).
