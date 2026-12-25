#!/usr/bin/env python3
"""Comprehensive static tick-waste & native-pitfall auditor for TFWR scripts.

Scans Python ASTs against verified native Core.dll / Language.cs tick costs and
live-game constraints documented in `docs/tfwr-techniques.zh-CN.md` and
`leaderboard/interpreter_cost_notes.zh-CN.md`.

Usage:
    python local_simulator/headless/micro_audit.py leaderboard/scripts/lb_ores.py
    python local_simulator/headless/micro_audit.py --all
    python local_simulator/headless/micro_audit.py --all --severity medium
    python local_simulator/headless/micro_audit.py --all --rule tuple_key_subscript_in_loop
    python local_simulator/headless/micro_audit.py --all --strict --json .codex/tmp/audit.json
"""

from __future__ import annotations

import argparse
import ast
import json
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPTS_DIR = REPO_ROOT / "leaderboard" / "scripts"

FREE_BUILTINS = {"get_tick_count", "get_time", "quick_print"}
HOT_MATH_BUILTINS = {"abs", "min", "max"}


@dataclass
class Finding:
    file: str
    line: int
    rule: str
    severity: str  # "high" | "medium" | "info"
    est_ticks: str
    message: str


def _is_call_name(node: ast.AST, names: set[str]) -> str | None:
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
        if node.func.id in names:
            return node.func.id
    return None


def _is_int_const(node: ast.AST, expected: int) -> bool:
    return isinstance(node, ast.Constant) and type(node.value) is int and node.value == expected


def _is_static_const_elem(el: ast.AST) -> bool:
    if isinstance(el, (ast.Constant, ast.Name, ast.Attribute)):
        return True
    if isinstance(el, ast.UnaryOp) and isinstance(el.op, (ast.USub, ast.UAdd)) and isinstance(el.operand, ast.Constant):
        return True
    if isinstance(el, (ast.Tuple, ast.List)):
        return all(_is_static_const_elem(x) for x in el.elts)
    return False


def _count_literal_elements(node: ast.AST) -> int:
    if isinstance(node, (ast.List, ast.Tuple, ast.Set)):
        return sum(_count_literal_elements(e) for e in node.elts) if node.elts else 1
    if isinstance(node, ast.Dict):
        total = 0
        for k, v in zip(node.keys, node.values):
            total += (_count_literal_elements(k) if k is not None else 1) + _count_literal_elements(v)
        return max(1, total)
    return 1


def _collect_static_imports(tree: ast.Module) -> set[str]:
    names: set[str] = set()
    for stmt in tree.body:
        if isinstance(stmt, ast.Import):
            for alias in stmt.names:
                names.add(alias.asname or alias.name.split(".")[0])
    return names


def _collect_func_defs(tree: ast.Module) -> set[str]:
    names: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            names.add(node.name)
    return names


