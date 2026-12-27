# Per-Leaderboard Research and History

English | [简体中文](README.zh-CN.md)

Open a board from the [blind research dashboard](../research_dashboard.md). The Chinese log for each board governs [admission](README.zh-CN.md#逐层证明与放行). Each `lb_xxx/README.md` mirrors that record and documents the current strategy, eliminated approaches, official version history, and next steps for its leaderboard. Leaderboards integrated with fixed code generation store their master source, generator, and recipe in the same directory; see [Fixed Script Generator](codegen.md) for rebuild instructions.

`lb_xxx/history/` preserves older official versions and noteworthy candidates that cannot be reconstructed from codegen inputs. In the [History Manifest](history_manifest.json), `path` is relative to the repository root, while the other fields record the source, original experiment path, and Git commit. Current executable versions live in the [Leaderboard Scripts Directory](../scripts/README.md).

## Proof and admission

**Bound the best legal score before writing a leaderboard script.** Each route needs its own record. Advance only when the preceding claim is proved, its evidence is reproducible and every dependency remains valid. Missing, disputed or stale evidence blocks all dependent stages. Work on the earliest gap. An earlier release cannot certify a new route.

| Stage | Evidence required | What it permits |
|---|---|---|
| L0.1 Scoring and feasibility | Record the build, board key, initial technology and stock, field, drone cap, terminal and failure rules, and tolerance. Trace `LeaderboardSO` through every credit, debit, callback and settlement. Describe observations, random draws, public calls and edge cases. | Model all legal strategies. |
| L0.2 Global lower bound | Show necessary inequalities, units, rounding, domain, direction of each relaxation and counterexample checks. Supply a derivation or solver inputs and an optimality certificate. | Construct a feasible policy and tighten the interval. |
| L0.3 Attainable target | Compare layouts, assignments, timing and restarts from first principles. Give a decision table or pseudocode using only available observations. Bound output, duration, termination and failures on all branches. Meet the tolerance below. | Compare the current script in L1. |
| L1 Implementation budget | Check baseline hot spots, critical paths by phase and joint counterfactuals on the same build. Account for actions, VM, startup, synchronization, tails and settlement without double counting. Prove the budgets can coexist and record AST size, peak resources, entry points and rejection criteria. | Write the smallest candidate that implements this policy. |
| L2 Prototype | Pass native syntax and 100k AST checks. Use the same backend. Require strict paired improvement and full output on two seeds before stage two, then strict improvement again. Record versions, per-seed deltas, yield, failures, warnings and wall time. | Expand validation only after both passes. |
| L3 Local acceptance | Check the diff, fixed pairs, independent holdout, sample size, wins, mean, 95% interval, default randomness, C# consistency, hot spots, micro audit and code generation. Require zero failures, full yield and compliance with the time budget under the [validation rules](../../docs/script-validation.md). | Archive, integrate and update records. Start L4 only when eligible and authorized. |
| L4 In-game verification | Record the deployed revision, request ID, every round, game and wall times, yield, logs and `full_statistics=true`. Reject failed sessions. Compare the official mean and uncertainty with the target. | Confirm this version only. Trace a mismatch to the earliest broken premise. |

### Bounding the score

1. Fix the objective under the original randomness and stopping rule. With `N` rounds until roughly 7,200 game seconds, let `S` be the session mean and `T* = infπ E[Sπ]` over legal policies. Keep individual rounds, fixed samples and session scores separate. Justify any replacement of the expected session mean by the mean of one round, or bound the stopping bias. Include failure semantics and hidden information. A per-session guarantee needs a separate proof.
2. Before comparing strategies, record the absolute tolerance `ε` in game seconds, its rationale and rounding. An exact solution uses zero. Justify precision from the scoring rule or user requirement. For arbitrary precision show finite termination for every ε>0, for example by halving the error cap each round. Never fit tolerance to an existing result. Screening thresholds and confidence levels serve other purposes.
3. Raise `L` using required net production, resource supply, precedence, coverage, machine capacity, information and termination. Map every legal trajectory to each relaxation. Take the maximum of independent necessary bounds. Sum only provably serial costs. A family bound becomes useful globally only with an exhaustive cover and the minimum across all families. One feasible relaxed solution cannot certify a lower bound.
4. Lower `U` with a specific policy that is feasible on every relevant branch. Bound observations, VM, scheduling, coordination, restarts and the remaining tail of unbounded retries. Respect the information available to each drone. Timing samples, an oracle and discounted action costs cannot certify `U`.
5. Round bounds outward, including discretization, truncation and stopping error. Require `L ≤ T* ≤ E[Sπ] ≤ U`. Target **at most U seconds**. Report `Δ=U−L` and `Δ/L` when `L>0`. Advance only if `Δ≤ε`. For example, if `L=99.94`, `U=100.02` and `ε=0.10`, the target is 100.02 seconds and the gap is at most 0.08 seconds. Mark missing quantities unproved.
6. While the gap remains large, record `(L,U,Δ)`, the largest relaxation error and the next claim. Restore omitted constraints or improve the feasible policy. Keep the strongest valid bounds for the same objective. Arbitrary precision requires a vanishing error bound and a stopping rule. Invalidate conflicting proofs if `L>U` or a legal trajectory beats a pathwise bound. One fast sample cannot refute an expectation bound.

### Evidence and handoff

Keep the board, build, route, score, bounds, gap, tolerance, current stage and permitted action at the top. At every stage record dependencies, claim, source locations, derivation or receipts, counterexamples, scope, verdict, reviewer and date. Preserve inputs, decisive numbers and a way to reproduce them even if scratch files disappear. Reopen the earliest affected premise after a change and revoke dependent approvals while preserving history.

At L3, match the implementation to the proved decision table. Verify cost bounds, resources, termination and output on every branch. Use observations to seek counterexamples. A fast sample or a low mean cannot establish compliance. If the current version meets the proof, review its existing evidence without manufacturing a code change.

Every handoff names the record, proof revision, next permitted action, target and stop condition. Budget errors return to L1, infeasible policies to L0.3 and missed legal routes to L0.1 or L0.2. A failed candidate rejects that implementation alone. `near_family_limit` requires a family proof and opens exploration elsewhere. `paused_no_lead` records a lack of leads. Global proximity needs a certified gap and matching acceptance evidence. Dashboard labels and `locked_paradigm` never grant approval.

### Progress checks

Use ordered rows L0.1 through L4 in the first table. Mark passed stages `Proved` and link evidence in each row. Mark the first gap `Open` and all later rows `Blocked`. Chinese equivalents are `已证`, `待证` and `阻断`. On approval of L0.1, record the justified tolerance in that row, e.g. `ε=0.10` in game seconds, and retain the original record. When L0.3 passes, include game seconds in that row, for example `U=100.02 ε=0.10`. Use certified L for the same build. Update the summary and next action. Before handoff run `python game_mcp/tools/build_research_dashboard.py --build --verify-internal`. It checks sequence, bilingual status, evidence link markers and interval arithmetic. Reviewers check the evidence, proof coverage and implementation.
