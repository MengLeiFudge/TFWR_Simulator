# Interpreter Cost Notes & Tick-Saving Idioms

English | [简体中文](interpreter_cost_notes.zh-CN.md)

Use this reference to pick equivalent, cheaper idioms for TFWR's custom Python interpreter. Ensure action order, yield, and state correctness first, then budget initialization, loop body, and recovery costs. **`0t` applies strictly to the named operation, never to an entire algorithm.**

## Source Verification

Costs below are verified directly against decompiled `Core.dll` (`Language.cs`: `UnaryExprNode`, `CallNode`, `BinaryExprNode`, `ImportNode`, `StringConstructor`, `AssignmentNode`, `ListNode`, `PassNode`, `ContinueNode`, `FunctionNode`) and `Utils.dll` (`PyString.Size/Contains`, `CodeUtilities.ToNiceString`), cross-checked across 139 identical live-vs-local checkpoints (up to `1,008t`) and 32 regression outputs. See [Local Validation](../local_simulator/headless/validation.md).

## Verified Operation Costs

| Operation | Verified Rule | Usage & Boundary |
| --- | --- | --- |
| Variable read, assign, unpack | `0t` (tuple); **`1t` (list unpack)** | `AssignmentNode.Assign` bills `1t` extra to unpack `PyList`, `0t` for existing `PyTuple`; tuple literal `1t`, list literal `max(1, len(list))`t. Store read-only tables as tuples. |
| `if a and b` / `if a or b` vs. nested `if` | Short-circuits, yet operator itself bills `1t` | In hot loops, nested `if a: if b:` costs `1t` when `a` is false vs. `2t` for `if a and b:`, saving `1t` per short-circuit. |
| `pass` vs. `continue` / `_ = None` / `return` | `pass` `1t`; `continue`, `_ = None`, single/empty `return` **`0t`** | Wait loops using `while not can_harvest(): continue` poll at `1t` granularity vs. `2t` with `pass`. Multi-value `return a, b` bills `1t` to construct the tuple. |
| `for _ in range(n - 1):` vs. `range(n, 1, -1)` | Saves `1t` subtraction | When the loop index is unused, 3-arg `range(n, 1, -1)` avoids computing `n - 1`. |
| Default argument evaluation | **Evaluated on every omitted call** | `FunctionNode.Execute` evaluates defaults per call when omitted; `cx=get_pos_x()` saves branches, but never place expensive work or container construction in defaults. |
| In-function `global f; def f():` hot-swap | Preserves **`0t`** static dispatch (`1t` on redef) | Top-level `def` sets `isStatic=true`; `def` inside `if`/`for`/`while` is `isStatic=false` (`+1t`/call). Redefining a global via a helper eliminates `if first:` checks, or sets `def f(): return` as a true `0t` no-op. |
| Try-and-check return (`while not plant(Rice): dig()`) | Failed `plant()` `1t` + `not` `0t` | Replaces `while get_ground_type() != Clay: dig(); plant(Rice)`, saving `k + 2` ticks per tile. Harmless warnings (`warning_cant_plant_on_ground`) do not add time or fail runs. Same for `move(d)` / `push(d)` vs. `can_move` / `can_push`. |
| Unary `not`, unary `+/-` | `0t` | Operand cost still applies; prefer `if not count:` (`1t`) over `if count == 0:` (`2t`) on numeric counters. |
| Function definition (`def`) | `1t` per execution | Generating many static functions still pays linear startup cost. |
| Module-level giant table construction | Serial startup cost on main drone | A `32 × 95` top-level table took `1.18s`; splitting into per-drone row-builder functions let drones build in parallel in ~`0.03s`. |
| Direct static custom call | `0t` dispatch | Body, argument, and default evaluation billed separately. |
| Action-to-time conversion | `move` `200t`, `swap` `200t` on success (`1t` on fail); `1t` ~`0.00016s` at full powered speed | `Core.decompiled.cs:15629–15634` bills successful `swap` at `actionOps` (`200t`); tuple membership check ~`4–5t`. |
| Immediate call on factory return `factory()()` | Preserves `0t` static dispatch | Only when invoked directly; assigning the returned closure to a variable drops `isStatic` (`1t`). |
| Custom function alias / reassignment / conditional `def` | `1t` dispatch | Even `f = f` drops `isStatic`. |
| Bound built-in (`North.move`) | No extra custom dispatch fee | API cost unchanged (e.g. successful `move` stays `200t`). |
| Static module attribute `hi.r` vs. alias `hi_alias.r` | `0t` vs. `1t` | Top-level `import hi` stays static; variable aliases bill `1t` per attribute access. |
| `from helper import *` | **`+1t` on every built-in call in scope** | Wildcard import pulls module-scope built-ins and downgrades existing static built-in names to dynamic. Use `import helper` or `from helper import f`. |
| `get_tick_count()`, `get_time()`, `quick_print()` | `0t` static / `1t` dynamic | `print()` costs ~`1` game-second; argument expressions billed normally. |
| `str(value)` | `1t` | No uniform "per 8 chars" rule across string ops. |
| Enum/constant dict or set key | Size `1` | `Items.Weird_Substance` etc. always count as size `1`. |
| String dict or set key | `max(1, L // 8)` | `L` = UTF-16 code units (`len 1–15` = `1t`, `16–23` = `2t`). Pre-converted short string `"(12,31)"` (len 7 -> `1t`) beats 2-tuple lookup (`2t`) when reused. |
| `part in text` | `len(text)` | Always bills full length of `text`, even on immediate match. |
| `left + right` / index / slice | `max(1, len(res))` / `1t` / `max(1, len(res))` | Measured in UTF-16 code units. |

## Built-In Binding & Zero-Cost Toggle

`value.function` binds `value` as the first argument via lexical lookup without extra custom dispatch cost:

```python
north = North.move
north()                 # Moves North (200t)
north = get_tick_count
north()                 # Dynamic call to free built-in still bills 1t (CallNode); use static `def f(): return` for true 0t disable
```

## Fixed-Capacity Scalar Slots

Replace hot list indexing/popping with fixed global scalar variables (note: TFWR allows only one variable per `global` statement):

```python
q0 = 3
q1 = 2
q2 = 1

def pop_oldest():
    global q0
    global q1
    global q2
    result = q2
    q2 = q1
    q1 = q0
    q0 = None
    return result
```

## Templates & Deterministic Codegen

Keep generated scripts strictly under the native `100,000` AST node limit.

| Artifact | Location | Maintenance |
| --- | --- | --- |
| Readable template | `leaderboard/research/lb_xxx/lb_xxx.py` | Edit strategy & comments here |
| Formal generator | `leaderboard/research/` | Host-side Python generator (never deployed to Save0) |
| Active recipe | `leaderboard/research/lb_xxx/*.codegen.json` | Records selected params, command & SHA256 fingerprint |
| Active executable | `leaderboard/scripts/lb_xxx.py` | Rebuilt strictly via `generate.py`, never hand-edited |
| Scratch variants | `.codex/<topic>/` | Never committed to active script directory |
| Retired archive | `leaderboard/research/<lb_xxx>/history/` | Tracked in `history_manifest.json` |

## Compliance

Use intended game mechanics only—never exploit the 200-tick settlement window to double-collect the same maze chest or rely on cross-drone module cache glitches.
