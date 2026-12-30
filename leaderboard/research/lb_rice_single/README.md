# Rice · Single-Drone (`lb_rice_single`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

### Proof progress

`lb_rice_single` · `Core:c40433ef7f29` · **rice ≥ 100,000** · Single drone · Full unlocks · Starting stock power=1000000000

**Only L0.3 is open.** L=101.215 s, global stopping ε=0.001 s. Engineering target pending.

| Stage | Status | Evidence and admission |
| --- | --- | --- |
| L0.1 | Proved | ε=0.001 [Scoring and credits](#rice-proof) |
| L0.2 | Proved | [Necessary time](#rice-proof) ≥101.215 s |
| L0.3 | Open | Compare credible alternatives, prove feasibility and give session target T, uncertainties and rejection criteria. |
| L1 | Blocked | Reconcile costs, critical path and joint interventions against a jointly feasible budget. |
| L2 | Blocked | Only after L1 may a candidate be written, checked for syntax and AST size, and screened twice. |
| L3 | Blocked | Require paired seeds, independent holdout, random validation and target evidence. |
| L4 | Blocked | Reconcile full live statistics, deviations and failures for the same revision. |

**Premise review · open.** At least 782 plants. Two clay levels allow at most 128 plants per full generation segment, requiring 7 segments or 13 using only the first level. Collapse can expose neighbors. Clear preserves water but removes workers, resizing keeps states. Only a ripe harvest pays rice. The dig callback is empty. No other worker can clear or reschedule this worker. Plant and harvest alone excluding the last charge need 1563×0.032922=51.457086 seconds, stronger than water alone. Compare wet-cell reuse, second layers and shallow resets.

Evidence · Execution 1525–1556 · Farm 520–540 · World 912,1407–1413 · WorldFeatures 686–701 · World 4932–4968 · Farm 1688–1725,1854–1922. These are necessary conditions and conditional comparisons. No engineering target or stopping decision follows.

#### Independent route comparison

**Reset or reuse.** Let h₁ and h₂ be first-layer cover per column in hardness-1 digs for the two policies. Standard actions cost 200 ticks, hardness 1 costs 238 and dry terrace costs 475. Two single-layer plants cost 8×200+476h₁ versus 7×200+238h₂+475 with one move merged. Reuse requires 2h₁−h₂>275/238≈1.1555 plus differential waiting, reset and control ticks divided by 238. Collapse changes both means. Equal means of 1.1 give 136.68 versus 137.53 s for 782 plants, while 1.5 gives 148.93 versus 143.66 s. After six full double layers compare 14 fresh columns against seven replanted columns including last-plant delay.

**Internal comparison (133.399 s simulated reference).** Before waits and control, pure single layers need h₁<0.993 and double layers h₂<0.831. Both scenarios miss. Count free neighboring exposure first.

**Why a shallow reset rarely works.** Farm 2238–2246 and 2396–2444, World 4932–4968 and 5042–5064, WorldFeatures 66–113, Collections 270–277. Pretended depth 16 selects generation settings. The actual first chunk starts at zero. Offset zero overlaps the reserved surface. Offset one still intersects every recorded hard patch, even if a tile was skipped. The 8×8×16 volume has eight 4×4×8 regions. With independent uniform draws the first chunk passes only with probability 0.5×0.35⁸≈0.000113. Even free probing costs about 292 s in resets per success. For the second chunk, the test box ends at absolute 16 and the minimum is already ≥16. Same-chunk patches cannot intersect it. On a 256-layout noise approximation (Python seed 42, start 16 or 17, nonwrapping cardinal collapse), the 14-cell U plus four single-use links takes 54.69 dirt digs per band. Ten bands take about 132.51 s before watering and interpretation. The attractive 38.52 digs assume a free 16-level shaft and are invalid.

[LeaderboardSO](../../../local_simulator/headless/data/assets.json) · [WorldFeatures.cs L686](../../../local_simulator/headless/Native/WorldFeatures.cs#L686) · [World.cs L1282,1322](../../../local_simulator/headless/Native/World.cs#L1282) · [Farm.cs L591,1854](../../../local_simulator/headless/Native/Farm.cs#L591) · [Proof and admission](../README.md#proof-and-admission)

### L0.1 scope

Up to 8×8, one drone · dig enabled, plant enabled · generation inputs ClayFeature (1, 16) · [Shared rules](../README.md#resource-board-premises)

Rice requires clay. Planting makes a terrace and maturity makes it dry. Till requests soil and cannot be assumed to restore clay. Track ground, depth, water and maturity separately.

782 healthy harvests leave 96 spare. A loss of 64 per infected plant permits only one. Compare deeper digging, switching columns and resets by next plantable depth. Preserve the last dig and ripening order when one plant short.

Source lines · WorldFeatures 686–701 · Farm 558–585,591–613 · Execution 1570–1574

**Conditional check.** With 64 positions, 782 plants imply at least 718 repeat coordinates. This survives resets but does not imply 718 digs. Keep coordinate and world generation separate.

#### Rice proof

**L0.1 · Astra, 2026-12-27.** Use the header build and [session rules](../README.md#resource-board-premises). Register ε=0.001 s for global stopping at submission resolution. Starting rice is zero. Only the rice entity drops rice. It has no seed cost, swap or companion. Clay and terraces give no boost. Level 8 yields 1×2⁷=128 or 64 infected. Occupied or unsuitable cells reject planting. Early harvest destroys without credit. Empty harvest, till, collapse, digging and reset pay no rice. Spending increases demand. Successful planting and harvesting cost 200 operations each, with credit before cooldown. See EntitySO.rice, UnlockSO.rice, GroundSO.dry_rice_terrace, World 842, 912, 1287, 1384–1413, Farm 520–540, 558–614, 1020–1040 and Execution 1525–1556.

World 4932–4968 samples column depth via chunk noise. Failed placement and collapse can remove capacity. World 1516–1525 samples growth on restart. Farm 1674–1725 applies random decay every 0.1 s and retains cell water across clearing while removing plants. Use observed ground, depth, inventory, water, maturity and action returns without hidden layers, future draws or shared locals. Canceled workers retain only posted credits. Timers win ties. Check final stock after all workers exit. Shortfall, cancellation or code overflow invalidates the session. Infinite retries cannot score. Include the last round at 7200 s and retain seed dependence.

**L0.2 · Charging the harvest gaps.** Keep only plant and harvest events contributing rice. There are at least 782 pairs. Waive the last cooldown. Reserve 200 ticks for each other event and 200 more for each interval between successive events. This gives (4×782−2)×200 ticks or 102.914172 s before discounts.

After planting, a discounted dinosaur departure writes a segment over the crop (World 3978–4030). Rice cannot be swapped. Staying on the plant takes at least 4.799/5 s of natural growth or another 200-tick fertilizer action. After harvest the dry terrace cannot take a seed. Restoring clay or resetting costs at least one action (WorldFeatures 686–701, Farm 558–614, Execution 1800, 1898, 2108). Moving can be cheaper only under the dinosaur hat.

Treat each hat separately. New instances start at 400 (World 3894, 4181). Each acceleration requires an apple departure, cᵢ=cᵢ₋₁−⌊3cᵢ₋₁/100⌋. The tail grows on each such departure, so n≤64. A credited rice harvest cannot simultaneously leave an apple. Re-equipping on that cell already pays a full action. Thus apple steps are separate from the charged first departure or ground restoration. For n=1…64, Σᵢ₌₁ⁿ cᵢ≥64 max(0,200−cₙ), with c₆₄=71. This covers all discounts for plants already present at the first growth, even if all 64 cells held rice.

Any new rice harvested while the same tail persists must have grown in place. Natural waiting covers the extra discount. Otherwise allow one 129-tick discount per bag. Farm 982–983, 1336–1344 and Execution 1660–1719 supply at most 80 bags before 101.25 s. Later finishes already exceed the bound. Earlier finishes require ≥102.914172−80×129×0.00016461=101.2153968 s. Session rounding and truncation give **L=101.215 s**. [Calculation](../../../local_simulator/bounds/benchmark_bounds.py). U, Δ and T remain open.

### Existing implementation and observations

On 2026-12-30, upgraded to **v08 (`B1 -> A3 -> B2` phase swap unlocking odd `A23`/`B41`, `d2=4`, `exM=1` 9-band + 19 blind digs at `(0,0)` + selective borderline `get_water()`)** via [rice_single_gen.py](rice_single_gen.py) and [lb_rice_single.codegen.json](lb_rice_single.codegen.json) (`3,332` lines, `17,889` AST nodes; passes `generate.py --check`, native C# `--syntax-only`, zero function-as-bool AST scan, and `micro_audit.py` OK):
- **Rust 2,000-seed zero-drop stress (`seeds 1..2000`)**: **`2000/2000` passed** (`0` drops, `0` failures, `min_rice = 100,096`), mean **`132.6950 s` (`2:12.695`)**, `SD = 0.3332 s`, `SE = 0.0075 s`, 95% CI **`[132.680, 132.710] s`** (range `131.558–134.022 s`); consistent across all four disjoint 500-seed blocks (`1..500: 132.6923 s`, `501..1000: 132.7020 s`, `1001..1500: 132.6900 s`, `1501..2000: 132.6959 s`).
- **Rust independent unseen holdout paired (`seeds 1001..1500` vs v07)**: `133.3969 s → 132.6900 s` (**`−0.7069 s`**, 95% CI `[−0.7235, −0.6903] s`, **`500/500 = 100.0%` wins**).
- **Rust 60-run OS-entropy random**: **`60/60` passed**, mean **`132.6248 s` (`2:12.625`)**, `SD = 0.3354 s`, 95% CI `[132.538, 132.712] s`, range `131.958–133.242 s`.
- **Native C# paired cross-check**: `seeds 1..4` `133.4951 s → 132.9403 s` (**`−0.5549 s`**, `4/4` wins, `0` unexpected warnings); extended `seeds 1..12` `133.5073 s → 132.8739 s` (**`−0.6334 s`**, `mean_dig: 655.5 → 651.9`, `mean_can_harvest: 947.1 → 271.7`, also ahead of pure-static `stat10` `132.8808 s`).

Four key breakthroughs over v07 (archived to `history/20261227_v07_2m13.399s_8eabae3.py`):
1. **`B1 -> A3 -> B2` phase swap (zero `B2` waits/checks + topological unlock)**: Moving `A3` before `B2` expands the `B1 -> B2` growth window from `~3.10 s` to **`~4.55 s`** (`>> 3.44 s` worst Band-8 grow time), giving `0/184,500` unripe `B2` events across 500 seeds and eliminating all `B2` waits and `can_harvest()` calls (`−0.18 s`); crucially, `B` now only needs to be a **Hamiltonian path** (not a closed cycle), unlocking odd `|A| = 23`.
2. **Odd `A23`/`B41` (`d2=4`, `exM=1`) + zero-loss Band-0 skip at `A[2]`**: `9 × 87 − 1 = 782` crops removes all 8 late `B3` replants/detours, cuts non-wrapping `d >= 2` tiles from `6` to `4` (minimum feasible from `(0,0)`), drops `exM` from `2` to `1` (`1,367 → 1,359` moves, `−8` moves), and trims Rust 500-seed mean total digs from `651.28` to `647.46` (`−3.82` digs); skipping `A[2] = (0,2)` (`lost_d1 = 0`) on wet Band 0 absorbs early `A2` arrival with zero wait.
3. **Mathematically guaranteed `19` blind digs at `(0,0)`**: Per `World.cs:4932–4955`, `OpenSimplexNoise.Evaluate(0, 0) == 0.0` identically, forcing `D(0,0) ∈ {19, 20}` on every seed; upgrading `(0,0)` from `15` to **`19` blind digs** + `if not plant(Rice): dig(); plant(Rice)` guarantees zero overshoot.
4. **Hybrid static + selective borderline `get_water()`**: Zero `get_water()` checks across all 41 `B41` tiles, `A[17..22]`, and Bands `0..4`; static `Water(4)` on Band 4 for tightest `A[0..4]` (0 checks covering Bands `4..8`); selective `if get_water() < T: use_item(Water, 4)` on only `36` borderline `A` slots in Bands `5..8` (`B5: 5..9`, `B6: 5..12`, `B7: 5..15`, `B8: 5..16`) paired with conservative safe `can_harvest()` masks (`B4: 5..11`, `B5: 5..13`, `B6: 5..16`, `B7: 0..20`, `B8: 0..22`), beating pure-static `stat10` (`132.7229 s`) by `−0.031 s` with `2000/2000` zero-drop reliability.

Interpreter cost checklist: total VM is ~`728` ticks (`0.12 s`), dominated by irreducible `while not plant(Rice): dig()` probes and conservative `can_harvest()` guards; all applicable zero-tick techniques (`continue` polling, `while not plant(Rice):` probing, local aliases `Rice`/`Water`, 19 blind digs at `(0,0)`, check-free `A3`/`B2`/Bands `0..3`, shared `_band_early` keeping AST at `17,889`) are applied; blind-dig unrolling on `A1[1..22]`/`B1` is inapplicable due to rare (~`0.1%`) `|dz| == 2` steps. [Current Script](../../scripts/lb_rice_single.py) · [Progress Summary](../../leaderboard_progress.md)

Prior version **v07 (non-cycle `A22`/`B42`, `d2=6`, `exM=2` 9-band staggered-layer)** (2026-12-27):
- **Rust 3 disjoint fixed-seed paired blocks (`400` pairs total, `0` failures, `0` warnings; combined `−0.1274 s`, 95% CI `[−0.1637, −0.0910] s`, `246/400` wins)**:
  - `seeds 1..100`: `133.520 s → 133.351 s` (**`−0.1694 s`**, 95% t-CI `[−0.2499, −0.0888] s`, `67/100` wins);
  - `seeds 101..200` (independent holdout): `133.480 s → 133.410 s` (**`−0.0708 s`**, 95% t-CI `[−0.1357, −0.0059] s`, `58/100` wins);
  - `seeds 201..400` (independent holdout): `133.536 s → 133.401 s` (**`−0.1346 s`**, 95% t-CI `[−0.1861, −0.0832] s`, `121/200` wins).
- **Rust 1,000-seed zero-drop stress (`seeds 1..1000`)**: **`1000/1000` passed** (`0` drops, `0` failures), mean **`133.399 s`** (`2:13.399`, `SD = 0.373 s`, range `132.463–134.663 s`).
- **Rust random adaptive (`12` runs)**: **`2:13.305` (`133.305 s`) ± `0.321 s`** (`12/12` passed, `0` failures).
- **Native C# 4-seed paired (`seeds 1..4`)**: `133.807 s → 133.495 s` (**`−0.3120 s`**, `3/4` wins, `0` failures).

Key change over v06 (archived to `history/20261224_v06_2m13.467s_aefc43d1.py`): relaxing `A22` from a closed torus cycle to a non-wrapping path starting at `(0,0)` and ending at `(1,6)` trades `+2` transition moves/band (`1,349 → 1,367` total moves, `+18` moves ≈ `+0.593 s`) to cut non-wrapping `d >= 2` tiles in `B42` from `9` down to `6` (`d1: 33 -> 36`), eliminating ~`1.4–2.0` Dirt digs per band for a verified net `−0.127 s` gain across 400 pairs. [Current Script](../../scripts/lb_rice_single.py) · [Progress Summary](../../leaderboard_progress.md)

Prior version **v06 (`Torus-22` 9-band, zero-internal-wrap `A22`/`B42` dual loop)** (2026-12-24):
- **Rust 55-run random (`7,340.7 s` game time, OS entropy)**: **`2:13.467` (`133.467 s`) ± `0.122 s`** (95% CI, `SD = 0.450 s`, `SE = 0.0606 s`, `55/55` passed, `0` failures, range `132.447–134.337 s`) — **`−1.341 s` faster than Steam `#1` (`2:14.808` / `134.808 s`)** and **`−3.974 s` faster than prior live `2:17.441`**!
- **Rust 100-seed repeatable paired (`seeds 1..100`)**: `137.405 s → 133.520 s` (**`−3.885 s`**, 95% CI `[−3.989, −3.781] s`, **`100/100` wins**).
- **Rust 1,000-seed zero-drop stress (`seeds 1..1000`)**: **`1000/1000` passed** (`0` drops, `0` failures), mean `133.530 s` (`SD = 0.382 s`, worst seed `134.770 s` still strictly faster than World `#1`!).
- **Native C# 8-seed paired (`seeds 1..8`)**: `137.398 s → 133.766 s` (**`−3.632 s`**, 95% CI `[−4.015, −3.249] s`, **`8/8` wins**, strictly `100,096` Rice on every seed, `0` failures).

Core breakthroughs over v05 (`Torus-20` 7-band, archived to `history/20261216_v05_2m17.441s_6fe22f2.py`):
1. **9-Band First-Crop Ratio (`R9`)**: Extending staggered bands from 7 to **9 full bands** cuts hardness-2 `Dry_Rice_Terrace` digs from `378` down to **`206`** (`−172` h2 digs), trading `+63` moves + `clear()` + `~53` Dirt digs per extra band for a net `−0.75 s` to `−0.90 s` per band.
2. **Zero-Internal-Wrap `Torus-22` (`A22`/`B42`) Dual Loop**: Simulated-annealing search over zero-internal-wrap toroidal dual loops found `A22` (starts `(0,0)`, ends `(0,7)`, wraps once `(0,7)->(0,0)`) + `B42` with the exact same `206` h2 digs and `1,349` moves as `A20` R9 (`9×86 + 8 = 782` crops), while cutting non-wrapping `d >= 2` tiles in `B` from `12` to `9` (`−25` Dirt digs on C# seed 1, `695 → 670`) and widening `A1 -> A2` growth margin by `+2` tiles.
3. **Late-Band Replant Split, Minimal Re-Top & Safe Check Cutoffs**: Places the 8 extra B42 replants in Bands 7–8 (`p = [0,0,0,0,0,0,0,3,5]`), tops up only `A22[0..10]` with `Water(4)` in Band 4 (75 total `use_item` calls), keeps full `can_harvest()` on all `A2` (`22/22`), `B3` (`3+5`), and Bands `5..8` `B2` (`42/42`), and shares `_band_early` / `_band_late` helpers (`3,198` lines, `12,567` AST nodes). [Current Script](../../scripts/lb_rice_single.py) · [Progress Summary](../../leaderboard_progress.md)

Prior version (v05, 2026-12-16 live request `647` 53 runs `2:17.441`, C# random 60 runs `2:17.389`) established the Torus-20 staggered planting + per-band `clear()` water preservation paradigm:

1. **Partitioned Staggered Planting (`A20 -> B44` zero-jump dual loops)**: Breaks the old lower-bound constraint of "finishing layer 1 across the entire field before digging layer 2." Partitions the 8×8 grid into two 100% toroidal Hamiltonian closed loops:
   - **Leading loop `A20`** (20 tiles, a `(1,0)` non-contractible toroidal loop starting at `(0,0)`: `(0,0) -> col 1 (0..6) -> row 6 (2..6) -> col 6 (5..0) -> (7,0)`, wrapping `(7,0)->(0,0)`): plants layer 1 first, harvests upon maturity and digs away `Dry_Rice_Terrace` into layer 2 (`h -> h+1`), leveraging orthogonal auto-cave-in (`Dirt.auto=1` in `Farm.cs:1863-1870`) to clear the overburden on adjacent `B44` tiles down to layer-1 `Clay` for free (`0` Dirt digs, preserving 100% of two-layer yield).
   - **Trailing loop `B44`** (remaining 44 tiles, a single connected toroidal loop starting at `(7,1)` and ending at `(7,2)`): every band executes `A1 -> A2 -> B1 -> B2 -> A3 -> B3` with zero jumps and zero backtracking, using only **`191` movement steps** per band (`1` step fewer than a traditional 8×8 serpentine's `192` steps).
2. **Per-Band `clear()` Water Preservation with Zero Rock**: Confirmed via `Farm.cs:1688-1755` and `Execution.cs:1800-1815` that `ClearGrid()` does not reset `waterVolume`. Calling `clear()` directly before the last 5 bands and the final band replaces `1 Dry_Rice_Terrace + ~11 Rock + ~5 Dirt (1.134s)` with `clear (0.033s) + ~19 Dirt (0.745s)` while returning to `(0,0)` for free—zero Rock digs and no need to re-water the entire field.
3. **Cross-Band Water Zone Reuse and Final-Band 20-Tile Loop**: Band 0 fills all 64 tiles with `Water(4)` in one pass; Band 3 tops up only `A[0..12]` with 1 `Water(3)`; Band 5 skips the last 6 tiles of `B2/B3` (harvesting `122` plants); after `clear()`, the final band (Band 6) directly reuses `A20` (20 tiles, totaling `5×128 + 122 + 20 = 782` plants = `100,096` Rice), with the first 10 tiles reusing residual Band 3 water and only the last 10 tiles topped up with `Water(3)`, completely eliminating dead growth waits on a 14-tile final band.
4. **Static Unrolling and Zero-Tick Micro-Optimizations**: Bands 1/2/4 share `_band_plain(Rice)` keeping the script at `2,909` lines; replaced all 276 `while get_ground_type() != Clay: dig(); plant(Rice)` loops with `while not plant(Rice): dig()` (saving `k + 2` ticks per tile), replaced all 174 `while not can_harvest(): pass` loops with zero-tick `continue` (`2t -> 1t` polling granularity), and added 15 unrolled blind `dig()` calls at `(0,0)` after each `clear()` (since the first Clay layer always spawns at `z <= -16`); `A2` and the final band keep full-tile `can_harvest()`, `B2` checks only the first 8 tiles, `B3` checks only the last 12 tiles, and `A3` skips checks with a `> 11s` growth window.

2026-12-16 L3 formal local acceptance (vanilla 100k Rice target, C# native simulator, build `26732695`):

- **24 fixed seeds (`1..24`) matched pairing (`pair_report.py`)**: previous `137.567s` (wall clock `1.51s`) → new version **`137.291s`** (wall clock `1.57s`), paired mean diff **`-0.2764s`** (`95% t-CI: [-0.3691s, -0.1838s]`, **21/24 faster**, best `-0.5952s`, worst `+0.3740s`).
- **60-run default game-random sampling (`session.py`)**: mean **`137.389s`** (`2:17.389`), `SD = 0.337s`, `SE = 0.0436s`, 95% CI half-width `0.087s`, range `136.686–138.199s`, 60/60 passed, 0 failures, 0 dropped output (only expected `warning_cant_plant_on_ground`), wall clock `1.52s`.
- **100 fixed seeds (`1..100`) zero-yield-drop stress test**: **100/100 passed**, every run strictly yielding `100,096` Rice (0 yield drops, 0 failures), mean `137.319s` (range `136.451–138.127s`), wall clock `1.77s`.

## Eliminated and Unused Approaches

**2026-12-28** · East and north differed at only 5 of 18 first shafts. On 1,024 approximate terrains, choosing the better orientation with hindsight reduced extra digs per band from 49.571 to 48.660, short of 47.2. This model gives no hard bound. Against 133.320 s on Rust seeds 1–2, dirt first, clay first with fixed watering and clay first with adaptive watering added 0.194, 0.454 and 0.191 s. All stopped there with 782 plants, 782 harvests and 1,367 moves each. Wall times were 1.02, 0.95 and 1.03 s. See `.codex/tests/wave3/riceTranspose/`.

| Attempted Approach | Live / Simulated Performance | Reason and Applicability | Reference Code |
| --- | --- | --- | --- |
| Finishing each column before moving to the next | First seed 723.207s vs. 175.910s | Serializes growth waits across different columns | [20261107_rejected_efficiency_rice_ring.py](history/20261107_rejected_efficiency_rice_ring.py) |
| Static loop unrolling on the legacy 8×8 synchronous serpentine | 3-seed mean 148.263s → 148.443s | Legacy framework still carried full-field re-watering and heavy loop bodies; unrolling alone yielded no gain | 2026-11-15 comparison record |
| Single-layer planting only (12-band descent) | 8-seed mean 168.658s (+20.2s) | Total `dig` across 12 bands did not decrease while movement increased by `+12.6s` | 2026-12-13 L2 prototype |
| Fixed-center `(3,3)/(4,4)` digging on 8×8 or digging `+1/+2` extra layers on the first tile | 6 bands `141.61–141.73s` vs. `141.54s`; extra digging caused net regression | Without terrain-aligned staggered layering, non-shaft Dirt cannot be reduced, and extra digging loses plants | 2026-12-13 L2 probe |
| Detouring to the deepest tile to drill a shaft then returning to `(0,0)` | 8-seed `143.969s` vs. `143.539s` | Round-trip movement and `get_pos_z()` overhead exceeded saved Rock, and this was superseded by per-band `clear()` zero-Rock | 2026-12-13 L2 probe |
| 6×6 inner-frame 20-tile staggered layering (Frame-20) | 8-seed best `138.930s` (+1.38s slower than Torus-20) | Contractible loop splits `I/O`, requiring `+2` entry steps and `+3` jump steps per band—30 extra steps total (+0.99s) | 2026-12-14 L2 prototype |
| 3-shell inside-out cascade (`I16 -> A20 -> O28`) | 8-seed without print ~`140.89s` | Double short windows (`I16` and `A20`) spiked cross-band re-watering costs (+2.5s), outweighing saving 23 Dirt digs | 2026-12-14 L2 prototype |
| `Pinch-24` (`|A|=24, |B|=40` toroidal dual loops) | 8-seed best `138.392s` (+0.84s slower than Torus-20) | Expanding `A` to 24 tiles increased Dirt digs in both `A` and the final band, net slower than `A20` | 2026-12-14 L2 prototype |
| Moving `[3, 5]` late replants from Bands 7–8 to wet Band 1 (`[8]`) | Rust S1 `+1.022 s` (4 variants `+0.976` to `+1.210 s`) | Saves 0 moves/digs; shifting `+1.42 s` earlier delays Bands 2–8 so all 64 tiles suffer extra exponential water decay (`e^(-0.01t)`), triggering late maturity waits | 2026-12-27 L2 attack |
| Shrinking `|A|` below 22 (`|A|=20`, `exM=0`) | Rust S1 `+0.422 s` | Losing `A` tiles increases `d >= 2` isolated tiles in `B` faster than `A1` dig savings | 2026-12-27 L2 attack |
| `till()` instead of hard dig / `place(Dirt)+dig(dir)` / fertilizer + cure / smaller world size | Disproven by mechanics and math (NO-GO) | `till()` preserves `hardness=2` and flat tops do not cave in; `place+dig` saves only `37t`, unable to offset 1 movement step; fertilizer + 5-tile cure still costs `240t > 200t`; smaller worlds cause band count to explode | 2026-12-14 L1/Astra proof |
| 2-Wave / 3-Wave cascade (`W1->W1_L2->W2->B1a->W2_L2->B1b`) | Real Rust `145–164 s` (`+12` to `+31 s` slower) | While `dryB1a` trims digs, placing `W2` adjacent to `W1` pushes `d2` to `9–12`, `W1<20` triggers multi-second waits, and splitting `B` adds `+9..+30` transition moves/band | 2026-12-30 real-sim attack |
| `9×A24` skipping tail `A[23]=(0,7)` + rotated `B2` cycle entry (`1,350` moves) | Rust 200-seed `132.6953 s` vs `A23_ex1` `132.6787 s` (`+0.017 s`, `2/200` `B2` unripe) | Saves `9` moves (`−0.294 s`), but `A24` costs ~`+0.76` digs/band and loses a secondary neighbor cave-in on `(1,7)` while `B2` rotation shrinks growth margin | 2026-12-30 real-sim attack |
| `A23` mixes & alt geometries (`1×A22+8×A23`, `sb0i27+1×A24`, transposed `A23_T`, end `(7,7)`, step-3 `z`-branching, interior starts `(1,0)/(1,1)`) | Rust 500-seed `+0.015` to `+0.57 s` slower | `1×A22+8×A23` (`132.709 s`), `sb0i27+1×A24` (`132.713 s`), transposed `A23_T` (`+0.024 s`), end `(7,7)` (`d2=8, +0.57 s`), step-3 branching (`d2=8, +0.435 s`), and interior starts all lose to `9×A23_ex1` | 2026-12-30 real-sim attack |
| Unrolling `A1[1..22]`/`B1` blind digs; Band-8 infected fertilizer; pure-static / single-shot watering | Blind-dig unroll `6/100` drops (`508.7 s`); fertilizer `132.82–132.87 s`; `stat10` `132.723 s`, `stag6` `132.711 s` | Rare (~`0.1%`) `|dz|==2` steps overshoot Clay on blind unroll; Band-8 `Water(4)` matches fertilizer's `200t` with zero infection risk; hybrid static + 36 borderline `get_water()` (`132.695 s`) beats both pure-static and broad polling | 2026-12-30 real-sim attack |

## Historical Official Versions

The table below is ordered by first commit date, and archives include the source code from that time. Full-run comments preserve their original reporting basis; early records with only a filename timestamp and no category specified are labeled "version note" and are not treated as formal local results.

| Date | Result (Live / Sim / Version Note) | Key Changes | Archived Code |
| --- | --- | --- | --- |
| 2026-11-06 | Not obtained (first underground rice version, no official full statistics yet). | Added single- and multi-drone per-column rice harvesting strategies and validation records | [20261106_v01_c3db5616.py](history/20261106_v01_c3db5616.py) |
| 2026-11-06 | 174.566s (build 26462009, 42-run official full statistics; request 345). | Upper/lower-layer rice pipelining with recorded full live-game improvement | [20261106_v02_2m54.566s_325dced2.py](history/20261106_v02_2m54.566s_325dced2.py) |
| 2026-12-06 | 2:28.522 (Live #9, request538 49 runs) / 2:28.542 (Sim 60 runs) | 8×8 three-pass serpentine, continuing descent in the same field, and deficit-based finale | [20261206_v03_2m28.542s_b4a0f91.py](history/20261206_v03_2m28.542s_b4a0f91.py) |
| 2026-12-14 | 2:17.602 (Live #1, request638 53 runs) / 2:17.513 (Sim 60 runs) | Torus-20 staggered planting + per-band `clear()` water preservation + final-band 20-tile reuse | [20261214_v04_2m17.513s_6fa110f4.py](history/20261214_v04_2m17.513s_6fa110f4.py) |
| 2026-12-16 | Live **2:17.441** (53 runs, request 647); C# random 2:17.389 (60 runs) | `while not plant(Rice): dig()`, zero-tick `continue` polling, 15 blind digs at `(0,0)` after `clear()` | [20261216_v05_2m17.441s_6fe22f2.py](history/20261216_v05_2m17.441s_6fe22f2.py) |
| 2026-12-24 | Rust random `2:13.467` (`55/55`); 1,000-seed `133.530 s`; live `2:13.466` | 9-band `R9` (`Dry_Rice_Terrace` `378 → 206`), zero-internal-wrap `Torus-22` (`A22`/`B42`) dual loop, late-band replant split `[3, 5]`, minimal Band 4 re-top | [20261224_v06_2m13.467s_aefc43d1.py](history/20261224_v06_2m13.467s_aefc43d1.py) |
| 2026-12-27 | Rust random `2:13.305` (`12/12`); 1,000-seed `133.399 s` (`1000/1000`); 3 disjoint blocks `400` seeds `−0.169 / −0.071 / −0.135 s`; C# 4-seed `133.495 s` (`−0.312 s`, `3/4`) | Non-cycle `A22`/`B42` (`d2: 9 → 6`, `d1: 33 → 36`, `exM=2`) trading `+18` transition moves for fewer Dirt digs across 9 bands | [20261227_v07_2m13.399s_8eabae3.py](history/20261227_v07_2m13.399s_8eabae3.py) |
| 2026-12-30 | Rust 2,000-seed **`132.6950 s` (`2:12.695`)** (`2000/2000` zero-drop); unseen holdout `500` seeds `−0.7069 s` (`500/500` wins); OS-random `60` runs **`2:12.625` ± `0.087 s`**; C# 12-seed `132.8739 s` (`−0.6334 s`) | `B1->A3->B2` swap eliminates `B2` checks and unlocks odd `A23`/`B41` (`d2=4, exM=1, 1,359` moves, zero `B3`); 19 blind digs at `(0,0)`; Band-4 static `A[0..4]` + Bands `5..8` 36 selective `get_water()` checks | [Current Script](../../scripts/lb_rice_single.py) |

<details>
<summary>Previous experiments and hypotheses (retired, limited to their original scope)</summary>

- Under the 9-band 782-crop paradigm, `1,349` moves is the exact lower bound (`1,358` visits minus `9` free `clear()` origins) and 8×8 bipartite parity locks non-cycle transitions to `exM ∈ {0, 2}`. Only a fundamentally different topology or cross-band water/dig paradigm could yield >`0.5%` further gain.

</details>

## Next Optimization Directions

Complete L0.3 first. Prove the following in order before implementation.

At least 782 plants. Nine bands covering 64 cells each with merged replanting require 9×64+782 visits and at least 1,349 steps after nine starts. This is conditional. Vary band count, revisits and transition times and price travel, digging and evaporation jointly.
