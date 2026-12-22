#!/usr/bin/env python3
"""Static micro-optimization auditor for TFWR leaderboard & resource scripts.

Scans Python ASTs against verified native Language.cs tick costs to catch
free/low-risk tick waste before L3 acceptance (e.g., pass vs continue,
redundant pre-checks before fallible APIs, x == 0 vs not x, repeated
lookups in hot loops).

Usage:
    python local_simulator/headless/micro_audit.py leaderboard/scripts/lb_rice_single.py
    python local_simulator/headless/micro_audit.py --all
    python local_simulator/headless/micro_audit.py --all --json out.json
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


def _is_zero_const(node: ast.AST) -> bool:
    return isinstance(node, ast.Constant) and type(node.value) is int and node.value == 0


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
    def __init__(self, rel_path: str, static_modules: set[str], func_names: set[str]) -> None:
        self.rel_path = rel_path
        self.static_modules = static_modules
        self.func_names = func_names
        self.loop_depth = 0
        self.branch_depth = 0
        self.findings: list[Finding] = []
        self.wildcard_import_seen = False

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

    def visit_ImportFrom(self, node: ast.ImportFrom) -> None:
        if node.module != "__builtins__" and any(a.name == "*" for a in node.names):
            self.wildcard_import_seen = True
            self._add(
                node,
                "wildcard_import",
                "high",
                "+1t/builtin_call",
                f"from {node.module} import * 降级本作用域所有内置名为动态调用（+1t/次），改为 import 或显式导入",
            )
        self.generic_visit(node)

    def _scan_stmt_sequence(self, stmts: list[ast.stmt]) -> None:
        for i, stmt in enumerate(stmts):
            # Detect: while get_ground_type() != Clay: dig()  (with or without immediate plant() after)
            if isinstance(stmt, ast.While):
                test = stmt.test
                if isinstance(test, ast.Compare) and len(test.ops) == 1 and isinstance(test.ops[0], ast.NotEq):
                    if _is_call_name(test.left, {"get_ground_type"}) or _is_call_name(
                        test.comparators[0], {"get_ground_type"}
                    ):
                        if len(stmt.body) == 1 and isinstance(stmt.body[0], ast.Expr) and _is_call_name(
                            stmt.body[0].value, {"dig"}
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
                                "while get_ground_type() != ...: dig() 若后续紧接 plant(...) 可合并为 while not plant(...): dig()（省 k+2 ticks/格）",
                            )
            # Detect: while ...: pass
            if isinstance(stmt, ast.While):
                if len(stmt.body) == 1 and isinstance(stmt.body[0], ast.Pass):
                    uses_zero_tick_cond = any(
                        isinstance(sub, ast.Call)
                        and isinstance(sub.func, ast.Name)
                        and sub.func.id in {"get_time", "get_tick_count"}
                        for sub in ast.walk(stmt.test)
                    )
                    self._add(
                        stmt.body[0],
                        "pass_in_loop",
                        "medium" if uses_zero_tick_cond else "high",
                        "-1t/iter",
                        "while 循环内 pass 收费 1t/轮（PassNode），改用零费 continue（ContinueNode=0t）或 _ = None（注：纯 get_time() 条件依赖比较算子 1t 推进时间，勿用于 0t 死循环）",
                    )
            if isinstance(stmt, ast.For):
                if len(stmt.body) == 1 and isinstance(stmt.body[0], ast.Pass):
                    self._add(
                        stmt.body[0],
                        "pass_in_loop",
                        "medium",
                        "-1t/iter",
                        "for 空循环内 pass 收费 1t/轮；若不是有意凑延迟，可改用 continue（0t）或删除",
                    )
            # Detect: if can_move(d): move(d)  or  if can_harvest(): harvest()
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
                f"if/for/while 块内定义 def {node.name} 会失去静态标记（后续调用 +1t）；需动态切换且保 0t 分派时，改由外层辅助函数内 global {node.name}; def {node.name} 定义",
            )
        prev_branch = self.branch_depth
        self.branch_depth = 0
        self._scan_stmt_sequence(node.body)
        self.generic_visit(node)
        self.branch_depth = prev_branch

    def visit_While(self, node: ast.While) -> None:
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
            and isinstance(node.iter.args[0].right, ast.Constant)
            and type(node.iter.args[0].right.value) is int
            and node.iter.args[0].right.value == 1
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

    def visit_Compare(self, node: ast.Compare) -> None:
        if self.loop_depth > 0 and len(node.ops) == 1:
            op = node.ops[0]
            rhs = node.comparators[0]
            if isinstance(op, (ast.Eq, ast.NotEq)) and (_is_zero_const(node.left) or _is_zero_const(rhs)):
                self._add(
                    node,
                    "compare_zero_in_loop",
                    "medium",
                    "-1t/iter",
                    "热循环内 == 0 / != 0 比 not x / if x 多收 1t（数值语境确认非 None 后可改 not x / x）",
                )
        self.generic_visit(node)

    def visit_Pass(self, node: ast.Pass) -> None:
        # Standalone pass inside a loop (when not the sole statement caught above)
        if self.loop_depth > 0:
            # Skip if already reported as sole body of while/for
            if not any(f.line == node.lineno and f.rule == "pass_in_loop" for f in self.findings):
                self._add(
                    node,
                    "pass_in_loop",
                    "info",
                    "-1t/hit",
                    "循环内出现 pass（1t/次）；若非刻意时钟凑延迟，可用 continue 或 _ = None（0t）替代",
                )

    def visit_Assign(self, node: ast.Assign) -> None:
        # Flag aliasing a user-defined function (drops static 0t dispatch to 1t)
        if isinstance(node.value, ast.Name) and node.value.id in self.func_names:
            self._add(
                node,
                "user_func_alias",
                "info",
                "+1t/call",
                f"自定义函数 {node.value.id} 赋给别名变量会失去静态 0t 分派（每次调用 +1t）",
            )
        elif isinstance(node.value, ast.Name) and node.value.id in {"get_tick_count", "get_time", "quick_print"}:
            self._add(
                node,
                "free_builtin_alias",
                "medium",
                "+1t/call",
                f"0t 内置函数 {node.value.id} 赋给普通变量后失静态标记，经变量调用实收 1t；真 0t 空操作请用静态空函数 def f(): return",
            )
        # Flag large constant literal lists that can be tuples if read-only
        if isinstance(node.value, ast.List) and len(node.value.elts) >= 8:
            def _is_static_elem(el: ast.AST) -> bool:
                if isinstance(el, (ast.Constant, ast.Name, ast.Attribute)):
                    return True
                if isinstance(el, ast.UnaryOp) and isinstance(el.op, (ast.USub, ast.UAdd)) and isinstance(el.operand, ast.Constant):
                    return True
                if isinstance(el, ast.Tuple):
                    return all(_is_static_elem(x) for x in el.elts)
                return False
            if all(_is_static_elem(el) for el in node.value.elts):
                n_elts = len(node.value.elts)
                self._add(
                    node.value,
                    "const_list_literal",
                    "info",
                    f"-{n_elts - 1}t/init",
                    f"长度为 {n_elts} 的静态列表建表收 {n_elts}t 且解包收 1t；若只读不修改，改用元组仅收 1t 且解包 0t",
                )
        self.generic_visit(node)


def audit_file(path: Path) -> list[Finding]:
    src = path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(path))
    try:
        rel = str(path.resolve().relative_to(REPO_ROOT)).replace("\\", "/")
    except ValueError:
        rel = str(path)
    auditor = MicroAuditor(rel, _collect_static_imports(tree), _collect_func_defs(tree))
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
    parser = argparse.ArgumentParser(description="TFWR 静态微优化扫描器（AST Micro-Audit）")
    parser.add_argument("files", nargs="*", help="待检查的脚本路径")
    parser.add_argument("--all", action="store_true", help="扫描全部 leaderboard/scripts/lb_*.py")
    parser.add_argument("--severity", choices=["all", "medium", "high"], default="all", help="最低严重度过滤")
    parser.add_argument("--json", dest="json_out", help="输出 JSON 报告路径")
    args = parser.parse_args()

    targets = list(_iter_targets(args))
    if not targets:
        parser.error("请提供至少一个脚本路径，或使用 --all")

    rank = {"high": 3, "medium": 2, "info": 1}
    min_rank = 1 if args.severity == "all" else rank[args.severity]

    all_findings: list[Finding] = []
    per_file_summary: list[dict] = []

    for path in targets:
        findings = [f for f in audit_file(path) if rank[f.severity] >= min_rank]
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
        print(f"{'Script':34s} {'Total':>5s} {'High':>5s} {'Med':>5s} {'Info':>5s}  Rules")
        print("-" * 96)
        for row in sorted(per_file_summary, key=lambda r: (r["high"], r["medium"], r["total"]), reverse=True):
            name = Path(row["file"]).name
            rules_str = ", ".join(f"{k}:{v}" for k, v in sorted(row["by_rule"].items()))
            print(f"{name:34s} {row['total']:5d} {row['high']:5d} {row['medium']:5d} {row['info']:5d}  {rules_str}")
    else:
        for f in all_findings:
            print(f"[{f.severity.upper():6s}] {f.file}:{f.line} ({f.rule}, {f.est_ticks}) {f.message}")
        if not all_findings:
            print("OK: 未发现可自动识别的微优化遗漏项。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
