# Rice · Single-Drone (`lb_rice_single`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

On 2026-12-24, upgraded to **v06 (`Torus-22` 9-band, zero-internal-wrap `A22`/`B42` dual loop)** via [rice_single_gen.py](rice_single_gen.py) and [lb_rice_single.codegen.json](lb_rice_single.codegen.json) (passes `generate.py --check`, native `--syntax-only`, `AstCounter.exe = 12,567 <= 100,000`, and `micro_audit.py` OK):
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
| `till()` instead of hard dig / `place(Dirt)+dig(dir)` / fertilizer + cure / smaller world size | Disproven by mechanics and math (NO-GO) | `till()` preserves `hardness=2` and flat tops do not cave in; `place+dig` saves only `37t`, unable to offset 1 movement step; fertilizer + 5-tile cure still costs `240t > 200t`; smaller worlds cause band count to explode | 2026-12-14 L1/Astra proof |

## Historical Official Versions

The table below is ordered by first commit date, and archives include the source code from that time. Full-run comments preserve their original reporting basis; early records with only a filename timestamp and no category specified are labeled "version note" and are not treated as formal local results.

| Date | Result (Live / Sim / Version Note) | Key Changes | Archived Code |
| --- | --- | --- | --- |
| 2026-11-06 | Not obtained (first underground rice version, no official full statistics yet). | Added single- and multi-drone per-column rice harvesting strategies and validation records | [20261106_v01_c3db5616.py](history/20261106_v01_c3db5616.py) |
| 2026-11-06 | 174.566s (build 26462009, 42-run official full statistics; request 345). | Upper/lower-layer rice pipelining with recorded full live-game improvement | [20261106_v02_2m54.566s_325dced2.py](history/20261106_v02_2m54.566s_325dced2.py) |
| 2026-12-06 | 2:28.522 (Live #9, request538 49 runs) / 2:28.542 (Sim 60 runs) | 8×8 three-pass serpentine, continuing descent in the same field, and deficit-based finale | [20261206_v03_2m28.542s_b4a0f91.py](history/20261206_v03_2m28.542s_b4a0f91.py) |
| 2026-12-14 | 2:17.602 (Live #1, request638 53 runs) / 2:17.513 (Sim 60 runs) | Torus-20 staggered planting + per-band `clear()` water preservation + final-band 20-tile reuse | [20261214_v04_2m17.513s_6fa110f4.py](history/20261214_v04_2m17.513s_6fa110f4.py) |
| 2026-12-16 | Live **2:17.441** (53 runs, request 647); C# random 2:17.389 (60 runs) | `while not plant(Rice): dig()`, zero-tick `continue` polling, 15 blind digs at `(0,0)` after `clear()` | [20261216_v05_2m17.441s_6fe22f2.py](history/20261216_v05_2m17.441s_6fe22f2.py) |
| 2026-12-24 | Rust random **2:13.467** (`133.467 s`, 55/55 runs, `−1.341 s` `< #1`); Rust 1,000-seed `1000/1000` (`133.530 s`); C# 8-seed `133.766 s` (`−3.632 s`, `8/8`) | 9-band `R9` (`Dry_Rice_Terrace` `378 → 206`), zero-internal-wrap `Torus-22` (`A22`/`B42`) dual loop, late-band replant split `[3, 5]`, minimal Band 4 re-top | [Current Script](../../scripts/lb_rice_single.py) |

## Next Optimization Directions

- Both the current official live-game record `2:17.602` and simulation mean `2:17.513` have reached public `#1` (ahead of current `#2 = 2:18.416` by ~`-0.814s`).
- For further digging if desired, two low-cost refinements can be explored: (1) searching under the same `191` steps/band constraint for a 20–22-tile toroidal dual loop with higher coverage redundancy and fewer actual sloped `Dirt` digs than `2col(1,6,y=0..6)`; (2) porting the `Torus-20` staggered-layering idea to multi-drone `lb_rice` (even/odd-column or partitioned staggering to break past the multi-drone `#1 = 1:44.397` barrier).
