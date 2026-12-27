# Dinosaur (`lb_dinosaur`)

English | [简体中文](README.zh-CN.md)

## Current Strategy and Results

### Proof progress

`lb_dinosaur` · `Core:c40433ef7f29` · **bone ≥ 33,488,928** · No single-drone restriction · Full unlocks · Starting stock cactus=1000000000, power=1000000000

**v22 passed local L3.** T=425.000 s, L=7.261 s, ε=0.001 s. U and Δ remain open.

| Stage | Status | Evidence and admission |
| --- | --- | --- |
| L0.1 | Proved | ε=0.001 [Scoring and credits](#necessary-time) |
| L0.2 | Proved | [Necessary time](#necessary-time) ≥7.261 s |
| L0.3 | Proved | T=425.000 [Routes](#independent-route-comparison) [v22](#v22-four-step-routing-and-two-clocks) |
| L1 | Proved | [v22](#v22-four-step-routing-and-two-clocks) Host and helper budget |
| L2 | Proved | [v22](#v22-four-step-routing-and-two-clocks) 2/2 + 6/6 |
| L3 | Proved | [v22](#v22-four-step-routing-and-two-clocks) 40/40 + 30/30 + 30/30 |
| L4 | Open | Live run pending authorization |

**Premise review · open.** One hat, payout 32Σn². At cap b fill q=⌊1023²/b²⌋ segments by convexity. At least qb+⌈√(1023²−qb²)⌉ growth moves are required. Caps 470,750,1023 give 2284,1446,1023 even with unequal lengths. With step costs declining from 400 to 33 compare restart, local cycle changes and continued detours at the same visible state.

Evidence · World 3894–3963,3978–4024. These are necessary conditions and conditional comparisons. No engineering target or stopping decision follows.

#### Independent route comparison

**Finite ring recurrence.** For an unobstructed fixed cycle and uniform draws let m=1024−i after growth i, with distance d in [1,m], initially uniform. A preview excludes d. Departing a preview cell r<d redraws among r+1…r+m−1 excluding d. Summing redraws in order gives P(y|d)=[a^(d−1)−1{d+y>m}a^(d+y−m)]/(m−1) for m≥3, a=(m−1)/(m−2), 1≤y<m. Handle two free cells separately. The last departure still grows the tail.

Using the integer recurrence from 400 ticks, segments 1–200, 201–470, 471–750 and 751–1022 need about 69476, 69844, 43556 and 14159 steps, or 1013,379,237,77 seconds. Including the last departure gives 1706.25 seconds, or 1803.55 with 3 extra ticks per step. The first segment costs 59.4% of movement in this reference. A variable loop cannot assume free fallback after the exit is blocked. Prove access to free cells and the tail exit at each splice.

**Internal comparison (435.151 s simulated reference).** Even a free remainder leaves the first 200 growths over budget. Keep the fixed ring as fallback and require an exit after shortcuts.

**Can workers steer apples?** World 3982–4009 and 4058–4120 enumerate the connected surface at the head depth, excluding the head, body and apples. Workers and crops remain eligible. An occupied destination can prevent apple creation and a changed connected surface removes the target. Discard the budget based on blocking candidate cells.

**Conditional cost of freezing the cycle.** Require a contiguous body on the chosen cycle, head on an apple, switching from observed history and independent uniform future draws. For m=1024−i and forward distance d to the preview, V₂(d)=d+1 includes the final step. Use the transition P above to evaluate Vₘ(d)=d+ΣᵧPₘ(d,y)Vₘ₋₁(y) backwards. Extremizing over d gives 57779–58264 remaining moves at i=470, 14192–14431 at 750 and 9502–9698 at 800. At 33+1 ticks per step the maximum conditional means take about 326.08, 80.77 and 54.27 s. The 271.81 s budget difference between 470 and 800 must cover travel, decisions and reconnection across 330 growths. At 800 all other work must fit within 2313816 ticks to beat the simulation reference on that budget. Discontinuous bodies and decisions using unrevealed information are excluded.

[LeaderboardSO](../../../local_simulator/headless/data/assets.json) · [World.cs L3898,3959,3978,4065](../../../local_simulator/headless/Native/World.cs#L3898) · [Farm.cs L275](../../../local_simulator/headless/Native/Farm.cs#L275) · [Proof and admission](../README.md#proof-and-admission)

### L0.1 scope

Up to 32×32, one to 32 drones · dig disabled · [Shared rules](../README.md#resource-board-premises)

Only one dinosaur hat may be active. Growth occurs on leaving an apple. A successful new target reduces step cost by floor(0.03×current cost). Unequipping counts dinosaur cells on the field. Each spawned apple costs 64 cactus.

Use distinct tail orders on identical occupied sets. Update tip entry, reachable surface, apple and measured target. Model target reselection explicitly. Compare continuing and cashing out by remaining squared demand. Check whether helper occupancy changes invalidate fruit.

Source lines · World 40–69,530–546,3904–3959,3978–4118

**Conditional check.** Equal runs require ⌈1023/√k⌉ per run. Two at 724, three at 591 and five at 458 require 1,448, 1,773 and 2,290 total increments. These figures cannot exclude unequal splits. Carry residual squared demand.

#### Necessary time

**L0.1 · Astra, 2026-12-27.** Use the build, stock and limits above and [session scoring](../README.md). World 529–546, 886, 3904–4062. Preview pays nothing. Unequipping pays 32n² for n live segments. Only one hat can be active. Each apple departure adds at most one segment, including runs cut short by another drone. Only observable states and returns are available. Preserve draw order and timer priority. Core 12387–12437 checks net inventory after all workers exit. Cancellation, overflow, shortfall and nontermination cannot score. Include the last round crossing 7200 s with dependent seeds. Global stopping precision is one score unit, 0.001 s.

**L0.2.** Execution 1756–1774 charges 200 to equip. Grant growth and a new target every step. Set c₀=400 and cᵢ=cᵢ₋₁−⌊0.03cᵢ₋₁⌋. Waive each final cooldown. C(n)=200+Σ₁ⁿ⁻¹cᵢ≥(n−½)cₙ so C(n)/n² decreases. One segment run reaching 1023 already costs C(1023). Otherwise multiply Σn²≥1023² by the smallest ratio. Runs cannot overlap. Total ≥44114 ticks. At ≥164610 ns per tick under normal timing, the pathwise floor survives session conversion and truncation at L=7.261 s. [Recompute](../../../local_simulator/bounds/benchmark_bounds.py). No engineering target or near-limit claim.

### Existing implementation and observations

#### v22 Four-step routing and two clocks

**Route.** One tail of 1023 yields 32×1023²=33,488,928 bones. A fixed cycle models at 1706 s. Short runs pay repeated speed resets and one-sided steering lost 1.827 s on two pairs. Pursue the visible fruit directly through 80. From 81 to 470 loop over successful first moves and try the fallback before checking the sentinel. Cell zero remains valid. Unwind the comb, then use 16 helpers decoding 64 rows each. Two additional layers link both exits for four steps per lookup. Check occupancy at every step, stop at fruit, retain the safe arc on blockage and switch hats to settle. Other restart policies and switch points remain open.

**Budget.** Astra, 2026-12-28. Keep T=425.000 s. From 431.516 s subtract 5.400 for the clock, then 25,450 ticks for control flow and about 7,891 lookups at 0.00016461 s each. This leaves 4.37 s above 420.63 for waiting, transitions and random variation. Rebuild the 65,536-entry clock from the tail with fewer than 1025 steps left. Growth advances only the head. Other moves advance both clocks. Restore the tail at t−eaten after a safe arc. Half move cost, half VM cost and both saved 160.46, 24.55 and 204.47 s in diagnostics only. Reject on either failed paired block, a random mean above target or lost output.

**Validation.** The two-step version won 40 pairs but averaged 426.833 and 425.662 s in random batches. Four-step candidate 268b293f510f saved 8.032 s on two and 5.892 on six against the clock version in 8.90 wall seconds. Seed 9 hit the wall limit in a continuous batch and finished alone in 2.2 s. A lower concurrency batch returned incomplete dependencies. Separate odd and even seeds into independent processes and compare both versions under matching limits. Seeds 1–20 improved 431.516→420.225 s with paired 95% interval [−11.864,−10.719]. Seeds 101–120 improved 433.006→421.962 s with [−11.701,−10.385]. All 40 won in 40.55 wall seconds. Default 30 averaged 424.933 s and five batches of six averaged 424.250. All 60 averaged 424.591 s, SD 10.476, approximate 95% interval [421.885,427.298] crossing T. Random sampling took 59.87 wall seconds with no failures, warnings or dropped output. See .codex/tests/wave5/dinoLink and dinoSplit/l3.

**Costs.** C# seed 1 took 125.016 wall seconds and 430.410 game seconds, down 11.712 from v21. All 75,732 move origins, destinations, results and costs match the clock version. Host VM ticks fell from 262,713 to 228,219 and wait time from 0.285 to 0.279 s. The first six hot lines decode in parallel. Links depend on exits, clock construction and tuple returns occur once or per chunk, timestamps require mutation and the dynamic sentinel runs only at fruit. Keep exit checks. Four host timestamp checks account for 95,397 ticks.

Candidate line and interpreter ticks · `483=6291456, 406=3145728, 478=3145728, 405=2097152, 409=1048576, 410=1048576, 454=327680, 423=65536, 264=24444, 283=24087, 302=23673, 320=23193, 434=16384, 436=16384, 437=16384`

#### v21

2026-12-27 · v21 keeps the full-length run, the switch at 470 and the safe arc. Twelve helpers link each preferred and fallback exit to its next transition. The first move selects the actual successor. On the second move an integer stamp below `first + 1` is equivalent to a stamp at most `first`. An apple or a blocked pair of exits still ends the step immediately.

All 30 random Rust runs reached the goal without warnings, averaging **435.151 s** (SD 13.967 s). Against v20, seeds 1–20 improved from 433.990 to 431.516 s with 19/20 wins and a paired 95% CI of [−3.159, −1.788] s. Holdout seeds 101–120 improved from 435.570 to 433.006 s with 18/20 wins and a CI of [−3.359, −1.770] s.

C# seed 1 reproduced all 75,732 movement attempts. Main-drone interpreter cost fell from 315,709 to 299,823 ticks and total time fell from 444.605 to 442.122 s. The stamp list must remain writable. Tuple returns are confined to setup and table decoding.

On 2026-12-23, **v20 (Right-Packed Dual-Tree + matched `COMB_R` unwind + earlier `switch=470` + Phase 1b 2-step pre-unpacked loop)** lowered the Rust adaptive random mean across **17/17 rounds** to **7:17.114** (`437.114 s`, SD `11.95 s`, fastest `403.01 s`, 53/53 full-board 33,488,928 Bone, 0 warnings), roughly **37.7 s** faster than v19 (**7:54.767**). Paired fixed-seed validation won **16/16** on Rust dev16 (**−41.935 s**, `472.69→430.75 s`), **16/16** on Rust holdout16 (**−40.555 s**, `474.37→433.81 s`), and **4/4** on native C# cross-check (**−31.470 s**, `471.69→440.22 s`); native AST is **43,219 / 100,000** and `generate.py --check` passed. The latest live record remains v19's **7:56.578** (Steam **#9**, request `654`, 16 runs), queued for live refresh. [Current Script](../../scripts/lb_dinosaur.py) · [Progress Summary](../../leaderboard_progress.md) · [Public Snapshot](../../status_snapshot.md)

**v20 Core Upgrades**: [Generator](dinosaur_gen.py) · [Template](lb_dinosaur.py) · [Recipe](lb_dinosaur.codegen.json)

1. **Right-Packed Dual-Tree (`dt_side='R', dt_w=0.8, dt_hb=1.0`) + Matched `COMB_R` Unwind + `switch=470`**: Packs Phase 1 pursuit into a right-side dual-tree layout to slash mid-game detours and blocked moves, paired with a matched `COMB_R` unwind and an earlier `switch=470` merge threshold.
2. **Phase 1b 2-Step Pre-Unpacked Loop (31-Helper Zero-Wait) & Boundary Fix**: 31 parallel helpers pre-unpack 2-step jump tables with zero main-drone wait; unbounded `while` guards and the `first = t - eaten` handoff fix guarantee 100% full-board completion.

*(Historical v19 acceptance: 2026-12-16 C# random 20-run mean **7:54.767** / `474.767 s`, fixed seeds 1–20 paired **−49.016 s** vs v18 with 20/20 wins, live request `654` **7:56.578**; AST 28,873.)*

Underlying v19 architecture retained:

1. **Inward-Dive-Penalized 2-Stage Staggered Pursuit (Zero Extra VM)**: The generator builds 1,024×1,024 staggered-grid tables via reverse Dijkstra with edge weight `(hb if horizontal else 1.0) + w * wd(v) + (ip if wd[v] > wd[u] else 0.0)`, explicitly penalizing dives toward the board interior so the snake orbits outer rings before diving straight to the apple at the last moment. Apples 1–80 use low-weight `pol0` (`w=0.04, hb=0.80, ip=1.0`) to keep early speed premium `P` low; apples 80–510 switch to `pol1` (`w=0.20, hb=0.90, ip=3.5`), slashing mid-game steps and blocked moves.
2. **29-Helper Parallel Unpacking + Sentinel Bound-Move Hot Loop**: Alongside 1 `half_tables` helper, 29 parallel drones unpack `pol1`'s 1,024 rows into direct `(North.move, next_c, fb, alt_c)` tuple tables with sentinel `'8'` (`alt_c < -100`) at the target cell. All 29 helpers finish well before apple 80 (`wait_for` totals ~0.15 s), allowing apples 80–510 to run an 8× unrolled dict-free hot loop.
3. **60-Entry Zero-Wait Merge**: At apple 510, the snake unwinds onto a 100% staggered-compatible 2-strip Dual-Half Zipper base cycle and enters Phase 2 immediately at any of 60 UP/DOWN tooth entries once `unwound >= eaten + 2`.
4. **O(1)-Integer Dual-Half Zipper + Triple Re-entrant + Ultra-Low-VM Fast Paths**: Each `16×32` half splits into a complementary UP pass (`x=31/15`, variable tooth depth `k_t in 0..14` grabbing apples without backfilling) and DOWN pass (`x=16/0`, sweeping the exact complement `[x0..x1-k_t-1]`), preserving an exact 1,024-cell Hamiltonian cycle with zero holes. Consecutive `k_t=0` DOWN teeth form multi-row 15-wide bands (height up to 30) with triple re-entrant optimization (Case 1 even row, Case 2a odd row `lx=0`, Case 2b odd row odd `lx`, sharing one `14×r` 2×2 macro-tree table). Safety uses O(1) integer checks (`cur_step`, `last_int[2][15]`, `debt`) with strip/tooth-level UP direct jumps and empty-comb DOWN fast sweeps.

| Native C# Fixed Seeds 1–20 | Full Board | Mean Game s | Paired Mean Delta vs. Baseline & 95% CI (s) | Faster Seeds | Wall-Clock s |
| --- | ---: | ---: | ---: | ---: | ---: |
| Previous Baseline v18 (`e1e4fdd`) | 20/20 | 525.480 | — | — | 45.95 |
| **Current Official v19 (Inward-Dive 2-Stage + 29-Drone Unpack + Dual-Half Zipper Re-entrant)** | **20/20** | **476.464** | **−49.016 [−58.692, −39.340]** | **20/20** | **117.81** |

Every paired round collected **33,488,928 Bone** with zero failures, zero warnings, and zero dropped outputs; v19 won all 20 seeds (best **−77.513 s**, worst **−2.026 s**, sample range **445.730–511.202 s**, SD **17.451 s**, paired SE **4.623 s**). Under vanilla `game_leaderboard_random` across 20 rounds, 20/20 completed **33,488,928 Bone** totaling **9,495.346 game seconds** with zero failures, zero warnings, and zero dropped outputs: unbiased mean **474.767 s** (**7:54.767**), SD **12.178 s**, SE **2.723 s**, 95% CI **[469.068, 480.467] s** (**7:49.068–8:00.467**), sample range **450.312–499.078 s** (**7:30.312–8:19.078**), wall-clock **117.53 s**. Codegen verification `generate.py --check` passed, native syntax passed, and native AST is **28,873 / 100,000** nodes. Receipts: `.codex/tmp/swarm/verify/dinosaur/l3_final/{base_s1_20,cand_s1_20,pair_s1_20,cand_rand_20}.json`.

*(Historical v18 acceptance: 2026-12-08 fixed seeds 1–20 averaged 525.480 s vs. v17's 543.099 s, −17.619 s; `game_leaderboard_random` 14/14 averaged 517.672 s, SD 17.597 s, AST 20,597.)*

## Eliminated and Unused Approaches

**2026-12-28** · **Midgame fallback reversal.** Between fruit 80 and 470, 95 long paths accounted for 18531 of 27386 moves. Swap preference once after taking a fallback if both next choices increase distance. Static checks covered 1048576 combinations with 206206 sparse entries. Cutting 1500 moves at up to 13000 additional ticks would take 424.591 s to about 418.6 s. The two Rust variants saved 1.644 and 2.914 s over two pairs but lost 4.532 and 3.685 s after three. Both stopped. Carrying cell IDs in tuples improved only the first pair. The next two still took 437.468 and 419.753 s against 416.765 and 402.870 s for v22. Hindsight shortcuts did not establish an online gain. Four-worker screening took 24.29 and 15.82 wall seconds with baseline reuse. See `.codex/tests/wave8/dinoTurn/{s2x4,v2x4}`.

**2026-12-28** · Four-direction reentry. On Rust seeds 1 and 2, v22 averaged 416.673 s. Checking right-angle paths through leg 30 with a final directed leg at least as long as the tail averaged 418.334 s. Selecting reverse turns offline and checking the directed continuation online through leg 48 averaged 418.490 s. Both passed syntax and all four runs finished without warnings. The candidates took 2.72 and 2.71 wall seconds. Neither advanced. On v22 C# seed 1, collecting 31 results between 62.109 and 62.297 s involved 0.158 s of waiting. This does not establish candidate wait times or rule out other four-direction routes. See .codex/tests/wave7/dinoFree and wave5/dinoSplit/l3/bar.jsonl lines 2583–2613.

**2026-12-28** · Keep v22. Specializing 1980 cell functions for scalar timestamps used 102724 native nodes. Syntax passed but the 100000-node limit rejected the script. The second version used 98746 nodes and transferred timestamps once per fruit. Two seeds slowed from 416.673 to 421.045 s. Candidate wall times were 0.37 and 2.84 s. Neither advanced. See .codex/tests/wave6/dinoSlot.

**Conditional early routing costs.** Split the v22 C# seed 1 trace whenever the cost of a successful move falls. Under World 3978–4062 the first move grows the body. Index the original tail from j=0 toward the head. At step t allow entry into original cells j≤t−2. Expand reachable sets with fixed starting bodies and recorded endpoints, ignoring collisions with newly added segments. In 79 legs, 2359 successful moves cost 59.172 s, with 191 other attempts. On the directed lanes, potential savings over legs 1–10, 11–25, 26–50 and 51–79 are bounded by 0, 0.942, 2.057 and 1.849 s, or 4.847 total. Four directions allow 8.761 s, leaving at most 3.761 s for routing and rejoining to save 5 s on this trace. The starts need not be jointly attainable and changed moves can redraw future fruit. This bounds only successful moves for fixed endpoints. See .codex/tests/wave6/distance.cjs and distance.json.

**2026-12-28** · Retain the candidate separately from v21. The target was 425 s. Steering by one occupied target face after apple 470 added 1.827 s on Rust seeds 1–2. Using both release times saved 2.765 s on two pairs and 2.637 s on six but only 1.218 s on 101–120 with interval [−4.227,+1.792]. Candidate 6d8489378ff9 restored v21 routing. After apple 80 a worker builds 65,536 linked tuples in reverse order, placing short chains first for copying. The first decoder returns the transition table too. Unpack the clock only on success, reconnect after a safety arc and rebuild with fewer than 1,025 steps left. Two and six pairs saved 3.719 and 4.803 s. Screening took 5.45, 6.15 and 5.33 wall seconds. All 40 pairs won. Seeds 1–20 and 101–120 averaged 426.116 and 427.307 s with differences −5.400 [−6.058,−4.742] and −5.699 [−6.550,−4.849] s. Two random samples of 30 averaged 426.051 and 430.815 s in 8.58 and 11.68 wall seconds. Both missed T. C# seed 1 took 436.046 s in 79.512 wall seconds with 33,488,928 bones. Move attempts stayed at 75,732 and main VM ticks fell from 299,823 to 262,713. Even eliminating all 16,039 ticks at line 217 saves only 2.640 s on this run. See `.codex/tests/wave4/{dinoFaces,dinoCheck/l3,dinoClock/l3}/`.

**2026-12-28** · For apples 80–470 an offline table chose obstacle probes and the host used two-step timestamps to decide which exit to try first. The 418.43 s forecast needed 5200 fewer moves within 70000 extra ticks. Both variants passed syntax. Seeds 1 and 2 averaged 428.425 s at baseline and 453.123 and 447.073 s on the candidates, losses of 24.698 and 18.648 s, wall 6.78/7.05 s. No expansion or verified step saving. The parity revision remains a generator draft. See .codex/tests/wave3/dinoProbe/.

**Completable suffixes (Rust).** Starting at 470 apples lost 0.441 s over two seeds. Starting at 465 timed out. Tracking from 463 and switching at 470 (`b2fc8d38`) passed generation checks and 50444 short prefixes. Two initial wins averaged −7.165 s. Stage two timed out with five workers. At two workers seeds 1–4 all reached the goal with differences −5.490, −8.840, +0.802 and +26.781 s. Screening stopped at +3.313 s. Wall times were 6.33/14.63 s. The 7200/595 game-second caps differed, so the formal comparison was rejected. The 433.5 s target and long-tail safety remain unverified.

| Attempted Approach | Live / Simulated Performance | Reason & Applicability | Reference Code |
| --- | --- | --- | --- |
| Forced-exit penalty / two-step wall slide | +23.283 / +31.267 s on seeds 1–2 | Both increased completion time. Eight decoding chunks also lost the initial gain on seed 4. | v21 trials |
| Runtime DHCR (1×1 / 2×2 / 4×4 blocks / zero-scan) | Offline 20 seeds: 1×1 late phase cut steps to 33,433, but realistic TFWR scanning/rank-update VM cost 180–926 s (total ≥362 s vs. v18 late phase 250.7 s); zero-scan made 0 repairs (57,878 steps); 4×4 block took 48,959 steps (307 s total) | Runtime cycle scanning and rank updates exceed TFWR VM budget; confirmed VM NO-GO | `.codex/tmp/swarm/lb_dinosaur/exp_{dhcr,dhcr_v2,dhcr_vm,block_dhcr,zero_scan_and_p1}.py` |
| Early 4-way opening (3×3 clean / greedy L-path / on-demand BFS) into staggered grid | Offline 200 seeds: even K=10–25 non-staggered apples caused staggered transition traps (196/200, 181/200); K=100 on-demand BFS burned 41,560 BFS pops (~+205 s VM for −7.7 s moves) | Non-staggered body segments break 1-way staggered safety; runtime 32×32 BFS VM far outweighs movement gains | `.codex/tmp/swarm/lb_dinosaur/exp_{combo_and_4way,zero_vm_opening,bfs_p1}.py` |
| Dynamic variable-depth tooth shortcutting (shrinking cycle < 1,024) | Offline 20 seeds: full comb 227,421 steps (20/20); dual-half comb hit step limit on 8/20 seeds | Leaving unvisited holes behind the tail forces full `~L`-step laps when apples spawn in holes, losing to exact 1,024-cell cycles | `.codex/tmp/swarm/lb_dinosaur/exp_tooth_cut.py` |
| Zero-bridge `16×32×2`, 4-strip Zipper, and late `1+15→7+9` dynamic split | Offline 40 seeds: zero-bridge `x=16` North clashed with staggered South (37/40 merge); 4-strip lost 1,390 steps in apples 500–800; `1+15→7+9` averaged 73,329–73,597 steps (slower than pure `1+15`) | 100% staggered-compatible 2-strip `1+15` Dual-Half Zipper dominates on both 100% safety and total step count | `.codex/tmp/swarm/lb_dinosaur/exp_{v19_design,zipper_v2,zipper_v3}.py` |
| 3-stage inward-dive policy (`pol2` unpack) and `switch=530` | Offline 100 seeds: 3-stage saved only 1.42 s before 0.95 s second-wave spawn (+1,100 AST); C# 4 seeds `switch=530` (`cand_v4`) averaged 478.940 s vs. `switch=510` (`cand_v3` 472.895 s) with more failed moves | Kept 2-stage (80/510 split) for better net C# speed, lower failed-move VM, and cleaner codegen | `.codex/tmp/swarm/lb_dinosaur/{exp_v4_polish,build_cand_v4}.py` |
| Edge-hugging direction table with original single-field bands | Fixed-seed mean 536.368 s | Single-field 31-column bands pay ~67,670 more ticks of movement cost per round than dual-half | [Single-Field Comparison](../../../.codex/tests/dino-w37/a.py) |
| Dual-half with main drone building tables | Fixed-seed mean 526.472 s | Synchronous table build before loop merge costs 0.992 s more than helper prebuild | [Single-Drone Comparison](../../../.codex/tests/dino-w37/b.py) |
| Sparse local cycle rewriting at 350 apples (Wave 13C) | Offline 20 seeds: multi-seam saved 1.898 s movement vs. single-seam but added 41.351 s interpreter cost | Interval splitting/reconnecting and rank lookups outweigh saved movement | [Interval Prototype](../../../.codex/tests/a-dino-r3/segments.template.py) · [350-Apple Receipt](../../../.codex/tests/a-dino-r3/sparse-350-8g24-rejoin-ticks.json) |
| Comb / 2-corridor / 4-corridor / Hilbert fixed cycles with O(1) true-tail rank shortcuts (Wave 15B) | Offline 528 configs, 10,560 trajectories. Fastest full-board config 20/20 averaged 95,737 steps (~10:12.02 at 3t/step interpreter budget) | Pure movement alone took 564.44 s, slower than v16's full-round 552.453 s and missing the 7:30 screening bar | [Screener](../../../.codex/tests/a-dino-r4/screen_cycles.py) · [All Configs](../../../.codex/tests/a-dino-r4/summary.csv) |
| Apple-event A* with virtual-snake replay | Python sandbox 4 samples stalled at 59–66 apples; A* instrumentation alone cost ~102–127 s | Per-tile replay and growth-exit checks still stalled into tail-chasing after the first rejected direct path | `.codex/tests/dinosaur-next/{undirected,astar_kernel}.py`, seeds 1–4, 512-node search cap |
| 16×16 dynamic spanning tree | Python sandbox pairwise edge-swap and spanning-tree-certified direct search both finished 50/50 full board, action cost 766.896 s and 604.371 s | Accepted rewrites preserve the body arc, still forcing detours when the target cannot embed into the cycle; search overhead widens the gap | `.codex/tests/dinosaur-next/{tree_exchange,tree_path}.py`, seeds 1–50 |
| Two-row U-shortcuts | Python sandbox 50/50 full board; apples 500–750 rose from 28,306 to 29,567 steps | Skipped ~153 tile-visits/round on average, but targets spawning in skipped gaps wait for the true tail to free them, negating gains | `.codex/tests/dinosaur-next/gap_u.py`, seeds 1–50, 16-tile gap, cutoff at 850 apples |
| Compact direction table | Passed native syntax; fixed-seed 6-round mean 552.614 s (+2.049 s slower than large table) | Size 121,623 bytes. Relative-coordinate lookup and compressed band decoding increase execution cost; kept as fallback for load verification | `.codex/tests/dinosaur-next/compact_source.py` rebuilt from frozen `candidate_v2_policy.py` |
| Multiple drones wearing Dinosaur Hats / other drones planting crops to constrain apples | Mechanism invalid | Second active hat errors; ordinary crops do not exclude apples, and altering same-height connected regions can remove apples | Mechanism check, no candidate code |
| Two-round 750-apple or near-full-tail restart | Two-round representative 1564.522 s; old 256→769 tail phase 477.347 s | Quadratic yield loss and repeated startup are too costly; main cost occurs mid-game, and a free endgame cannot close the gap | [20261108_rejected_partial_v1.py](history/20261108_rejected_partial_v1.py) |
| Updating target per apple along straight segments | Full 932.927998 s vs. old 775.380425 s | Reduced moves failed to cover ~309.406 s interpreter cost; did not meet original budget | [20261108_rejected_event_segments_v1.py](history/20261108_rejected_event_segments_v1.py) |
| Immediate straight-column exit on apple eat; horizontal entry | Former unsettled at 800 s; latter 43.126 s with only 11552 Bone | No continuous recovery invariant for body/free space; local move legality does not prove full-round completion | [20261109_rejected_adaptive_fill_v1.py](history/20261109_rejected_adaptive_fill_v1.py) |
| Joining fixed row-serpentine cycle | 71.377 s with only 4608 Bone; clean start 66.940 s with only 288 Bone | Cycle entry collides with current snake body; not a valid completion time | [20261110_rejected_row_cycle.py](history/20261110_rejected_row_cycle.py) |
| Dynamic safe Hamiltonian edge-swaps | 121.675 s yielded only 4 apples vs. 52 apples for parent in same window | Maintaining cycle invariants and searching is too expensive; safe does not mean fast | [20261030_rejected_dynamic_cycle.py](history/20261030_rejected_dynamic_cycle.py) |
| Changing only true half-board count | Full 778.249 s vs. old 775.380 s | Observed count already matched true tail length on that seed; extra bookkeeping yielded no routing gain | [20261108_rejected_actual_half_v1.py](history/20261108_rejected_actual_half_v1.py) |
| Delaying recursive apple chase to 3/4 board | seed 1 full 866.18325213 s, 33488928 Bone vs. 684.08607339 s under same conditions | Already at 794.37 s upon reaching switch point; original recursive recovery cost grew, so merely raising the threshold fails | Reproducible from Git `0102d33:scripts/leaderboard/lb_dinosaur.py` by changing `turn_point = A // 2` to `A * 3 // 4` |
| True-tail event table + late-game northward shortcuts | seed 1 reached only 697 segments at 1200.05 s, hat-swap settled 15545888 Bone; rerunning original route to 15 wall-clock s still missed target | Included 1024-step body shaping, true-tail jumps, and 64-tile margin; 1498 shortcuts failed to complete a full cycle, not counted as valid sim | [20261116_rejected_tail_shortcuts.py](history/20261116_rejected_tail_shortcuts.py) |
| Staggered grid v3 (full-row unroll without merging consecutive straight early moves) | seeds 1–12 all full board; v3 mean 661.981 s vs. v4 652.732 s | v4 was faster on 11/12 paired seeds, saving 9.248 s on average (paired SE 3.592 s); v4 was 28.719 s slower on seed 5 | `.codex/tmp/leaderboard-closeout/dinosaur-v{3,4}-seeds*.json` and two seed 1–3 reports |
| Staggered grid chasing to 400 or 680 apples before joining comb cycle | seeds 1–3 all full board at 661.948 s and 725.023 s vs. baseline 645.147 s; wall-clock 13.19, 14.05, 14.47 s | Neither handoff point helped across these 3 rounds; pushing to 680 delays recovery without adding better mid/late routing | Rebuilt from `3f31df0` template changing only `switch_L` |
| Comb-cycle shortcuts across true-tail gaps (any empty comb tooth / next-row target only) | Neither group completed full board on seeds 1–3; wall-clock 18.40 and 24.50 s. Seed 1 diagnostic of unrestricted shortcuts reached 1100 game s, ~170k steps, only 834 segments (18.29 s wall-clock) | Local forward jumps leave holes in the snake's cycle order where later apples can still spawn; even initial runs exceeded full-baseline time—prioritize shortening average distance across many apples over adding shortcuts | `.codex/tmp/dinosaur-shortcuts/{shortcut,near-target}.template.py`, `*-screen.json`, and `shortcut-raw.json` |
| Switching horizontal/vertical traversal on full empty rectangles in the second half | seeds 1–3 all full board: switching enabled 683.748 s, disabled (same code) 685.123 s, official baseline 645.147 s; wall-clock 16.08, 15.68, 14.47 s | Whole-block coverage avoids holes, but per-segment checks of apple and tail positions cost more than the 1.375 s orientation-switch gain | `.codex/tests/dinosaur-shortcuts/build_rectangles.py`, reports `.codex/tmp/dinosaur-shortcuts/rectangle*-screen.json` |

## Historical Official Versions

Ordered by first commit date; archives contain the corresponding source code. Full-run annotations keep their original reporting conventions; early records carrying only a filename timestamp without category are labeled "Version Note" and are not treated as formal local results.

| Date | Result (Live / Sim / Version Note) | Key Changes | Archived Code |
| --- | --- | --- | --- |
| 2026-04-18 | Unrecorded | Imported TFWR_Simulator | [20260418_v01_5bf0cea6.py](history/20260418_v01_5bf0cea6.py) |
| 2026-04-22 | Unrecorded | Initial update of selected leaderboard scripts | [20260422_v02_aa7209f3.py](history/20260422_v02_aa7209f3.py) |
| 2026-04-24 | Unrecorded | Chore: organized leaderboard strategy scripts and iteration rules | [20260424_v03_8deede45.py](history/20260424_v03_8deede45.py) |
| 2026-04-25 | Unrecorded | Imported external dinosaur leaderboard candidate | [20260425_v04_e295d1d9.py](history/20260425_v04_e295d1d9.py) |
| 2026-05-31 | Version Note 15m26.484s | Refactor: consolidated leaderboard script sources of truth | [20260531_v05_15m26.484s_0224fb21.py](history/20260531_v05_15m26.484s_0224fb21.py) |
| 2026-06-09 | Version Note 15m26.484s | Reduced non-target tile measurements in dinosaur | [20260609_v06_15m26.484s_4a0dfea6.py](history/20260609_v06_15m26.484s_4a0dfea6.py) |
| 2026-06-09 | Version Note 15m26.484s | Reduced coordinate readbacks in dinosaur | [20260609_v07_15m26.484s_075dbef9.py](history/20260609_v07_15m26.484s_075dbef9.py) |
| 2026-06-09 | Version Note 15m26.484s | Compressed dinosaur movement hot path | [20260609_v08_15m26.484s_b7c81abc.py](history/20260609_v08_15m26.484s_b7c81abc.py) |
| 2026-07-23 | Version Note 15m26.484s | Dinosaur leaderboard algorithm update | [20260723_v09_15m26.484s_55514a27.py](history/20260723_v09_15m26.484s_55514a27.py) |
| 2026-10-27 | 14:46.835 (official full stats 9 rounds); local seed 1 902.299838 s, short 2-round 872.558 s. | Added dinosaur failure cleanup and completed official run | [20261027_v10_14m46.835s_9be4f1ce.py](history/20261027_v10_14m46.835s_9be4f1ce.py) |
| 2026-10-29 | 13:38.714 (official full 9 rounds, request159); local 3-seed 819.568663 s, short 2-round 811.857 s. | Adopted boundary-hugging detour and late gap-filling strategy | [20261029_v11_13m38.714s_0876dded.py](history/20261029_v11_13m38.714s_0876dded.py) |
| 2026-10-30 | 13:20.066 (2026-10-30, official full 9 rounds, request226); 10-apple chase then west-column shaping handoff. | Short-snake apple chase and west-column shaping completed official run | [20261030_v12_13m20.066s_f66370a4.py](history/20261030_v12_13m20.066s_f66370a4.py) |
| 2026-11-12 | Live full stats not yet obtained; local simulation comparison only. | Integrated recursive dinosaur partitioning and raised bone production rate | [20261112_v13_13bcd149.py](history/20261112_v13_13bcd149.py) |
| 2026-11-12 | Same model fixed seeds 1, 2 finished in 684.086/704.019 s; seed 3 hit API call limit | Recursive rectangle apple chase and second-half fixed cycle | [Old Save Match ead31f5](history/20261112_v14_ead31f5.py) |
| 2026-11-26 | Live 10:57.023 (11 rounds, wall-clock 333.2 s, request 581), Sim 10:37.741 | Staggered-grid apple chase and comb cycle | [v15 Archive](history/20261126_v15_10m37.741s_996beaf.py) |
| 2026-12-02 | Sim 9:12.453 (14 rounds game random) | Offline direction tables and late-stage banded batching | [v16 Archive](history/20261202_v16_9m12.453s_9d7e489.py) |
| 2026-12-05 | Sim 9:10.128 (14 rounds game random) | Loop-merge direction lookup and unrolled band straights | [v17 Archive](history/20261205_v17_9m10.128s_8a34bf5.py) |
| 2026-12-08 | Live 8:44.019 (14 rounds, Steam #10, request 615), Sim 8:37.672 (14 rounds game random) | Edge-hugging chase, dual-half bands, and helper prebuilt tables | [v18 Archive](history/20261208_v18_8m37.672s_e1e4fdd.py) |
| 2026-12-16 | Sim 7:54.767 (20 rounds game random); fixed seeds 1–20 mean 7:56.464 (20/20 wins vs. v18, −49.016 s) | Inward-dive-penalized 2-stage chase, 29-helper parallel unpack, 60-entry merge, and O(1) Dual-Half Zipper triple re-entrant | [Current Implementation](../../scripts/lb_dinosaur.py) |
| 2026-12-23 | Rust mean 437.114 s (17 runs) | Right-packed dual tree and two-step pursuit | [v20](history/20261223_v20_sim_7m17.114s.py) |
| 2026-12-27 | Rust 30 · 435.151 s | Two-step dual tree | [v21](history/20261227_v21_sim_7m15.151s.py) |
| 2026-12-28 | Rust 60 · 424.591 s | Four-step routing and two clocks | [v22](../../scripts/lb_dinosaur.py) |

v17's loop-merge direction table and unrolled straight segments averaged 543.099 s on fixed seeds 1–20 vs. 548.323 s for v16. v17's game-random acceptance completed 14/14 full boards totaling 7,701.793 game seconds, SD 11.671 s, 95% adaptive CI [538.790, 561.467] s, sample range 531.397–569.610 s, reported wall-clock 47.59 s. [Fixed Pairing](../../../.codex/tmp/dino-wave13c/pairs.json) · [Random Receipt](../../../.codex/tmp/dino-wave13c/random-accept.json)

v16's 470-apple large table averaged 550.565 s on fixed seeds 1–6 vs. 657.539 s for v15. Game-random acceptance completed 14/14 full boards totaling 7,734.345 game seconds, SD 12.058 s, 95% adaptive CI [540.739, 564.168] s, reported wall-clock 50.02 s. [v16 Random Receipt](../../../.codex/tmp/dinosaur-next/accept-dinosaur.json)

v15's random acceptance completed 12/12 full boards totaling 7,652.889 game seconds, SD 16.836 s, 95% adaptive CI half-width 17.498 s; receipts at `.codex/tmp/leaderboard-closeout/dinosaur-release-random-{1..4}.json`. Earlier fixed seeds 1 and 2 ran 684.086/704.019 s while seed 3 hit the API call budget; under the same conditions v15 ran 661.370/651.505/622.568 s. Two earlier live full-leaderboard sessions were invalidated because a single round failed to finish.

<details>
<summary>Previous experiments and hypotheses (retired, limited to their original scope)</summary>

Focus on long detours between lengths 470 and 750 while preserving the linked transitions and safe arc.

The leaderboard's native AST cap is 100,000 nodes, counted by traversing `Node.slots` in `Workspace.Load`. Each of the 1,024 strings in the direction table consumes one literal node, and constructing the list costs 1,024 ticks (~0.169 game seconds). Source-length impact on Unity editor loading still requires live verification. [Parser & List Billing](../../../local_simulator/headless/Native/Language.cs) · [Leaderboard Node Limit](../../../local_simulator/headless/Native/Execution.cs)

Continue shortening detours around the snake body before apple 470 and traversals across the mid-game forward empty arc. Prioritize path rewrites that can embed cleanly back into a complete closed loop. Track steps per apple, rewrite overhead, and loop-return cleanup for each candidate. Post-shortcut body ordering depends on the true tail tip, and gaps left inside the active arc remain valid apple spawn candidates.

- A powered full-speed single drone runs at ~0.165 ms per tick (~6075 t/s theoretical ceiling). Break down hot spots using action cost, effective work time, and movement traces. See `ChangeExecutionSpeed` in `Native/Simulation.cs` and `MaxSpeedFactor` in `Native/Farm.cs`.
- `Dinosaur.OnMove` reduces per-move tick cost with every apple eaten, floor-truncated to a minimum of 33t. In the second half of the board, focus on cutting tiles traversed per apple while verifying that modifications can still rejoin a space-filling cycle.
- `DinosaurHat.OnMove` redraws when the preselected `nextPos` collides with the just-vacated old head tile. Fixed-cycle distance per apple should be measured from actual samples; single-step uniform empty-cell sampling cannot substitute for the full lookahead mechanic. Tail enterability flags belong to individual segments, so endgame collision analysis must follow the exact update order.
- Official resource leaderboards drive `randomSnake` with `BufferedCryptoRandom`, sampling candidate empty tiles via `TryChooseTarget`. Fixed seeds are strictly for local pairing; official strategies can only react to the current apple and snake body.

Record mechanisms, budgets, confidence levels, and stopping criteria for new directions per the [shared strategy selection workflow](../../README.md#strategy-selection-and-elimination); write new results back to this page and the research state JSON.

</details>

## Next Optimization Directions

Live validation of v22 is pending. Compare these premises independently for new routes.

Model length, endpoints, reachable space and current fruit. Compare restarts, dynamic reconnection and order-preserving cycles with a policy that cannot see future apples. Include hats, restarts and speed changes. The reward identity proves neither a single run nor a switch at 470.