class MicroAuditor(ast.NodeVisitor):
    def __init__(
        self,
        rel_path: str,
        static_modules: set[str],
        func_names: set[str],
        *,
        include_clock_pad: bool = False,
        include_dispatch_aliases: bool = False,
    ) -> None:
        self.rel_path = rel_path
        self.static_modules = static_modules
        self.func_names = func_names
        self.include_clock_pad = include_clock_pad
        self.include_dispatch_aliases = include_dispatch_aliases
        self.loop_depth = 0
        self.branch_depth = 0
        self.func_depth = 0
        self.findings: list[Finding] = []
        self._clock_pad_lines: set[int] = set()
        self._reported_pass_lines: set[int] = set()

    def _add(self, node: ast.AST, rule: str, severity: str, est_ticks: str, message: str) -> None:
        self.findings.append(
            Finding(
                file=self.rel_path,
                line=getattr(node, "lineno", 0),
                rule=rule,
                severity=severity,
                est_ticks=est_ticks,
                message=message,
            )
        )

    # ── Native syntax & hard runtime pitfalls ──────────────────────────────

    def visit_Global(self, node: ast.Global) -> None:
        if len(node.names) > 1:
            self._add(
                node,
                "multi_global_stmt",
                "high",
                "syntax_err",
                f"原版语法不支持单行多变量 global（{', '.join(node.names)}），必须逐行声明",
            )
        self.generic_visit(node)

    def visit_IfExp(self, node: ast.IfExp) -> None:
        self._add(node, "unsupported_syntax_op", "high", "syntax_err", "原版不支持三元表达式 a if cond else b")
        self.generic_visit(node)

    def visit_Lambda(self, node: ast.Lambda) -> None:
        self._add(node, "unsupported_syntax_op", "high", "syntax_err", "原版不支持 lambda 表达式")
        self.generic_visit(node)

    def visit_ListComp(self, node: ast.ListComp) -> None:
        self._add(node, "unsupported_syntax_op", "high", "syntax_err", "原版不支持列表推导式")
        self.generic_visit(node)

    def visit_DictComp(self, node: ast.DictComp) -> None:
        self._add(node, "unsupported_syntax_op", "high", "syntax_err", "原版不支持字典推导式")
        self.generic_visit(node)

    def visit_SetComp(self, node: ast.SetComp) -> None:
        self._add(node, "unsupported_syntax_op", "high", "syntax_err", "原版不支持集合推导式")
        self.generic_visit(node)

    def visit_GeneratorExp(self, node: ast.GeneratorExp) -> None:
        self._add(node, "unsupported_syntax_op", "high", "syntax_err", "原版不支持生成器表达式")
        self.generic_visit(node)

    def visit_BinOp(self, node: ast.BinOp) -> None:
        if isinstance(node.op, (ast.LShift, ast.RShift)):
            self._add(node, "unsupported_syntax_op", "high", "syntax_err", "原版不支持位移算子 << / >>")
        elif self.loop_depth > 0 and isinstance(node.op, ast.Mod):
            self._add(
                node,
                "mod_in_hot_loop",
                "info",
                "-1t/iter",
                "热循环内取模 % 可评估改为余段+整圈遍历或条件回绕（若高频执行）",
            )
        self.generic_visit(node)

    def visit_ImportFrom(self, node: ast.ImportFrom) -> None:
        if node.module != "__builtins__" and any(a.name == "*" for a in node.names):
            self._add(
                node,
                "wildcard_import",
                "high",
                "+1t/builtin_call",
                f"from {node.module} import * 降级本作用域所有内置名为动态调用（+1t/次），改为 import 或显式导入",
            )
        self.generic_visit(node)

    def _check_func_truthy(self, test: ast.AST) -> None:
        target: ast.AST = test
        if isinstance(target, ast.UnaryOp) and isinstance(target.op, ast.Not):
            target = target.operand
        if isinstance(target, ast.Name) and target.id in self.func_names:
            self._add(
                test,
                "func_truthy_or_compare",
                "high",
                "runtime_err",
                f"真机禁止对函数对象 {target.id} 做真值判断（if fn / if not fn 会抛运行期错），须改用整数哨兵",
            )

    # ── Statement-sequence patterns ────────────────────────────────────────

    def _scan_stmt_sequence(self, stmts: list[ast.stmt]) -> None:
        # Identify runs of >=3 consecutive pass statements (intentional 1t clock padding)
        run_start = 0
        while run_start < len(stmts):
            if isinstance(stmts[run_start], ast.Pass):
                run_end = run_start
                while run_end < len(stmts) and isinstance(stmts[run_end], ast.Pass):
                    run_end += 1
                if run_end - run_start >= 3:
                    for k in range(run_start, run_end):
                        self._clock_pad_lines.add(stmts[k].lineno)
                run_start = run_end
            else:
                run_start += 1

        for i, stmt in enumerate(stmts):
            # while get_ground_type() != ...: dig()
            if isinstance(stmt, ast.While):
                test = stmt.test
                if isinstance(test, ast.Compare) and len(test.ops) == 1 and isinstance(test.ops[0], ast.NotEq):
                    if _is_call_name(test.left, {"get_ground_type"}) or _is_call_name(
                        test.comparators[0], {"get_ground_type"}
                    ):
                        if (
                            len(stmt.body) == 1
                            and isinstance(stmt.body[0], ast.Expr)
                            and _is_call_name(stmt.body[0].value, {"dig"})
                        ):
                            has_next_plant = (
                                i + 1 < len(stmts)
                                and isinstance(stmts[i + 1], ast.Expr)
                                and _is_call_name(stmts[i + 1].value, {"plant"})
                            )
                            self._add(
                                stmt,
                                "ground_check_before_plant" if has_next_plant else "ground_check_dig_loop",
                                "high" if has_next_plant else "medium",
                                "-(k+2)t/tile",
                                "while get_ground_type() != ...: dig() 若后续紧接 plant(...) 且失败原因唯一，可合并为 while not plant(...): dig()（省 k+2 ticks/格）",
                            )
            # while ...: pass
            if isinstance(stmt, ast.While):
                if len(stmt.body) == 1 and isinstance(stmt.body[0], ast.Pass):
                    uses_zero_tick_cond = any(
                        isinstance(sub, ast.Call)
                        and isinstance(sub.func, ast.Name)
                        and sub.func.id in {"get_time", "get_tick_count"}
                        for sub in ast.walk(stmt.test)
                    )
                    self._reported_pass_lines.add(stmt.body[0].lineno)
                    self._add(
                        stmt.body[0],
                        "pass_in_loop",
                        "medium" if uses_zero_tick_cond else "high",
                        "-1t/iter",
                        "while 空循环内 pass 收费 1t/轮，改用 0t 的 continue 或 _ = None（注：纯 get_time() 条件依赖比较算子 1t 推进时间，勿造 0t 死循环）",
                    )
            if isinstance(stmt, ast.For):
                if len(stmt.body) == 1 and isinstance(stmt.body[0], ast.Pass):
                    self._reported_pass_lines.add(stmt.body[0].lineno)
                    self._add(
                        stmt.body[0],
                        "pass_in_loop",
                        "medium",
                        "-1t/iter",
                        "for 空循环内 pass 收费 1t/轮；若非有意凑时钟延迟，可改用 continue（0t）或删除",
                    )
            # if can_move(d): move(d) / can_push / can_harvest
            if isinstance(stmt, ast.If) and not stmt.orelse and len(stmt.body) == 1:
                body_stmt = stmt.body[0]
                if isinstance(body_stmt, ast.Expr):
                    test_call = _is_call_name(stmt.test, {"can_move", "can_harvest", "can_push"})
                    body_call = _is_call_name(body_stmt.value, {"move", "harvest", "push"})
                    if test_call == "can_move" and body_call == "move":
                        self._add(
                            stmt,
                            "redundant_can_move",
                            "high",
                            "-1~2t/call",
                            "if can_move(d): move(d) 可直接用 move(d)（失败仅 1t，省掉 can_move 1t + if 1t）",
                        )
                    elif test_call == "can_push" and body_call == "push":
                        self._add(
                            stmt,
                            "redundant_can_push",
                            "high",
                            "-1~2t/call",
                            "if can_push(d): push(d) 可直接用 push(d)（失败仅 1t，省掉 can_push 1t + if 1t）",
                        )
                    elif test_call == "can_harvest" and body_call == "harvest":
                        self._add(
                            stmt,
                            "check_can_harvest_before_harvest",
                            "info",
                            "-1~2t/call",
                            "if can_harvest(): harvest()：若未熟时允许空挥（失败 1t 且无副作用），可直接 harvest() 省 1~2t",
                        )

    def visit_Module(self, node: ast.Module) -> None:
        self._scan_stmt_sequence(node.body)
        self.generic_visit(node)

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        if self.branch_depth > 0:
            self._add(
                node,
                "def_in_branch",
                "medium",
                "+1t/call",
                f"if/for/while 块内定义 def {node.name} 会失去静态标记（后续调用 +1t）；需动态切换且保 0t 分派时，改由外层辅助函数内 global {node.name}; def {node.name}",
            )
        prev_branch = self.branch_depth
        self.branch_depth = 0
        self.func_depth += 1
        self._scan_stmt_sequence(node.body)
        self.generic_visit(node)
        self.func_depth -= 1
        self.branch_depth = prev_branch

    def visit_While(self, node: ast.While) -> None:
        self._check_func_truthy(node.test)
        self._scan_stmt_sequence(node.body)
        if node.orelse:
            self._scan_stmt_sequence(node.orelse)
        self.loop_depth += 1
        self.branch_depth += 1
        self.generic_visit(node)
        self.branch_depth -= 1
        self.loop_depth -= 1

    def visit_For(self, node: ast.For) -> None:
        if (
            isinstance(node.target, ast.Name)
            and node.target.id == "_"
            and _is_call_name(node.iter, {"range"})
            and isinstance(node.iter, ast.Call)
            and len(node.iter.args) == 1
            and isinstance(node.iter.args[0], ast.BinOp)
            and isinstance(node.iter.args[0].op, ast.Sub)
            and _is_int_const(node.iter.args[0].right, 1)
        ):
            self._add(
                node.iter,
                "range_minus_one",
                "info",
                "-1t/loop",
                "for _ in range(n - 1): 不需索引值，改用 range(n, 1, -1) 可省 1t 减法",
            )
        self._scan_stmt_sequence(node.body)
        if node.orelse:
            self._scan_stmt_sequence(node.orelse)
        self.loop_depth += 1
        self.branch_depth += 1
        self.generic_visit(node)
        self.branch_depth -= 1
        self.loop_depth -= 1

    def visit_If(self, node: ast.If) -> None:
        self._check_func_truthy(node.test)
        if self.loop_depth > 0 and isinstance(node.test, ast.BoolOp):
            op_name = "and" if isinstance(node.test.op, ast.And) else "or"
            self._add(
                node.test,
                "bool_op_in_hot_if",
                "info",
                "-1t/short_circuit",
                f"热循环内 if 使用 {op_name} 在短路时仍收 1t；改为嵌套 if / if-elif 可在短路分支每次净省 1t",
            )
        self._scan_stmt_sequence(node.body)
        if node.orelse:
            self._scan_stmt_sequence(node.orelse)
        self.branch_depth += 1
        self.generic_visit(node)
        self.branch_depth -= 1

    def visit_Call(self, node: ast.Call) -> None:
        if isinstance(node.func, ast.Name):
            fname = node.func.id
            if fname == "print":
                self._add(
                    node,
                    "slow_print_call",
                    "high",
                    "~6075t/call",
                    "print() 固定耗时 ~1 游戏秒（~6075t）；榜单脚本禁止残留，调试请用 0t 的 quick_print()",
                )
            elif self.loop_depth > 0 and fname in HOT_MATH_BUILTINS:
                self._add(
                    node,
                    "hot_math_builtin_in_loop",
                    "info",
                    "-1t/iter",
                    f"热循环内调用 {fname}()（仅当符号/大小已静态确定可完全省略时再删；切勿改写成 if 分支，原版内建 {fname}() 比 if 更快）",
                )
        elif isinstance(node.func, ast.Attribute) and node.func.attr == "bit_length":
            self._add(node, "unsupported_syntax_op", "high", "syntax_err", "原版不支持 int.bit_length()")
        self.generic_visit(node)

    def visit_Compare(self, node: ast.Compare) -> None:
        if len(node.ops) == 1:
            op = node.ops[0]
            left = node.left
            rhs = node.comparators[0]

            # Function equality comparison runtime error
            if isinstance(op, (ast.Eq, ast.NotEq)):
                for side in (left, rhs):
                    if isinstance(side, ast.Name) and side.id in self.func_names:
                        self._add(
                            node,
                            "func_truthy_or_compare",
                            "high",
                            "runtime_err",
                            f"真机禁止对函数对象 {side.id} 做 == / != 比较，须改用整数哨兵",
                        )
                        break

            if self.loop_depth > 0:
                # len(x) == 0 / != 0 / > 0 / >= 1
                is_len_left = _is_call_name(left, {"len"}) is not None
                is_len_right = _is_call_name(rhs, {"len"}) is not None
                if (
                    (is_len_left and isinstance(op, (ast.Eq, ast.NotEq, ast.Gt)) and _is_int_const(rhs, 0))
                    or (is_len_left and isinstance(op, ast.GtE) and _is_int_const(rhs, 1))
                    or (is_len_right and isinstance(op, (ast.Eq, ast.NotEq, ast.Lt)) and _is_int_const(left, 0))
                    or (is_len_right and isinstance(op, ast.LtE) and _is_int_const(left, 1))
                ):
                    self._add(
                        node,
                        "len_compare_zero",
                        "medium",
                        "-2t/iter",
                        "热循环内 len(x) == 0 / > 0 收 2t（len 1t + 比较 1t），直接写 if not x / if x 仅 0t 额外费",
                    )
                elif isinstance(op, (ast.Eq, ast.NotEq)) and (_is_int_const(left, 0) or _is_int_const(rhs, 0)):
                    self._add(
                        node,
                        "compare_zero_in_loop",
                        "medium",
                        "-1t/iter",
                        "热循环内 == 0 / != 0 比 not x / if x 多收 1t（数值语境确认非 None 后可改 not x / x）",
                    )
                elif isinstance(op, (ast.In, ast.NotIn)):
                    if isinstance(rhs, (ast.List, ast.Tuple)) and len(rhs.elts) >= 3:
                        self._add(
                            node,
                            "linear_in_list_in_loop",
                            "medium",
                            f"-{len(rhs.elts) - 1}t/iter",
                            f"热循环内 `in` 长度为 {len(rhs.elts)} 的列表/元组按全长线性收费，改用预建 set 常量（1t）或展开比较",
                        )
                    elif isinstance(rhs, ast.Constant) and isinstance(rhs.value, str) and len(rhs.value) >= 8:
                        self._add(
                            node,
                            "linear_in_str_in_loop",
                            "medium",
                            f"~{len(rhs.value)}t/iter",
                            f"热循环内字符串成员检查按 len(text)={len(rhs.value)} 全长收费，改用 set 或索引查表",
                        )
        self.generic_visit(node)

    def visit_Subscript(self, node: ast.Subscript) -> None:
        if self.loop_depth > 0:
            sl = node.slice
            if isinstance(sl, ast.Tuple) and len(sl.elts) >= 2:
                self._add(
                    node,
                    "tuple_key_subscript_in_loop",
                    "medium",
                    "-2t/lookup",
                    f"热循环内使用 {len(sl.elts)} 元组键查表（建元组 1t + 元组键 {len(sl.elts)}t），改整数编码键（如 x*W+y）可压到 1t",
                )
            elif _is_call_name(sl, {"str"}) is not None:
                self._add(
                    node,
                    "str_key_subscript_in_loop",
                    "medium",
                    "-1t/lookup",
                    "热循环内现转 str(...) 查表（str 1t + 查找 1t），应预先转换复用或改整数键",
                )
        self.generic_visit(node)

    def visit_Return(self, node: ast.Return) -> None:
        if self.func_depth > 0 and isinstance(node.value, ast.Tuple) and len(node.value.elts) >= 2:
            self._add(
                node,
                "multi_return_tuple",
                "info",
                "+1t/return",
                "多值 return a, b 每次隐式新建元组收 1t（高频热路径可评估单值返回或标量槽）",
            )
        self.generic_visit(node)

    def visit_Pass(self, node: ast.Pass) -> None:
        if self.loop_depth > 0 and node.lineno not in self._reported_pass_lines:
            if node.lineno in self._clock_pad_lines:
                if self.include_clock_pad:
                    self._add(
                        node,
                        "clock_pad_pass",
                        "info",
                        "1t/pad",
                        "连续 pass 时钟填充块（如非精确时钟对齐，可清理）",
                    )
            else:
                self._add(
                    node,
                    "pass_in_loop",
                    "info",
                    "-1t/hit",
                    "循环内出现 pass（1t/次）；若非刻意凑延迟，可用 continue 或 _ = None（0t）替代",
                )

    def visit_Assign(self, node: ast.Assign) -> None:
        # Check target re-binding of a static custom function (e.g. f = f)
        for tgt in node.targets:
            if isinstance(tgt, ast.Name) and tgt.id in self.func_names:
                self._add(
                    node,
                    "func_self_rebind",
                    "medium",
                    "+1t/call",
                    f"对自定义函数名 {tgt.id} 重新赋值会丢失静态 0t 标记（后续每次调用 +1t）；须用 global {tgt.id}; def {tgt.id} 热切换",
                )
                break

        # Aliasing static imported module (e.g. m = helper)
        if isinstance(node.value, ast.Name) and node.value.id in self.static_modules:
            self._add(
                node,
                "static_module_alias",
                "medium",
                "+1t/attr",
                f"静态模块 {node.value.id} 赋给别名变量会失去静态模块 0t 访问",
            )
        # Aliasing 0t free built-ins
        elif isinstance(node.value, ast.Name) and node.value.id in FREE_BUILTINS:
            self._add(
                node,
                "free_builtin_alias",
                "medium",
                "+1t/call",
                f"0t 内置函数 {node.value.id} 赋给普通变量后失静态标记，经变量调用实收 1t；真 0t 空操作请用静态空函数 def f(): return",
            )
        # Aliasing custom function
        elif isinstance(node.value, ast.Name) and node.value.id in self.func_names:
            is_table_slot = all(isinstance(t, ast.Subscript) for t in node.targets)
            if self.include_dispatch_aliases or not is_table_slot:
                self._add(
                    node,
                    "user_func_alias",
                    "info",
                    "+1t/call",
                    f"自定义函数 {node.value.id} 赋给变量会失去静态 0t 分派（每次调用 +1t）",
                )

        # Top-level large nested table / dict (Host serial startup penalty)
        if self.func_depth == 0 and isinstance(node.value, (ast.List, ast.Dict)):
            total_elems = _count_literal_elements(node.value)
            if total_elems >= 64:
                self._add(
                    node.value,
                    "top_level_large_table",
                    "medium",
                    f"~{total_elems}t_host_init",
                    f"模块顶层大表/字典（约 {total_elems} 项）由主机串行建表；多机榜建议改元组、按机行函数或子机并行建表",
                )

        # Static constant list literal >= 8 elements (prefer tuple: 1t build, 0t unpack)
        if isinstance(node.value, ast.List) and len(node.value.elts) >= 8:
            if all(_is_static_const_elem(el) for el in node.value.elts):
                n_elts = len(node.value.elts)
                self._add(
                    node.value,
                    "const_list_literal",
                    "info",
                    f"-{n_elts - 1}t/init",
                    f"长度为 {n_elts} 的静态列表建表收 {n_elts}t 且解包收 1t；若只读不修改，改用元组仅收 1t 且解包 0t",
                )

        self.generic_visit(node)


