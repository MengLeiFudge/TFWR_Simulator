# Game Script Type Checking

English | [简体中文](README.zh-CN.md)

The repository root's [ty.toml](../ty.toml) adds this directory to the module search path. Consequently, `from __builtins__ import *` in `resource_farming/`, `achievement/`, and `leaderboard/scripts/` resolves against [__builtins__.pyi](__builtins__.pyi) without requiring a link to a live game save. This stub file is strictly for editors and static checking.

Run from the repository root:

```bash
ty check resource_farming achievement leaderboard/scripts typings
```

The `ty` LSP uses the same game configuration. Historical codebases are explicitly excluded via `src.exclude` in `ty.toml`; neither default checks nor deployments treat archived files as active entry points. Diagnostics focus on errors and warnings—optional-return approximations and unused variables may still trigger notices; static checking does not replace original game syntax validation, local simulation, or real-game verification.

Templates inside per-board research directories can also be checked individually by file path, e.g., `ty check leaderboard/research/lb_rice/lb_rice.py`. `overrides.include` specifies special rules for game scripts, while the default scan scope is controlled by `src`.

Standard Python control tools do not use the game built-in stubs. Root-level game stubs treat names like `str` as functions, which interferes with host annotation checking; when checking `game_mcp`, use an isolated CPython workspace without game stubs on a verified byte-identical copy of the package before reporting LSP results. Never modify host type annotations to appease game stubs.

## Stub Sources and Maintenance

Stubs are extracted from the game-provided type template, retaining function signatures, generics, enums, and contributor attribution while omitting docstrings and function bodies; the source SHA256 is recorded in the file header. Underground hats, leaderboards, and unlocks are supplemented from the [asset snapshot](../local_simulator/headless/data/assets.json) and verified against `Core.decompiled.cs`; see [Original Syntax Validation](../local_simulator/headless/syntax-validation.md) for current language and import boundaries.

When an enum conflicts with the game, verify against the asset registry and live game first, then sync the stub and source fingerprint. On Windows-mounted drives, verify full byte integrity per [Integrity Requirements](../docs/wsl-file-read.md#完整性要求); see [Existing Evidence](../docs/wsl-file-read.md#本次证据) for the colored-block stub correction and truncation interception.

After a game update, read the new live `__builtins__.py`, verify function signatures and asset enums, and update the local stubs and source fingerprint. Newly added APIs must be backed by the game registry and asset evidence; unregistered methods found in decompiled code cannot be treated as usable APIs. Never modify the real save's type file to satisfy a checker.

## Static Boundaries of the Game Language

- `measure()` preserves a union return type of `int`, coordinate tuple, and `str`. When the checker cannot narrow the result from current farm state, use an error-coded `ty: ignore` only at call sites whose entity or ground type has been verified, documenting the state precondition. Re-verify the precondition and suppression scope whenever changing the entity, ground, or return usage at that site.
- The game's `global` keyword searches enclosing parent scopes for bindings. Configuration disables Python module-binding `unresolved-global` warnings for resource, achievement, and leaderboard entry points, while keeping checks for undefined names, unknown attributes, and argument types enabled.
- Approximations from the game template that omit `None` on certain optional returns—including `measure`, `get_companion`, `spawn_drone`, entity queries, and some prospecting APIs—are retained. These functions can still return `None` in-game, so never delete failure handling based on an editor's unreachable-code hint.
- Modern Python type syntax inside `.pyi` is read only by the checker. Game scripts must still obey game language rules and must never add runtime `typing` imports, assertions, or cast calls for type checking.
