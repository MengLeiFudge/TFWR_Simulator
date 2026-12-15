# TFWR Unlock Fact Sheet

English | [简体中文](README.zh-CN.md)

This directory freezes unlock facts for reference by leaderboard strategy scripts and strategy documentation.

## File Responsibilities

- `unlock_snapshot.json`
  - Machine-readable fact table
  - Contains each unlock's prerequisite, maximum level, cost fields, effect fields, and per-level expanded results
- `unlock_snapshot.md`
  - Human-readable fact table
  - Used to quickly inspect unlock order, per-level costs, and per-level effects

## Sources of Truth

- Raw unlock data is extracted from `UnlockSO` in real game assets.
- Field definitions reference `UnlockSO` in `references/DecompiledSource/Core/Core.decompiled.cs`.
- Per-level cost expansion references `Farm.GetUnlockCost()`.
- Prerequisite checks reference `Farm.UnlockOrUpgrade()`.
- Per-level effect descriptions reference `TooltipUtils.UnlockTooltip()`.
- Actual gameplay mechanics additionally reference:
  - `Farm.MaxSpeedFactor()`
  - `Farm.ReceiveWater()`
  - `Farm.ReceiveFertilizer()`
  - `Growable.YieldFactor`
  - `GridManager.WorldSize`
  - `Helper.NumDrones()`

## Refresh Commands

First install the Python dependencies required to extract Unity assets:

```bash
python3 -m pip install UnityPy TypeTreeGeneratorAPI
```

Then run from the repository root:

```bash
python3 game_mcp/tools/extract_unlock_snapshot.py --format json --output references/unlocks/unlock_snapshot.json
python3 game_mcp/tools/extract_unlock_snapshot.py --format markdown --output references/unlocks/unlock_snapshot.md
```

If you prefer not to modify your active Python environment, install the dependencies into a temporary directory and set `PYTHONPATH` temporarily:

```bash
python3 -m pip install --target /tmp/tfwr_unitypy_deps UnityPy TypeTreeGeneratorAPI
PYTHONPATH=/tmp/tfwr_unitypy_deps python3 game_mcp/tools/extract_unlock_snapshot.py --format json --output references/unlocks/unlock_snapshot.json
PYTHONPATH=/tmp/tfwr_unitypy_deps python3 game_mcp/tools/extract_unlock_snapshot.py --format markdown --output references/unlocks/unlock_snapshot.md
```

After refreshing, verify the following:

- `parent_unlock` matches the current in-game tech tree.
- `max_unlock_level` matches the current game assets.
- `levels[].cost` is properly expanded by `multiUnlockFactor`.
- `levels[].effect` matches decompiled tooltips and actual game mechanics.