def audit_file(
    path: Path,
    *,
    include_clock_pad: bool = False,
    include_dispatch_aliases: bool = False,
) -> list[Finding]:
    src = path.read_text(encoding="utf-8-sig")
    tree = ast.parse(src, filename=str(path))
    try:
        rel = str(path.resolve().relative_to(REPO_ROOT)).replace("\\", "/")
    except ValueError:
        rel = str(path)
    auditor = MicroAuditor(
        rel,
        _collect_static_imports(tree),
        _collect_func_defs(tree),
        include_clock_pad=include_clock_pad,
        include_dispatch_aliases=include_dispatch_aliases,
    )
    auditor.visit(tree)
    return auditor.findings


def _iter_targets(args: argparse.Namespace) -> Iterable[Path]:
    if args.all:
        for p in sorted(SCRIPTS_DIR.glob("lb_*.py")):
            if p.name == "lb_start.py":
                continue
            yield p
    for item in args.files:
        yield Path(item)


def main() -> int:
    parser = argparse.ArgumentParser(description="TFWR 综合静态省 Tick 与原版硬坑扫描器（AST Micro-Audit）")
    parser.add_argument("files", nargs="*", help="待检查的脚本路径")
    parser.add_argument("--all", action="store_true", help="扫描全部 leaderboard/scripts/lb_*.py")
    parser.add_argument("--severity", choices=["all", "medium", "high"], default="all", help="最低严重度过滤")
    parser.add_argument("--rule", action="append", default=[], help="仅保留指定规则名（可重复）")
    parser.add_argument("--include-clock-pad", action="store_true", help="同时列出连续 >=3 行 pass 的时钟填充块")
    parser.add_argument("--include-dispatch-aliases", action="store_true", help="同时列出给分派表下标赋自定义函数的条目")
    parser.add_argument("--strict", action="store_true", help="发现任意 HIGH 问题时返回退出码 1")
    parser.add_argument("--json", dest="json_out", help="输出 JSON 报告路径")
    args = parser.parse_args()

    targets = list(_iter_targets(args))
    if not targets:
        parser.error("请提供至少一个脚本路径，或使用 --all")

    rank = {"high": 3, "medium": 2, "info": 1}
    min_rank = 1 if args.severity == "all" else rank[args.severity]
    rule_filter = set(args.rule)

    all_findings: list[Finding] = []
    per_file_summary: list[dict] = []

    for path in targets:
        findings = [
            f
            for f in audit_file(
                path,
                include_clock_pad=args.include_clock_pad,
                include_dispatch_aliases=args.include_dispatch_aliases,
            )
            if rank[f.severity] >= min_rank and (not rule_filter or f.rule in rule_filter)
        ]
        all_findings.extend(findings)
        counts = Counter(f.rule for f in findings)
        per_file_summary.append(
            {
                "file": str(path),
                "total": len(findings),
                "high": sum(1 for f in findings if f.severity == "high"),
                "medium": sum(1 for f in findings if f.severity == "medium"),
                "info": sum(1 for f in findings if f.severity == "info"),
                "by_rule": dict(counts),
            }
        )

    if args.json_out:
        out_path = Path(args.json_out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(
            json.dumps(
                {"summary": per_file_summary, "findings": [asdict(f) for f in all_findings]},
                ensure_ascii=False,
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )

    if args.all:
        print(f"{'Script':34s} {'Total':>5s} {'High':>5s} {'Med':>5s} {'Info':>5s}  Top Rules")
        print("-" * 100)
        for row in sorted(per_file_summary, key=lambda r: (r["high"], r["medium"], r["total"]), reverse=True):
            name = Path(row["file"]).name
            top_rules = sorted(row["by_rule"].items(), key=lambda kv: (-kv[1], kv[0]))[:5]
            rules_str = ", ".join(f"{k}:{v}" for k, v in top_rules)
            print(f"{name:34s} {row['total']:5d} {row['high']:5d} {row['medium']:5d} {row['info']:5d}  {rules_str}")
    else:
        for f in all_findings:
            print(f"[{f.severity.upper():6s}] {f.file}:{f.line} ({f.rule}, {f.est_ticks}) {f.message}")
        if not all_findings:
            print("OK: 未发现可自动识别的微优化遗漏项。")

    if args.strict and any(f.severity == "high" for f in all_findings):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
