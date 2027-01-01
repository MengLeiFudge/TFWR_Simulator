#!/usr/bin/env python3
"""Build a paste-in block of movement utilities.

Runs on your computer with normal Python 3, NOT inside the game. Paste the
output at the top level of a game script; nothing needs to be imported.

    python export_m_cache_next_gen.py -f move_to -f get_distance
    python export_m_cache_next_gen.py -f move_to:start=m --load chunked
    python export_m_cache_next_gen.py -f move_to -f move_to@m -f move_to@cache:input=ticket
    python export_m_cache_next_gen.py --route tour=0,0:5,2:1,7:order=best:end=loop
    python export_m_cache_next_gen.py --init farm.txt     (writes a template)
    python export_m_cache_next_gen.py --recipe farm.txt

Feature:  -f NAME[@m|cache|nextgen][:key=value]...   (--list-features for all)
    input=packed|ticket             @nextgen: packed position = x*(2*size+1) + y
    input=xy|tuple|ticket           @m and @cache
    current=optional|tracked        tracked: only for functions that move
    op=hook|none|NAME               what runs after every step
    as=NAME                         name of the generated function
    start=m                         behaves like m until the tables are loaded
    table=full|split                nextgen move_to/move_by_offset: split builds
                                    far fewer paths, but each call costs more

Without @ and input= you get the fastest generation and input. A function is
named NAME, plus _GEN, _INPUT, _split and _tracked where those differ from the
fastest choice.

Route:    --route NAME=X,Y:X,Y:...[:key=value]...   a fixed tour, precomputed
    order=given|best                best: reorders the stops after the first
    end=free|loop                   loop: comes back to the first stop
    wrap=true|false                 false: never crosses the world edges
    stop=FUNC|none                  called after every leg (default at_stop)

Options:
    -w 32  or  -w 8,16,32           world size(s), 3 to 32
    -b GEN                          generation for features without @
    --load now|parallel|call|chunked|drone
                                    when and how the tables are built
    --chunk N                       paths built per load_step() (chunked)
    --underscore none|all|LIST      prefix "_" to: tables, paths, helpers
    --const NAME=X,Y                packed position constant
    --offset NAME=DX,DY             packed offset constant, any whole numbers
    --const-list NAME=X,Y:X,Y...    a tuple of packed positions
    --offset-list NAME=DX,DY:...    a tuple of packed offsets
    --const-xy, --offset-xy, --const-list-xy, --offset-list-xy
                                    the same as (x, y) tuples, for @m and @cache
    Every constant flag also takes NAME@SIZE=..., the value for one world
    size, which wins over NAME=... for that size.
    --ops FILE                      your operation functions, copied in
    --recipe FILE                   one feature or option per line, # comments
    --init FILE                     write a commented recipe to start from
    --check                         print the figures and hints, write nothing
    --out FILE  or  --stdout        where the block goes. Default: for farm.txt,
                                    farm_block.py beside it; without a recipe,
                                    m_embed_<size>.py beside this tool
    --no-hints                      don't print suggestions
    --comments full|compact         compact keeps the command, one title line
                                    per function and the constant comments;
                                    warnings are printed to the terminal

A recipe can hold its own options and feature list:
    [options]                       world, backend, load, chunk, underscore,
    load = drone                    comments, ops, out, hints (yes|no); ops and
                                    out are relative to the recipe's folder.
    [features]                      What you type on the command line wins.
    move_to:current=tracked

A recipe file may end with sections, which are easier for long batches:
    [const]  [offset]  [const-list]  [offset-list]      NAME = X,Y  X,Y ...
    [const xy] [offset xy] [const-list xy] [offset-list xy]
    [route NAME]                    order=best end=loop, then X,Y stops
The first four may be tagged "packed", which is also what no tag means.
A list or a route may go on over several lines, and a comma between two X,Y
pairs is ignored. A list of up to 32 values is one line, a longer one has 32 on
each; packed lists get their coordinates in a comment above. NAME@SIZE = ...
gives the value of one world size.

Packed numbers depend on the world size: a position is x*(2*size+1) + y and an
offset is stored with both parts from -(size-1) to 0, so a full loop is 0 (stay)
and any larger step wraps. With several sizes, request_ws_update() sets the
constants again. A position outside a world is an error.

Code size, setup ticks, ticks per call and suggestions are printed to the
terminal (stderr) and never change the output.
"""
import argparse
import ast
import io
import keyword
import random
import re
import shlex
import sys
import tokenize
from collections import Counter
from dataclasses import dataclass, replace
from pathlib import Path

GENERATIONS = ("m", "cache", "nextgen")
PAIR = ("xy", "tuple", "ticket")     # two positions, or a position and an offset
ONE = ("xy", "ticket")               # one axis
PACKED = ("packed", "ticket")

# name -> generation -> (input modes, input modes that allow current=tracked).
# The first generation and the first input mode are the defaults.
FEATURES = {
    "move_to": {"nextgen": (PACKED, ("packed",)),
                "cache": (PAIR, ("xy", "tuple")),
                "m": (PAIR, ("xy", "tuple"))},
    "move_x": {"cache": (ONE, ("xy",)), "m": (ONE, ("xy",))},
    "move_y": {"cache": (ONE, ("xy",)), "m": (ONE, ("xy",))},
    "move_by_offset": {"nextgen": (("packed",), ("packed",)),
                       "cache": (("xy", "tuple"), ("xy", "tuple")),
                       "m": (("xy", "tuple"), ("xy", "tuple"))},
    "bounded_move_to": {"m": (PAIR, ("xy", "tuple"))},
    "bounded_move_x": {"m": (ONE, ("xy",))},
    "bounded_move_y": {"m": (ONE, ("xy",))},
    "get_distance": {"nextgen": (PACKED, ()), "cache": (PAIR, ()),
                     "m": (PAIR, ())},
    "get_axis_distance": {"cache": (ONE, ()), "m": (ONE, ())},
    "get_coordinate_by_offset": {"nextgen": (PACKED, ()), "m": (PAIR, ())},
    "get_x_axis_by_offset": {"m": (ONE, ())},
    "get_y_axis_by_offset": {"m": (ONE, ())},
}
NOT_OFFERED = {
    ("move_x", "nextgen"): "it would cost the same ticks as move_to; use @cache",
    ("move_y", "nextgen"): "it would cost the same ticks as move_to; use @cache",
    ("get_coordinate_by_offset", "cache"): "it would be the same code as @m",
}

NODE_LIMIT = 100000                   # code nodes a leaderboard script may use
DIRECTIONS = (("e", "East"), ("n", "North"), ("w", "West"), ("s", "South"))
SPAWN_TICKS = 200
# what --load drone costs the main drone: starting the helper, then collecting
# its tables (plus 1 per start=m function); measured in the simulator
DRONE_TICKS = SPAWN_TICKS + 9
GENERATED_MARK = "# Movement utilities"  # in the header of every block
TABLE_ORDER = ("direction", "x_packed_direction", "y_packed_direction",
               "axis_direction", "x_axis_direction", "y_axis_direction",
               "distance", "axis_distance", "offset")
UNDERSCORE_GROUPS = ("tables", "paths", "helpers")
# tables whose slots hold paths
PATH_TABLES = ("direction", "x_packed_direction", "y_packed_direction",
               "x_axis_direction", "y_axis_direction")
# tables read with a packed number; a few of their slots are never read
PACKED_TABLES = ("direction", "x_packed_direction", "y_packed_direction",
                 "distance", "offset")
# [options] key in a recipe -> the flags that mean the same (the first is used)
RECIPE_OPTIONS = {"world": ("-w", "--world-size"), "backend": ("-b", "--backend"),
                  "load": ("--load",), "chunk": ("--chunk",),
                  "underscore": ("--underscore",), "comments": ("--comments",),
                  "ops": ("--ops",), "out": ("--out",),
                  "hints": ("--no-hints",)}
TEMPLATE = """\
# Recipe for export_m_cache_next_gen.py
#   python export_m_cache_next_gen.py --recipe %(name)s
# writes %(block)s beside this file. Text after # is ignored: remove the # in
# front of an example to turn it on.

[options]
world     = 32
# load      = now       # now, parallel, call, chunked, drone
# comments  = full      # full, compact
# out       = %(block)s
# ops       = my_ops.py

[features]
move_to
# move_to:current=tracked
# move_by_offset
# get_distance
# get_coordinate_by_offset
# move_to@cache
# move_to@m

# --- packed numbers, for @nextgen: NAME = x,y  or  NAME = dx,dy
# (NAME@8 = x,y is the value for world size 8 only)
# [const]
# home  = 0,0
# [offset]
# step  = -3,10
# [const-list]
# plots = 0,0  5,2  1,7
# [offset-list]
# ring  = 1,0  0,1  -1,0  0,-1

# --- (x, y) tuples, for @m and @cache
# [const-list xy]
# beds  = 0,0  5,2

# --- a fixed tour; define at_stop() in your script
# [route tour]
# order=best end=loop
# 0,0  5,2  1,7  6,6
"""
ROW = 32                              # values per line of a long tuple
NOTES_PER_LINE = 16                   # coordinates per comment line above a list
LEFT_OUT = re.compile(r"(\d+)(?:-(\d+))? ticks \(\+(\d+) if current is left out\)")
UNTIL_LOADED = re.compile(r"(\d+)(?:-(\d+))? ticks, (\d+)(?:-(\d+))? ticks once "
                          r"loaded \(\+(\d+) if current is left out\)$")
# recipe sections beyond single packed constants, each also a --flag
DATA_KINDS = ("const-xy", "offset-xy", "const-list", "const-list-xy",
              "offset-list", "offset-list-xy")
DATA_SECTIONS = ("const", "offset", "const-list", "offset-list", "const xy",
                 "offset xy", "const-list xy", "offset-list xy")
# Names the block defines itself, so as= can't reuse them
RESERVED = ("load_step", "load_tables", "request_ws_update", "sync_position",
            "operation", "enable_no_operation", "new_ws")
# Game names the block itself calls: reusing one breaks the block
BLOCK_USES = ("move", "East", "North", "West", "South", "range", "get_pos_x",
              "get_pos_y", "get_world_size", "spawn_drone", "wait_for",
              "has_finished")
# The rest of the game's names: reusing one only hides it from your script
GAME_NAMES = frozenset("""Direction Drone East Entities Entity Ground Grounds
Hat Hats Item Items Leaderboard Leaderboards North South Unlock Unlocks West abs
add append bool can_harvest can_move can_push change_hat clear dict dig
do_a_flip float get_companion get_cost get_entity_type get_ground_type
get_hardness get_hover get_pos_x get_pos_y get_pos_z get_stability
get_tick_count get_time get_water get_world_size harvest has_finished hover
insert int jump leaderboard_run len list max max_drones measure min move
num_drones num_items num_unlocked pet_the_piggy place plant pop print
prospect_iron prospect_quartz push quick_print random range remove
set_execution_speed set_world_size set simulate spawn_drone str swap till tuple
unlock use_item wait_for""".split())
# Variables of the block's loaders (--underscore helpers puts "_" in front)
HELPER_NAMES = ("current_packed", "current_tile", "current_x", "current_y",
                "loaders", "loaded", "world_size", "half_size", "load_job",
                "load_finish", "load_half", "half_paths", "install_tables",
                "chunks", "chunk_index", "stride")
NUMBERED_HELPERS = (r"(?:load_chunk|load_world|load_paths|paths_world|load_rows"
                    r"|rows_world)\d+")
SIDES = {"x": ("East", "West"), "y": ("North", "South")}
TABLES_TITLE = "# ---- tables ---- (e2n3 = 2 East then 3 North, stay = no move)"
FILLER_NOTE = "# _ fills the slots that no position or offset reads"
EXACT_ORDER_LIMIT = 16                # order=best is proven best up to this
CHAIN_TICKS = 2                       # a loader checking the size below


# ---------------------------------------------------------------- packing
def stride_of(size):
    """Packed position = x * stride + y. The parts of an offset, or of one
    position minus another, run from -(size-1) to size-1: 2*size+1 is wide
    enough to keep them apart."""
    return 2 * size + 1


def pack(x, y, size):
    return x * stride_of(size) + y


def pack_offset(dx, dy, size):
    """An offset with both parts written as -(size-1)..0: east and north go the
    long way round. Every shift has exactly one such form, a full loop is 0,
    and position + offset then stays inside the offset table."""
    return pack(-(-dx % size), -(-dy % size), size)


def period(size):
    """The (dx, dy), wrapped into the world, at every index of a packed table.
    A negative index counts from the end of the tuple, and the table repeats
    exactly there. None: a slot nothing reads (its dy would be -size or size)."""
    stride, cells = stride_of(size), []
    for index in range(size * stride):
        dy = (index + size) % stride - size
        cells.append(None if abs(dy) == size
                     else ((index - dy) // stride % size, dy % size))
    return cells


class ExportError(Exception):
    pass


@dataclass
class Feature:
    name: str
    gen: str
    input: str
    current: str = "optional"
    op: str = "none"
    default_op: str = "none"
    start: str = None
    alias: str = None
    table: str = "full"
    source: str = None          # as written, to find its recipe line

    @property
    def is_move(self):
        return "move" in self.name

    @property
    def tracked(self):
        return self.current == "tracked"

    @property
    def relative(self):
        return self.name in ("move_by_offset", "get_coordinate_by_offset")

    @property
    def axes(self):
        if self.name.endswith("_x") or "_x_axis" in self.name:
            return ("x",)
        if self.name.endswith("_y") or "_y_axis" in self.name:
            return ("y",)
        return ("x", "y")


@dataclass
class Route:
    name: str
    points: list
    order: str = "given"
    end: str = "free"
    wrap: bool = True
    stop: str = "at_stop"


# ---------------------------------------------------------------- parsing
def parse_feature(text, default_gen=None, default_op="none"):
    """default_gen (-b) applies to features without @ that exist in it."""
    head, *settings = [part.strip() for part in text.split(":")]
    name, _, gen = head.partition("@")
    if name not in FEATURES:
        raise ExportError("unknown feature %r (see --list-features)" % name)
    offered = FEATURES[name]
    if not gen:
        gen = default_gen if default_gen in offered else next(iter(offered))
    if gen not in GENERATIONS:
        raise ExportError("%s: generation must be m, cache or nextgen" % text)
    if gen not in offered:
        why = NOT_OFFERED.get((name, gen), "only in @%s" % "/@".join(offered))
        raise ExportError("%s: not offered in @%s: %s" % (text, gen, why))
    inputs, trackable = offered[gen]

    values = {}
    for setting in settings:
        key, _, value = setting.partition("=")
        if key == "return":
            raise ExportError("%s: there is no return= setting; the destination "
                              "is returned whenever that costs nothing" % text)
        if key not in ("input", "current", "op", "as", "start", "table") \
                or key in values or not value:
            raise ExportError("%s: bad or repeated setting %r" % (text, setting))
        values[key] = value

    feature = Feature(name, gen, values.get("input", inputs[0]),
                      values.get("current", "optional"), default_op=default_op)
    if feature.input not in inputs:
        why = ""
        if feature.input == "packed":
            why = " (packed positions are only for @nextgen)"
        elif feature.input == "ticket" and name == "move_by_offset" \
                and gen != "nextgen":
            why = " (an offset tuple is already one value: use input=tuple)"
        raise ExportError("%s: input must be %s%s"
                          % (text, " or ".join(inputs), why))
    if feature.current == "passed":
        raise ExportError("%s: there is no current=passed; just pass the value, "
                          "which skips the default" % text)
    if feature.current not in ("optional", "tracked"):
        raise ExportError("%s: current must be optional or tracked" % text)
    if feature.tracked and not feature.is_move:
        raise ExportError("%s: current=tracked is only for functions that move"
                          % text)
    if feature.tracked and feature.input not in trackable:
        raise ExportError("%s: current=tracked needs input=%s here (the tracked "
                          "position replaces the second value)"
                          % (text, " or ".join(trackable)))
    feature.op = values.get("op", default_op if feature.is_move else "none")
    if "op" in values and not feature.is_move:
        raise ExportError("%s: op only applies to movement" % text)
    feature.start = values.get("start")
    if feature.start not in (None, "m"):
        raise ExportError("%s: start can only be m" % text)
    if feature.start and gen == "m":
        raise ExportError("%s: start=m is for cache or nextgen" % text)
    feature.table = values.get("table", "full")
    if feature.table == "shared":
        raise ExportError("%s: table=shared is gone: move_by_offset now reads "
                          "the same table as move_to, so drop it" % text)
    if feature.table not in ("full", "split"):
        raise ExportError("%s: table must be full or split" % text)
    if "table" in values and (gen != "nextgen"
                              or name not in ("move_to", "move_by_offset")):
        raise ExportError("%s: table= only applies to nextgen move_to and "
                          "move_by_offset" % text)
    feature.alias = values.get("as")
    if feature.alias and not feature.alias.isidentifier():
        raise ExportError("%s: %r is not a valid name" % (text, feature.alias))
    return feature


def default_name(f):
    """NAME, plus what differs from the fastest choice of that feature."""
    offered = FEATURES[f.name]
    name = f.name
    if f.gen != next(iter(offered)):
        name += "_" + f.gen
    if f.input != offered[f.gen][0][0]:
        name += "_" + f.input
    if f.table != "full":
        name += "_" + f.table
    if f.tracked:
        name += "_tracked"
    if f.is_move and f.op != f.default_op:
        name += "_no_op" if f.op == "none" else "_" + f.op
    return name


def assign_names(features):
    """Name every feature without as=. A name depends only on the feature, so
    it stays the same whatever else is in the block."""
    for f in features:
        if not f.alias:
            f.alias = default_name(f)


def name_problem(name, block):
    """Why the block can't have a variable of the user's with this name."""
    if not re.fullmatch(r"[A-Za-z_]\w*", name, re.ASCII):
        return "%r is not a valid name" % name
    if keyword.iskeyword(name):
        return "%s is a Python keyword" % name
    if name in BLOCK_USES:
        return ("%s: the block calls the game's %s, so nothing else can have "
                "that name" % (name, name))
    if name in RESERVED or name in {block.helper(h) for h in HELPER_NAMES} \
            or re.fullmatch(block.helper(NUMBERED_HELPERS), name):
        return "%s is a name the block already uses" % name
    return None


def parse_route(text):
    name, eq, rest = text.partition("=")
    name = name.strip()
    if not eq or not name.isidentifier():
        raise ExportError("--route wants NAME=X,Y:X,Y:..., not %r" % text)
    route, seen = Route(name, []), set()
    for item in [part.strip() for part in rest.split(":") if part.strip()]:
        if "=" not in item:
            try:
                x, y = [int(part) for part in item.split(",")]
            except ValueError:
                raise ExportError("--route %s: a stop is X,Y, not %r"
                                  % (name, item))
            route.points.append((x, y))
            continue
        key, _, value = item.partition("=")
        choices = {"order": ("given", "best"), "end": ("free", "loop"),
                   "wrap": ("true", "false")}
        if key in seen or (key != "stop" and value not in choices.get(key, ())):
            raise ExportError("--route %s: bad or repeated setting %r"
                              % (name, item))
        if key == "stop":
            if value != "none" and not value.isidentifier():
                raise ExportError("--route %s: %r is not a function name"
                                  % (name, value))
            route.stop = None if value == "none" else value
        elif key == "wrap":
            route.wrap = value == "true"
        else:
            setattr(route, key, value)
        seen.add(key)
    if len(route.points) < 2:
        raise ExportError("--route %s needs at least two stops" % name)
    if route.order == "best" and len(set(route.points)) < len(route.points):
        raise ExportError("--route %s: order=best wants each stop once" % name)
    return route


# ---------------------------------------------------------------- routes
def leg(start, goal, size, wrap):
    """The directions from one tile to another: x first, then y."""
    steps = []
    for a, b, (forward, backward) in zip(start, goal, (SIDES["x"], SIDES["y"])):
        delta = b - a
        if wrap:
            delta %= size
            if delta > size // 2:
                delta -= size
        steps += [forward if delta > 0 else backward] * abs(delta)
    return steps


def tour_moves(points, size, wrap, loop):
    path = points + points[:1] if loop else points
    return sum(len(leg(a, b, size, wrap)) for a, b in zip(path, path[1:]))


def best_order(points, size, wrap, loop):
    """The stops reordered to need the fewest moves, starting at the first."""
    count = len(points)
    if count < 3:
        return list(points)
    dist = [[len(leg(a, b, size, wrap)) for b in points] for a in points]
    if count <= EXACT_ORDER_LIMIT:
        # Held-Karp: cheapest way through a set of stops, ending at each one
        rest = count - 1
        best = [[None] * rest for _ in range(1 << rest)]
        for i in range(rest):
            best[1 << i][i] = (dist[0][i + 1], None)
        for mask in range(1, 1 << rest):
            for last in range(rest):
                if best[mask][last] is None:
                    continue
                cost = best[mask][last][0]
                for step in range(rest):
                    if mask & (1 << step):
                        continue
                    total = cost + dist[last + 1][step + 1]
                    slot = best[mask | (1 << step)]
                    if slot[step] is None or total < slot[step][0]:
                        slot[step] = (total, last)
        full = (1 << rest) - 1
        last = min(range(rest), key=lambda i: best[full][i][0]
                   + (dist[i + 1][0] if loop else 0))
        order, mask = [], full
        while last is not None:
            order.append(last + 1)
            mask, last = mask ^ (1 << last), best[mask][last][1]
        return [points[0]] + [points[i] for i in reversed(order)]

    # Too many to try everything: nearest neighbour, then improve it
    def length(order):
        path = order + order[:1] if loop else order
        return sum(dist[a][b] for a, b in zip(path, path[1:]))

    order, left = [0], set(range(1, count))
    while left:
        step = min(left, key=lambda i: (dist[order[-1]][i], i))
        order.append(step)
        left.remove(step)
    def improve(order):
        current, improved = length(order), True
        while improved:
            improved = False
            for i in range(1, count):
                for j in range(i, count):
                    trials = [order[:i] + order[i:j + 1][::-1] + order[j + 1:]]
                    if j - i < 3:       # move a short run somewhere else
                        run, others = order[i:j + 1], order[:i] + order[j + 1:]
                        trials += [others[:k] + run + others[k:]
                                   for k in range(1, len(others) + 1)]
                    for trial in trials:
                        if length(trial) < current:
                            order, current = trial, length(trial)
                            improved = True
                            break
        return order

    given = list(range(count))
    if length(given) < length(order):
        order = given
    order = improve(order)
    # Shake the best order found and improve it again, a fixed number of times,
    # so the same stops always give the same route
    shuffler = random.Random(count)
    for _ in range(max(30, 6000 // count)):
        a, b, c = sorted(shuffler.sample(range(1, count), 3))
        trial = improve(order[:a] + order[b:c] + order[a:b] + order[c:])
        if length(trial) <= length(order):
            order = trial
    return [points[i] for i in order]


# ---------------------------------------------------------------- code size
def count_nodes(code):
    """Syntax nodes the game would count for this code on a leaderboard."""
    constants = ("Entities", "Items", "Grounds", "Hats", "Unlocks",
                 "Leaderboards")

    def block(statements):
        return 1 + sum(node(s) for s in statements)

    def node(n):
        if n is None:
            return 0
        kind = type(n).__name__
        if kind == "Module":
            return block(n.body)
        if kind == "FunctionDef":
            return 2 + block(n.body) + sum(map(node, n.args.defaults))
        if kind == "If":
            total = 1 + node(n.test) + block(n.body)
            if n.orelse:
                first = n.orelse[0]
                is_elif = len(n.orelse) == 1 and isinstance(first, ast.If) \
                    and first.col_offset == n.col_offset
                total += node(first) if is_elif else block(n.orelse)
            return total
        if kind == "While":
            return 1 + node(n.test) + block(n.body)
        if kind == "For":           # the loop variable is not a node
            return 1 + node(n.iter) + block(n.body)
        if kind == "Return":
            return 1 + node(n.value)
        if kind == "Assign":
            return 1 + node(n.targets[0]) + node(n.value)
        if kind == "AugAssign":
            return 1 + node(n.target) + node(n.value)
        if kind == "Expr":
            return node(n.value)
        if kind in ("Name", "Constant", "Pass", "Break", "Continue",
                    "Import", "ImportFrom"):
            return 1
        if kind == "Global":
            return len(n.names)
        if kind in ("Tuple", "List", "Set"):
            return 2 + sum(map(node, n.elts))
        if kind == "Dict":
            return 2 + sum(map(node, n.keys)) + sum(map(node, n.values))
        if kind == "Attribute":
            if isinstance(n.value, ast.Name) and n.value.id in constants:
                return 1
            return 2 + node(n.value)
        if kind == "BinOp":
            return 1 + node(n.left) + node(n.right)
        if kind == "UnaryOp":
            return 1 + node(n.operand)
        if kind == "BoolOp":
            return len(n.values) - 1 + sum(map(node, n.values))
        if kind == "Compare":
            return 1 + node(n.left) + sum(map(node, n.comparators))
        if kind == "Call":
            return 2 + node(n.func) + sum(map(node, n.args))
        if kind == "Subscript":
            return 2 + node(n.value) + node(n.slice)
        return 1 + sum(map(node, ast.iter_child_nodes(n)))

    # The game also keeps a node for every pair of grouping parentheses
    brackets, previous = 0, None
    skipped = (tokenize.NL, tokenize.INDENT, tokenize.DEDENT, tokenize.COMMENT)
    for token in tokenize.generate_tokens(io.StringIO(code).readline):
        if token.type in skipped:
            continue
        if token.type == tokenize.NEWLINE:
            previous = None
            continue
        if token.string == "(":
            call = previous is not None and (
                previous.string in (")", "]")
                or (previous.type == tokenize.NAME
                    and not keyword.iskeyword(previous.string)))
            brackets += not call
        previous = token
    return node(ast.parse(code)) + brackets


# ---------------------------------------------------------------- text helpers
def literal(items):
    return "(" + ",".join(items) + ("," if len(items) == 1 else "") + ")"


def rows(name, items, per_line):
    """A long tuple assignment, a few items per line."""
    lines = [name + " = ("]
    for start in range(0, len(items), per_line):
        lines.append("\t" + ",".join(items[start:start + per_line]) + ",")
    return lines + [")"]


def indent(lines):
    return ["\t" + line for line in lines]


# ---------------------------------------------------------------- generator
class Draft:
    """One function while it is put together: its parameters and body, the
    tables it reads and what a call costs."""

    def __init__(self, block, f, gen):
        """gen may be "m" for the stand-in of a cache or nextgen function."""
        self.block, self.f, self.gen = block, f, gen
        self.mode, self.axes = f.input, f.axes
        self.params, self.body, self.tables = [], [], set()
        self.ticks = 0
        self.omitted = 0                    # extra ticks if current is left out
        # nextgen works on packed numbers, m and cache on separate x and y
        self.packed = f.gen == "nextgen"
        self.direct = self.packed and gen == "nextgen"     # looked up as is
        self.first = "offset" if f.relative else "destination"
        self.source = block.current(f.input) if f.tracked and f.input != "xy" \
            else "current"                  # where the current position is

    def table(self, kind):
        self.tables.add(kind)
        return self.block.table(kind)

    def origin(self, axis):
        if self.f.tracked and self.mode == "xy":
            return self.block.current("xy", axis)
        return "from_" + axis

    def difference(self, axis):
        return "to_%s - %s" % (axis, self.origin(axis))


class Block:
    def __init__(self, sizes, underscore=(), features=()):
        self.sizes = sizes
        self.single = len(sizes) == 1
        self.underscore = underscore
        # the input form the tracked position is stored in, if there is one
        modes = sorted({f.input for f in features if f.tracked})
        self.tracked_mode = modes[0] if modes else None
        # if every mover is tracked, the queries can read the tracked position
        self.follow = self.tracked_mode if all(
            f.tracked for f in features if f.is_move) else None
        # A nextgen direction table needs a path for every step along one axis,
        # so cache can list those instead of building rows of its own
        self.reuse_paths = any(
            f.gen == "nextgen" and f.name in ("move_to", "move_by_offset")
            for f in features)
        # From three sizes on, cache-only blocks share their rows between
        # sizes; with two, the extra loaders cost about what they save
        self.share_rows = len(sizes) >= 3 and not self.reuse_paths
        # @cache tables that must also reach a full loop in both directions
        self.long = set()
        if any(f.name == "move_by_offset" and f.gen == "cache"
               for f in features):
            self.long = {"axis_direction", "x_axis_direction",
                         "y_axis_direction"}

    def named(self, group, base):
        return "_" + base if group in self.underscore else base

    def helper(self, base):
        return self.named("helpers", base)

    def table(self, kind):
        base = kind + "_policy"
        if self.single:
            base = "world%d_%s" % (self.sizes[0], base)
        return self.named("tables", base)

    @property
    def ws(self):
        return str(self.sizes[0]) if self.single else self.helper("world_size")

    @property
    def half(self):
        return str(self.sizes[0] // 2) if self.single else self.helper("half_size")

    @property
    def stride(self):
        return str(stride_of(self.sizes[0])) if self.single \
            else self.helper("stride")

    @property
    def packed_here(self):
        return "get_pos_x() * %s + get_pos_y()" % self.stride

    def current(self, mode, axis=None):
        """Name of the tracked position."""
        if mode == "xy":
            return self.helper("current_" + axis)
        return self.helper("current_tile" if mode == "tuple"
                           else "current_packed")

    def read_current(self, mode):
        x, y = "get_pos_x()", "get_pos_y()"
        if mode == "packed":
            return ["%s = %s" % (self.current(mode), self.packed_here)]
        if mode == "tuple":
            return ["%s = (%s, %s)" % (self.current(mode), x, y)]
        return ["%s = %s" % (self.current(mode, "x"), x),
                "%s = %s" % (self.current(mode, "y"), y)]

    # ------------------------------------------------------------ functions
    def walk(self, head, f, direction="direction"):
        lines = [head, "\tmove(%s)" % direction]
        if f.op == "hook":
            lines.append("\toperation()")
        elif f.op != "none":
            lines.append("\t%s()" % f.op)
        return lines

    def m_axis(self, axis, difference, f):
        """Shortest way on one axis, computed instead of looked up."""
        forward, backward = SIDES[axis]
        steps = "steps_" + axis
        return (["%s = %s %% %s" % (steps, difference, self.ws),
                 "if %s <= %s:" % (steps, self.half)]
                + indent(self.walk("for _ in range(%s):" % steps, f, forward))
                + ["else:"]
                + indent(self.walk("for _ in range(%s, %s, -1):"
                                   % (self.ws, steps), f, backward)))

    def packed_sum(self, position):
        """(lines, expression, ticks) for position + offset without a table.
        Adding the world size makes the offset's y part positive."""
        values = {"p": position, "s": self.stride, "w": self.ws}
        return ["shifted = offset + %(w)s" % values], (
            "(%(p)s // %(s)s + shifted // %(s)s) %% %(w)s * %(s)s + "
            "(%(p)s %% %(s)s + shifted %% %(s)s - %(w)s) %% %(w)s" % values), 12

    def function(self, f, gen):
        """(parameters, body, tables used, ticks, ticks if current omitted).
        gen may be "m" for the stand-in of a cache or nextgen function."""
        d = Draft(self, f, gen)
        if f.name == "get_axis_distance":
            self.get_axis_distance(d)
        elif "_axis_by_offset" in f.name:
            self.get_axis_by_offset(d)
        else:
            self.parameters(d)
            self.unpack(d)
            {"move_to": self.move_to,
             "move_x": self.move_to,
             "move_y": self.move_to,
             "move_by_offset": self.move_by_offset,
             "bounded_move_to": self.bounded_move,
             "bounded_move_x": self.bounded_move,
             "bounded_move_y": self.bounded_move,
             "get_distance": self.get_distance,
             "get_coordinate_by_offset": self.get_coordinate_by_offset,
             }[f.name](d)
            if f.tracked:
                self.track(d)
            if f.is_move:
                self.give_back(d)
        return d.params, d.body, d.tables, d.ticks, d.omitted

    # ---- the steps most functions share
    def parameters(self, d):
        f, mode, axes = d.f, d.mode, d.axes
        passes_current = f.name != "move_by_offset" and not f.tracked
        if mode == "xy":
            stem = "offset_" if f.relative else "to_"
            d.params = [stem + a for a in axes]
            if passes_current:
                for a in axes:
                    if self.follow == "xy" and not f.is_move:
                        d.params.append("from_%s=%s"
                                        % (a, self.current("xy", a)))
                    else:
                        d.params.append("from_%s=get_pos_%s()" % (a, a))
                        d.omitted += 1
        elif mode == "ticket":
            d.params = ["ticket"]
            if len(axes) == 1:
                d.body.append("to_%s, from_%s = ticket" % (axes[0], axes[0]))
            else:
                d.body.append("%s, current = ticket" % d.first)
        else:
            d.params = [d.first]
            if passes_current and mode == "tuple":
                d.params.append("current")
            elif passes_current:                     # packed
                if self.follow == "packed" and not f.is_move:
                    d.params.append("current=" + self.current("packed"))
                else:
                    d.params.append("current=" + self.packed_here)
                    d.omitted = 4

    def unpack(self, d):
        """Break positions and offsets into x and y where the body needs to."""
        f, name = d.f, d.f.name
        if not d.direct and d.packed and name == "move_by_offset":
            d.body += ["shifted = offset + %s" % self.ws,
                       "offset_x = shifted // %s" % self.stride,
                       "offset_y = shifted %% %s - %s" % (self.stride, self.ws)]
            d.ticks += 4
        elif not d.direct and d.packed and name != "get_coordinate_by_offset":
            for axis, sign in (("x", "//"), ("y", "%")):
                d.body.append("to_%s = destination %s %s"
                              % (axis, sign, self.stride))
                d.body.append("from_%s = %s %s %s"
                              % (axis, d.source, sign, self.stride))
                d.ticks += 2
        elif not d.packed and d.mode in ("tuple", "ticket") and len(d.axes) == 2:
            prefix = "offset" if f.relative else "to"
            d.body.append("%s_x, %s_y = %s" % (prefix, prefix, d.first))
            if name != "move_by_offset" or (f.tracked and d.mode == "tuple"):
                d.body.append("from_x, from_y = %s" % d.source)

    def track(self, d):
        """Keep the tracked position up to date."""
        mode, axes = d.mode, d.axes
        if d.f.name != "move_by_offset":
            if mode == "xy":
                written = [self.current(mode, a) for a in axes]
                d.body += ["%s = to_%s" % (self.current(mode, a), a)
                           for a in axes]
            else:
                written = [self.current(mode)]
                d.body.append("%s = destination" % self.current(mode))
        elif mode == "packed":
            name = self.current(mode)
            written = [name]
            if d.gen == "m":
                lines, value, cost = self.packed_sum(name)
                if lines and lines[0] in d.body:       # already computed above
                    lines, cost = [], cost - 1
                d.body += lines + ["%s = %s" % (name, value)]
                d.ticks += cost
            else:
                d.body.append("%s = %s[%s + offset]"
                              % (name, d.table("offset"), name))
                d.ticks += 2
        elif mode == "tuple":
            written = [self.current(mode)]
            d.body.append("%s = ((from_x + offset_x) %% %s, "
                          "(from_y + offset_y) %% %s)"
                          % (self.current(mode), self.ws, self.ws))
            d.ticks += 5
        else:
            written = [self.current(mode, a) for a in axes]
            for a, name in zip(axes, written):
                d.body.append("%s = (%s + offset_%s) %% %s"
                              % (name, name, a, self.ws))
                d.ticks += 2
        d.body = ["global " + name for name in written] + d.body

    def give_back(self, d):
        """Return the destination wherever that costs nothing."""
        if d.f.name == "move_by_offset":
            if d.f.tracked and d.mode != "xy":
                d.body.append("return " + self.current(d.mode))
        elif len(d.axes) == 1:
            d.body.append("return to_" + d.axes[0])
        elif d.mode != "xy":
            d.body.append("return destination")

    # ---- one builder per feature
    def move_to(self, d):
        """move_to, and move_x and move_y, which are one axis of it."""
        if d.gen == "nextgen" and d.f.table == "split":
            d.body.append("displacement = destination - %s" % d.source)
            d.ticks += 1
            self.split_walk(d, "displacement")
        elif d.gen == "nextgen":
            d.body += self.walk("for direction in %s[destination - %s]:"
                                % (d.table("direction"), d.source), d.f)
            d.ticks += 3
        else:
            for a in d.axes:
                if d.gen == "m":
                    d.body += self.m_axis(a, "(%s)" % d.difference(a), d.f)
                    d.ticks += 6
                else:
                    self.cache_walk(d, a, d.difference(a))
                    d.ticks += 3

    def move_by_offset(self, d):
        if d.gen == "nextgen" and d.f.table == "split":
            self.split_walk(d, "offset")
        elif d.gen == "nextgen":
            d.body += self.walk("for direction in %s[offset]:"
                                % d.table("direction"), d.f)
            d.ticks += 2
        else:
            for a in d.axes:
                value = "offset_" + a
                if d.gen == "cache":
                    self.cache_walk(d, a, value)
                    d.ticks += 2
                else:
                    d.body += self.m_axis(a, value, d.f)
                    d.ticks += 5

    def split_walk(self, d, index):
        for a in d.axes:
            d.body += self.walk("for direction in %s[%s]:"
                                % (d.table(a + "_packed_direction"), index), d.f)
            d.ticks += 2

    def cache_walk(self, d, axis, index):
        if self.reuse_paths:                    # one table of paths per axis
            names, kind = "direction", axis + "_axis_direction"
        else:                                   # one table of (x, y) pairs
            names = "direction, _" if axis == "x" else "_, direction"
            kind = "axis_direction"
        d.body += self.walk("for %s in %s[%s]:"
                            % (names, d.table(kind), index), d.f)

    def bounded_move(self, d):
        for a in d.axes:
            forward, backward = SIDES[a]
            d.body += self.walk("for _ in range(%s, to_%s):"
                                % (d.origin(a), a), d.f, forward)
            d.body += self.walk("for _ in range(to_%s, %s):"
                                % (a, d.origin(a)), d.f, backward)
            d.ticks += 4

    def get_coordinate_by_offset(self, d):
        if d.gen == "nextgen":
            d.body.append("return %s[%s + offset]"
                          % (d.table("offset"), d.source))
            d.ticks += 2
        elif d.packed:
            lines, value, cost = self.packed_sum(d.source)
            d.body += lines + ["return " + value]
            d.ticks += cost
        else:
            d.body.append("return " + ", ".join(
                "(%s + offset_%s) %% %s" % (d.origin(a), a, self.ws)
                for a in d.axes))
            d.ticks += 5

    def get_distance(self, d):
        if d.gen == "nextgen":
            d.body.append("return %s[destination - %s]"
                          % (d.table("distance"), d.source))
            d.ticks += 2
        elif d.gen == "cache":
            name = d.table("axis_distance")
            d.body.append("return %s[to_x - from_x] + %s[to_y - from_y]"
                          % (name, name))
            d.ticks += 5
        else:
            for a in d.axes:
                d.body += ["steps_%s = (%s) %% %s"
                           % (a, d.difference(a), self.ws),
                           "if steps_%s > %s:" % (a, self.half),
                           "\tsteps_%s = %s - steps_%s" % (a, self.ws, a)]
            d.body.append("return steps_x + steps_y")
            d.ticks += 9

    def get_axis_distance(self, d):
        d.params = ["to_axis", "from_axis"]
        if d.mode == "ticket":
            d.params, d.body = ["ticket"], ["to_axis, from_axis = ticket"]
        if d.gen == "m":
            d.body += ["steps = (to_axis - from_axis) %% %s" % self.ws,
                       "if steps > %s:" % self.half,
                       "\treturn %s - steps" % self.ws,
                       "return steps"]
            d.ticks = 4
        else:
            d.body.append("return %s[to_axis - from_axis]"
                          % d.table("axis_distance"))
            d.ticks = 2

    def get_axis_by_offset(self, d):
        axis = d.axes[0]
        d.params = ["offset"]
        if d.mode == "ticket":
            d.params, d.body = ["ticket"], ["offset, from_%s = ticket" % axis]
        elif self.follow == "xy":
            d.params.append("from_%s=%s" % (axis, self.current("xy", axis)))
        else:
            d.params.append("from_%s=get_pos_%s()" % (axis, axis))
            d.omitted = 1
        d.body.append("return (from_%s + offset) %% %s" % (axis, self.ws))
        d.ticks = 2

    def notes(self, f):
        """Comment lines that say what a function does and what it takes."""
        name, mode, axis = f.name, f.input, f.axes[0]
        line = {"x": "column", "y": "row"}[axis]
        size = str(self.sizes[0]) if self.single else "(world size)"
        what = {
            "move_to": "Walks to the destination by the shortest way, "
                       "wrapping around.",
            "move_x": "Walks east or west to a column by the shortest way.",
            "move_y": "Walks north or south to a row by the shortest way.",
            "move_by_offset": "Walks by the offset, from wherever the drone is.",
            "bounded_move_to": "Walks to the destination, never wrapping "
                               "around the edges.",
            "bounded_move_x": "Walks to a column, never wrapping around.",
            "bounded_move_y": "Walks to a row, never wrapping around.",
            "get_distance": "Counts the moves between two tiles. "
                            "Nothing moves.",
            "get_axis_distance": "Counts the moves between two columns or "
                                 "two rows.",
            "get_coordinate_by_offset": "Returns where current + offset lands. "
                                        "Nothing moves.",
            "get_x_axis_by_offset": "Returns the column `offset` tiles east "
                                    "of from_x, wrapped.",
            "get_y_axis_by_offset": "Returns the row `offset` tiles north "
                                    "of from_y, wrapped.",
        }[name]
        lines = [what]
        nextgen = f.gen == "nextgen"
        positions = "positions x*%s + y" % self.stride if nextgen \
            else "positions (x, y)"
        offset_text = "offset: dx*%s + dy (east and north are positive)" \
            % self.stride if nextgen \
            else "offset: (dx, dy), east and north are positive"

        if name == "get_axis_distance":
            shape = "ticket: (to_axis, from_axis)" if mode == "ticket" \
                else "to_axis, from_axis"
            lines.append("  %s: two x values or two y values" % shape)
        elif "_axis_by_offset" in name:
            if mode == "ticket":
                lines.append("  ticket: (offset, from_%s): any whole number and "
                             "a %s" % (axis, line))
            else:
                lines.append("  offset: any whole number; from_%s: a %s"
                             % (axis, line))
        elif mode == "ticket" and len(f.axes) == 1:
            lines.append("  ticket: (to_%s, from_%s), two %ss"
                         % (axis, axis, line))
        elif mode == "ticket" and f.relative and nextgen:
            lines += ["  ticket: (offset, current)", "  " + offset_text,
                      "  current: position x*%s + y" % self.stride]
        elif mode == "ticket" and f.relative:
            lines += ["  ticket: ((dx, dy), (x, y))",
                      "  east and north are positive"]
        elif mode == "ticket" and nextgen:
            lines.append("  ticket: (destination, current), " + positions)
        elif mode == "ticket":
            lines.append("  ticket: ((to_x, to_y), (from_x, from_y))")
        elif mode == "xy":
            names = [] if f.relative else ["to_" + a for a in f.axes]
            if f.relative:
                lines.append("  offset_x, offset_y: tiles east and north "
                             "(negative: west, south)")
            if not f.tracked and name != "move_by_offset":
                names += ["from_" + a for a in f.axes]
            if names:
                lines.append("  %s: columns (x) and rows (y)" % ", ".join(names))
        elif f.relative:
            lines.append("  " + offset_text)
            if not f.tracked and name != "move_by_offset":
                lines.append("  current: position %s"
                             % ("x*%s + y" % self.stride if nextgen
                                else "(x, y)"))
        else:
            names = "destination" if f.tracked else "destination, current"
            lines.append("  %s: %s" % (names, positions))

        if f.relative and nextgen:
            low = "-%d" % (self.sizes[0] - 1) if self.single else "1 - size"
            high = str(self.sizes[0] - 1) if self.single else "size - 1"
            if name == "get_coordinate_by_offset":
                lines.append("  limits: dx and dy from %s to 0, as the offset "
                             "constants are" % low)
            elif f.tracked:
                lines.append("  limits: dx and dy from %s to 0, as the offset "
                             "constants are; a positive" % low)
                lines.append("  part can stop with an index error or lose the "
                             "tracked position")
            else:
                lines.append("  limits: dx and dy from %s to %s (destination - "
                             "current works too)" % (low, high))
        elif f.relative and f.gen == "cache" and name == "move_by_offset":
            lines.append("  limits: dx and dy from -%s to %s; outside them the "
                         "result is wrong" % (size, size))
        if self.follow == mode and mode in ("xy", "packed") and not f.is_move \
                and name != "get_axis_distance":
            lines.append("  left-out current values come from the tracked "
                         "position")
        if f.tracked:
            lines.append("  starts from the tracked position "
                         "(see sync_position)")

        if name in ("get_distance", "get_axis_distance"):
            lines.append("  returns: number of moves")
        elif name == "get_coordinate_by_offset":
            lines.append("  returns: position %s"
                         % ("x*%s + y" % self.stride if nextgen else "(x, y)"))
        elif "_axis_by_offset" in name:
            lines.append("  returns: %s" % line)
        elif name == "move_by_offset":
            if f.tracked and mode != "xy":
                lines.append("  returns: the new position")
        elif len(f.axes) == 1:
            lines.append("  returns: to_%s" % axis)
        elif mode != "xy":
            lines.append("  returns: the destination")
        return ["# " + text for text in lines]

    def emit(self, f, gen):
        """(title, notes, code, tables) of one function. All share one layout:
        a title with the tick cost, what it does, its inputs, then the code."""
        params, body, tables, ticks, omitted = self.function(f, gen)
        parts = [f.alias, gen, f.input]
        if f.table != "full" and gen == f.gen:
            parts.append(f.table)
        if f.tracked:
            parts.append("tracked")
        parts.append(self.cost(f, gen, ticks, omitted))
        code = ["def %s(%s):" % (f.alias, ", ".join(params))] + indent(body)
        return "# " + " | ".join(parts), self.notes(f), code, tables

    def cost(self, f, gen, ticks, omitted):
        # computed distances subtract once more per axis that wraps
        spread = 0
        if gen == "m" and f.name.endswith("distance"):
            spread = 2 if f.name == "get_distance" else 1
        text = "%d ticks" % ticks
        if spread:
            text = "%d-%d ticks" % (ticks, ticks + spread)
        if omitted:
            text += " (+%d if current is left out)" % omitted
        return text

    # ------------------------------------------------------------ tables
    def path_name(self, dx, dy, size):
        """e2n3 = East 2, then North 3."""
        name = ""
        for delta, forward, backward in ((dx, "e", "w"), (dy, "n", "s")):
            if delta:
                name += (forward + str(delta) if delta <= size // 2
                         else backward + str(size - delta))
        return self.named("paths", name or "stay")

    def path_value(self, pair, size):
        steps = []
        for delta, forward, backward in ((pair[0], "e", "w"), (pair[1], "n", "s")):
            if delta <= size // 2:
                steps += [self.named("paths", forward)] * delta
            else:
                steps += [self.named("paths", backward)] * (size - delta)
        return literal(steps)

    def table_cells(self, kind, size):
        """What a path table holds, slot by slot, as (dx, dy) steps inside the
        world. None: a slot nothing reads."""
        if kind in ("x_axis_direction", "y_axis_direction"):
            # rows for -size..size when offsets index it, else 0..size-1
            count = 2 * size + 1 if kind in self.long else size
            steps = [(i if i <= size else i - count) % size
                     for i in range(count)]
            on_x = kind.startswith("x")
            return [(d, 0) if on_x else (0, d) for d in steps]
        keep_x = kind != "y_packed_direction"
        keep_y = kind != "x_packed_direction"
        return [pair and (pair[0] * keep_x, pair[1] * keep_y)
                for pair in period(size)]

    def shared_paths(self, kinds, sizes):
        """The paths worth a variable: the ones that fill more than one slot,
        over all the tables and sizes, and stay, where a full loop ends up.
        The others are written where they are used."""
        uses = Counter(self.path_name(*pair, size)
                       for size in sizes for kind in PATH_TABLES if kind in kinds
                       for pair in self.table_cells(kind, size) if pair)
        stay = self.named("paths", "stay")
        return {name for name, count in uses.items()
                if count > 1 or name == stay}

    def table_parts(self, kinds, size, shared):
        """({pair: path name}, [(kind, lines, ticks)]) for one world size.
        shared: the names from shared_paths()."""
        paths, parts, per_line = {}, [], stride_of(size)

        def distance(dx, dy):
            return min(dx % size, -dx % size) + min(dy % size, -dy % size)

        for kind in TABLE_ORDER:
            if kind not in kinds:
                continue
            name, ticks, long = self.table(kind), 1, kind in self.long
            if kind in PATH_TABLES:
                cells = []
                for pair in self.table_cells(kind, size):
                    if pair is None:
                        cells.append("_")
                    elif self.path_name(*pair, size) in shared:
                        paths[pair] = self.path_name(*pair, size)
                        cells.append(paths[pair])
                    else:           # used once: written here, 1 tick to build
                        cells.append(self.path_value(pair, size))
                        ticks += 1
                lines = rows(name, cells,
                             ROW if "axis" in kind else per_line)
            elif kind == "axis_direction":
                pairs = (self.named("paths", "east_north"),
                         self.named("paths", "west_south"))
                lines = ["%s = (East, North)" % pairs[0],
                         "%s = (West, South)" % pairs[1], name + " = ("]
                # rows for -size..size when offsets index it, else 0..size-1
                count = 2 * size + 1 if long else size
                steps = [(i if i <= size else i - count) % size
                         for i in range(count)]
                # A row literal costs 1 tick and a name none, so a row the
                # table holds more than once is built once. () is stay, when
                # that exists already or () would be written more than once.
                shared, defs, cells = {}, [], []
                stay = self.named("paths", "stay")
                for d in steps:
                    row = literal([pairs[0]] * d if d <= size // 2
                                  else [pairs[1]] * (size - d))
                    if d == 0 and (0, 0) in paths:
                        cells.append(stay)
                    elif steps.count(d) == 1:
                        cells.append(row)
                    else:
                        if d not in shared:
                            shared[d] = stay if d == 0 else self.named(
                                "paths", "en%d" % d if d <= size // 2
                                else "ws%d" % (size - d))
                            defs.append("%s = %s" % (shared[d], row))
                        cells.append(shared[d])
                ticks = 3 + len(defs) + sum(c.startswith("(") for c in cells)
                lines.pop()                                   # name + " = ("
                if self.share_rows:
                    # the loaders hand out the rows like paths, so the table
                    # only names them and a size builds just the missing ones
                    for pair, word in zip(pairs, ("(East, North)",
                                                  "(West, South)")):
                        paths[("row", word)] = pair
                    paths[("row", "()")] = stay
                    cells = []
                    for d in steps:
                        if d == 0:
                            cells.append(stay)
                            continue
                        row = literal([pairs[0]] * d if d <= size // 2
                                      else [pairs[1]] * (size - d))
                        cells.append(self.named(
                            "paths", "en%d" % d if d <= size // 2
                            else "ws%d" % (size - d)))
                        paths[("row", row)] = cells[-1]
                    lines, ticks = rows(name, cells, ROW), 1
                elif defs:
                    lines.append("# en3 = 3 steps East or North, ws3 = 3 steps "
                                 "West or South")
                    lines += defs + rows(name, cells, ROW)
                else:
                    lines += [name + " = ("] + ["\t%s," % c for c in cells]
                    lines.append(")")
            elif kind == "distance":
                lines = rows(name, ["_" if pair is None else str(distance(*pair))
                                    for pair in period(size)], per_line)
            elif kind == "axis_distance":
                lines = rows(name, [str(distance(d, 0))
                                    for d in range(size)], 16)
            else:  # offset: position + offset -> wrapped position
                lines = rows(name, ["_" if pair is None
                                    else str(pack(*pair, size))
                                    for pair in period(size)], per_line)
            parts.append((kind, lines, ticks))
        return paths, parts

    def alias_lines(self):
        """e, n, w, s for the path literals; naming a direction costs 0."""
        return ["%s = %s" % (self.named("paths", letter), word)
                for letter, word in DIRECTIONS]

    def path_lines(self, items, size):
        """One line per shared path."""
        if items and items[0][0][0] == "row":         # shared @cache rows
            lines = ["%s = %s" % (name, value) for (_, value), name in items]
            if items[0][0][1] == "(East, North)":          # the first loader
                lines.insert(0, "# en3 = 3 steps East or North, ws3 = 3 steps "
                             "West or South")
            return lines
        return ["%s = %s" % (name, self.path_value(pair, size))
                for pair, name in items]

    # ------------------------------------------------------------ routes
    def route(self, r, named=None):
        """(leg definitions, function lines, info) for a precomputed tour.
        named: {directions: name} for paths the block already defines."""
        size, loop = self.sizes[0], r.end == "loop"
        points = r.points
        given = tour_moves(points, size, r.wrap, loop)
        if r.order == "best":
            points = best_order(points, size, r.wrap, loop)
        path = points + points[:1] if loop else points

        legs, defined, body = {}, [], []
        mode = self.tracked_mode

        def record(point):
            """Lines that set the tracked position to a stop."""
            x, y = point
            if mode == "xy":
                return ["%s = %d" % (self.current(mode, "x"), x),
                        "%s = %d" % (self.current(mode, "y"), y)]
            if mode == "tuple":
                return ["%s = (%d, %d)" % (self.current(mode), x, y)]
            return ["%s = %d" % (self.current(mode), pack(x, y, size))]

        ticks = 0
        for a, b in zip(path, path[1:]):
            steps = tuple(leg(a, b, size, r.wrap))
            if not steps:
                raise ExportError("--route %s: the same stop twice in a row"
                                  % r.name)
            if steps in (named or {}):
                legs[steps] = named[steps]
            elif steps not in legs:
                legs[steps] = self.named("paths", "%s_leg%d" % (r.name,
                                                                len(defined) + 1))
                defined.append("%s = %s" % (legs[steps], literal(list(steps))))
            body += ["for direction in %s:" % legs[steps], "\tmove(direction)"]
            ticks += 1
            if r.stop:
                if mode:
                    body += record(b)
                    ticks += mode == "tuple"
                body.append("%s()" % r.stop)    # the call itself is free
        if mode and not r.stop:
            body += record(path[-1])
            ticks += mode == "tuple"
        if mode:
            names = [self.current(mode, a) for a in "xy"] if mode == "xy" \
                else [self.current(mode)]
            body = ["global " + name for name in names] + body

        moves = tour_moves(points, size, r.wrap, loop)
        cost = "%d ticks" % ticks
        if r.stop:
            cost += " plus what %s() does inside" % r.stop
        title = "# %s | route | %d legs | %d moves | %s" % (
            r.name, len(path) - 1, moves, cost)
        notes = ["# Start the drone on (%d, %d); elsewhere the whole route "
                 "shifts." % path[0]]
        for start in range(0, len(path), 8):
            notes.append("#   %s%s" % ("> " if start else "stops: ", " > ".join(
                "(%d, %d)" % p for p in path[start:start + 8])))
        if r.stop:
            first = "%s() runs" % r.stop if r.stop in GAME_NAMES \
                else "Define %s() in your script. It runs" % r.stop
            notes += ["# %s after every leg (not on the first" % first,
                      "# tile before leaving) and must leave the drone on that "
                      "tile."]
        if r.order == "best":
            how = "the shortest order" if len(r.points) <= EXACT_ORDER_LIMIT \
                else "a good order (too many stops to try all)"
            notes.append("# order=best: %d moves, %s; %d as given."
                         % (moves, how, given))
        lines = [title] + notes + ["def %s():" % r.name] + indent(body)
        short = "# %s | route | %d moves | %d ticks%s | start (%d, %d)" % (
            (r.name, moves, ticks, " + %s()" % r.stop if r.stop else "")
            + path[0])
        info = dict(name=r.name, moves=moves, given=given, cost=cost,
                    order=r.order, setup=len(defined),
                    legs=[line.split(" ")[0] for line in defined],
                    title=title, short=short,
                    stop=r.stop)
        return defined, lines, info


def packed_names(items):
    """(tuple expression, assignment target) for the paths in items."""
    names = [name for _, name in items]
    if len(names) == 1:
        return names[0], names[0]
    return "(" + ",".join(names) + ")", ",".join(names)


def short_title(title):
    """A function's title line for compact output: the cost as one range."""
    def span(low, high, extra):
        return "%s-%d" % (low, int(high or low) + int(extra))

    loaded = UNTIL_LOADED.search(title)        # start=m has two costs
    if loaded:
        a, b, c, d, extra = loaded.groups()
        return title[:loaded.start()] + "%s ticks, %s once loaded" % (
            span(a, b, extra), span(c, d, extra))
    return LEFT_OUT.sub(lambda found: span(*found.groups()) + " ticks", title)


def only_titles(lines, titles, keep):
    """Compact output: of all comment lines, the ones in titles stay (in their
    short form) and so do the ones in keep."""
    result = []
    for line in lines:
        text = line.lstrip()
        if not text.startswith("#") or line in keep:
            result.append(line)
        elif text in titles:
            result.append(line[:len(line) - len(text)] + titles[text])
    return result


def located(where, key, action):
    """Run action(); say which recipe line an error came from."""
    try:
        return action()
    except ExportError as error:
        if key in where:
            raise ExportError("%s: %s" % (where[key], error))
        raise


def split_label(label):
    """"home@8" -> ("home", 8); "home" -> ("home", None), for every size."""
    name, at, size = label.partition("@")
    return name, int(size) if at else None


def wrap_offset(delta, size):
    """A part of an (x, y) offset for @m and @cache: kept as written while the
    functions can take it, else the shortest way round the world."""
    if abs(delta) <= size:
        return delta
    return (delta + size // 2) % size - size // 2


def fit_pairs(kind, label, pairs, size):
    """The (x, y) pairs as one world size stores them. A position outside the
    world is an error; offsets always fit."""
    if kind.startswith("offset"):
        if kind.endswith("-xy"):
            return [(wrap_offset(x, size), wrap_offset(y, size))
                    for x, y in pairs]
        return list(pairs)                  # pack_offset() wraps them
    name, own = split_label(label)
    for x, y in pairs:
        if not (0 <= x < size and 0 <= y < size):
            hint = "" if own else "; give that size its own value with " \
                "%s@%d=X,Y" % (name, size)
            raise ExportError("--%s %s: (%d, %d) is outside the %dx%d world%s"
                              % (kind, label, x, y, size, size, hint))
    return list(pairs)


def pair_name(pair):
    """xy3_10 for (3, 10); xym1_0 for (-1, 0)."""
    return "xy" + "_".join("m%d" % -v if v < 0 else str(v) for v in pair)


def data_lines(kind, name, pairs, fitted, size, shared=None):
    """One constant or list of constants: packed numbers for @nextgen, or
    (x, y) tuples for @m and @cache (kinds ending in -xy). pairs: as written,
    fitted: from fit_pairs(). shared: (x, y) -> the name that already holds
    that tuple."""
    offset, xy = kind.startswith("offset"), kind.endswith("-xy")
    values, notes = [], []
    for (a, b), (x, y) in zip(pairs, fitted):
        if not xy:
            values.append(str(pack_offset(x, y, size) if offset
                              else pack(x, y, size)))
        elif (shared or {}).get((x, y), name) != name:
            values.append(shared[(x, y)])
        else:
            values.append("(%d,%d)" % (x, y))
        notes.append("(%d, %d)" % (a, b))
    what = "offset" if offset else "position"
    if "-list" not in kind:
        return ["%s = %s  # %s %s" % (name, values[0], what, notes[0])]
    plural = "" if len(values) == 1 else "s"
    # an (x, y) list already shows its coordinates, unless an offset wrapped
    spell = not xy or values != ["(%d,%d)" % pair for pair in pairs]
    lines = ["# %s: %d %s%s in order%s" % (name, len(values), what, plural,
                                           ":" if spell else "")]
    if spell:
        lines += ["#    " + " ".join(notes[start:start + NOTES_PER_LINE])
                  for start in range(0, len(notes), NOTES_PER_LINE)]
    if len(values) <= ROW:
        return lines + ["%s = %s" % (name, literal(values))]
    return lines + rows(name, values, ROW)


class Constants:
    """The constants of a block. A name has one value for every size, or one
    per size (NAME@SIZE). Lines that are the same for all sizes go at the top
    of the block; the others are set by request_ws_update()."""

    def __init__(self, entries, sizes, block, problem):
        """entries: (kind, label, pairs), in the order they are written."""
        self.sizes, self.notes, self.groups = sizes, [], {}
        for kind, label, pairs in entries:
            name, size = split_label(label)
            group = self.groups.setdefault(name, (kind, {}))
            if group[0] != kind or size in group[1]:
                problem("%s: that name is used twice; pick another one" % label,
                        label)
                continue
            if size is not None and size not in sizes:
                self.notes.append("%s: the block has no world size %d, so that "
                                  "value is left out" % (label, size))
            group[1][size] = (label, pairs)

        # fitted[name][size] = (pairs as written, as stored), None: no value
        self.fitted, self.varying = {}, set()
        for name, (kind, values) in self.groups.items():
            found, missing = {}, []
            for size in sizes:
                label, pairs = values.get(size) or values.get(None) \
                    or (None, None)
                if label is None:
                    found[size] = None
                    missing.append(str(size))
                    continue
                try:
                    found[size] = (pairs, fit_pairs(kind, label, pairs, size))
                except ExportError as error:
                    problem(str(error), label)
                    found = None
                    break
            if found is None:
                continue
            if missing:
                self.notes.append("%s: no value for world size %s; it is None "
                                  "there" % (name, ", ".join(missing)))
            self.fitted[name] = found
            written = [self.lines(name, size) for size in sizes]
            if any(lines != written[0] for lines in written):
                self.varying.add(name)

        # An (x, y) tuple written more than once, among the values that are
        # the same for every size, is built once and reused by name
        uses, owner = {}, {}
        for name, kind, pairs in self.fixed():
            if kind.endswith("-xy"):
                for pair in pairs:
                    uses[pair] = uses.get(pair, 0) + 1
                if "-list" not in kind:
                    owner.setdefault(pairs[0], name)
        self.shared = {pair: owner.get(pair)
                       or block.named("paths", pair_name(pair))
                       for pair, count in uses.items() if count > 1}
        self.own = [(label, pair) for pair, label in self.shared.items()
                    if pair not in owner]

    def fixed(self):
        """(name, kind, stored pairs) of the values all sizes share."""
        for name, found in self.fitted.items():
            if name not in self.varying and found[self.sizes[0]]:
                yield name, self.groups[name][0], found[self.sizes[0]][1]

    def lines(self, name, size, shared=None):
        found = self.fitted[name][size]
        if found is None:
            return ["%s = None  # no value for this world size" % name]
        return data_lines(self.groups[name][0], name, found[0], found[1], size,
                          shared)

    def tuples(self, name, kind, pairs, shared):
        """Ticks to run the lines of one value: 1 per tuple they build."""
        ticks = int("-list" in kind)
        if kind.endswith("-xy"):
            ticks += sum(shared.get(pair, name) == name for pair in pairs)
        return ticks

    def top(self):
        """(lines, ticks) for the top of the block."""
        lines = ["%s = (%d,%d)" % ((label,) + pair) for label, pair in self.own]
        ticks = len(self.own)          # building a tuple costs 1, a number 0
        for name, found in self.fitted.items():
            if name in self.varying:
                continue
            lines += self.lines(name, self.sizes[0], self.shared)
            found = found[self.sizes[0]]
            if found:
                ticks += self.tuples(name, self.groups[name][0], found[1],
                                     self.shared)
        return lines, ticks

    def per_size_names(self):
        """The constants request_ws_update() has to set."""
        return [name for name in self.fitted if name in self.varying]

    def branches(self):
        """(lines of request_ws_update(), comment lines, ticks) that set the
        values which depend on the world size."""
        names = self.per_size_names()
        if not names:
            return [], set(), 0
        lines, comments, most = [], set(), 0
        for index, size in enumerate(self.sizes):
            if index == 0:
                lines.append("if new_ws == %d:" % size)
            elif index < len(self.sizes) - 1:
                lines.append("elif new_ws == %d:" % size)
            else:
                lines.append("else:  # %d" % size)
            body, ticks = [], 0
            for name in names:
                body += self.lines(name, size)
                found = self.fitted[name][size]
                if found:
                    ticks += self.tuples(name, self.groups[name][0], found[1],
                                         {})
            comments.update(l for l in body if l.startswith("#"))
            lines += indent(body)
            most = max(most, ticks)
        return lines, comments, most + 2 * (len(self.sizes) - 1)


def build(features, sizes, load="now", chunk=32, underscore=(), consts=(),
          offsets=(), ops_text="", command="", routes=(), info=None, data=(),
          where=None, compact=False):
    """Return the block as text. Pass a dict as info to get the figures.
    data: (kind, name, pairs) for lists and xy constants. where: name ->
    recipe line, for error messages. compact: keep only the title comments."""
    where = where or {}
    titles, keep = {}, set()      # comment lines that compact output keeps
    block = Block(sizes, underscore, features)
    helper, single = block.helper, block.single
    assign_names(features)

    # ---- checks that involve the whole block: find them all, then stop
    problems = []

    def problem(message, key=None):
        problems.append("%s: %s" % (where[key], message) if key in where
                        else message)

    def checked(key, action):
        try:
            return action()
        except ExportError as error:
            problem(str(error), key)

    modes = sorted({f.input for f in features if f.tracked})
    if len(modes) > 1:
        problem("all current=tracked features must use the same input (found "
                "%s)" % ", ".join(modes))
    defined, assigned = set(), set()
    if ops_text:
        try:
            tree = ast.parse(ops_text)
        except SyntaxError as error:
            raise ExportError("--ops file: %s" % error)
        defined = {node.name for node in tree.body
                   if isinstance(node, ast.FunctionDef)}
        assigned = {target.id for node in tree.body
                    if isinstance(node, ast.Assign) for target in node.targets
                    if isinstance(target, ast.Name)}
    for f in features:
        if f.op not in ("none", "hook") and f.op not in defined:
            problem("%s: op=%s needs a function of that name in --ops"
                    % (f.alias, f.op), f.source)
    if not single and (load in ("parallel", "chunked", "drone")
                       or any(f.start for f in features)):
        problem("parallel/chunked/drone loading and start=m work with one "
                "world size only")
    if routes and not single:
        problem("a route is computed for one world size; give one -w")
    usable = []                                 # routes that can be computed
    for r in routes:
        outside = [(x, y) for x, y in r.points
                   if not (0 <= x < sizes[0] and 0 <= y < sizes[0])]
        for x, y in outside:
            problem("--route %s: stop %d,%d is outside the world"
                    % (r.name, x, y), r.name)
        if r.stop and (keyword.iskeyword(r.stop) or r.stop == "direction"):
            problem("--route %s: stop can't be %s" % (r.name, r.stop), r.name)
        if single and not outside:
            usable.append(r)

    # ---- functions, and the tables they need
    functions, upgrades, kinds, costs = [], [], set(), []
    immediate = load in ("now", "parallel")
    for f in features:
        title, notes, code, tables = block.emit(f, f.gen)
        costs.append((f.alias, title.split(" | ")[-1]))
        if f.start and not tables:
            problem("%s: start=m needs a feature that uses tables" % f.alias,
                    f.source)
        if f.start and tables and not immediate:
            upgrades.append((f.alias, [title] + notes + code))
            later = title.split(" | ")[-1].split(" (")[0]
            # keep the later notes: their limits are the stricter ones
            title, _, code, _ = block.emit(f, "m")
            head, cost = title.rsplit(" | ", 1)
            now, _, rest = cost.partition(" (")
            title = "%s | %s, %s once loaded%s" % (
                head.replace("| m |", "| m, later %s |" % f.gen), now, later,
                " (" + rest if rest else "")
        kinds |= tables
        titles[title] = short_title(title)
        for alias, body in upgrades:
            titles[body[0]] = short_title(body[0])
        functions += [title] + notes + code + [""]
    if load != "now" and not kinds:
        problem("there are no tables to load, so drop --load")

    common = block.shared_paths(kinds, sizes)
    per_size = {size: block.table_parts(kinds, size, common)
                for size in sizes} if kinds else {}
    paths, parts, items = {}, [], []
    if single and kinds:
        paths, parts = per_size[sizes[0]]
        items = list(paths.items())
    walks = any(kind in PATH_TABLES for kind in kinds)    # path literals exist
    filler = [FILLER_NOTE, "_ = None"] \
        if any(kind in PACKED_TABLES for kind in kinds) else []
    # With these modes every path is a variable once the block has run, so a
    # route leg that equals one needs no definition of its own
    named = {}
    if immediate:
        named = {tuple(leg((0, 0), pair, sizes[0], True)): name
                 for pair, name in items}

    route_legs, route_lines, route_info = [], [], []
    for r in usable:
        computed = checked(r.name, lambda: block.route(r, named))
        if not computed:
            continue
        legs, lines, facts = computed
        route_legs += legs
        route_lines += lines + [""]
        route_info.append(facts)
        titles[facts["title"]] = facts["short"]

    out, load_ticks, how, chunks = [], 0, [], []
    names = [block.table(k) for k in TABLE_ORDER if k in kinds]

    # ---- constants
    as_packed = [c[0] for c in consts] + [o[0] for o in offsets] \
        + [name for kind, name, _ in data if not kind.endswith("-xy")]
    if as_packed and not any(f.gen == "nextgen" for f in features):
        checked(as_packed[0], lambda: refuse_packed(as_packed[0]))
    entries = [("const", label, [(x, y)]) for label, x, y in consts] \
        + [("offset", label, [(x, y)]) for label, x, y in offsets] + list(data)
    constants = Constants(entries, sizes, block, problem)
    lines, data_ticks = constants.top()
    keep.update(line for line in lines if line.startswith("#"))
    out += lines
    if out:
        out.append("")

    # ---- tracked position
    mode = block.tracked_mode
    if mode:
        written = [block.current(mode, a) for a in "xy"] if mode == "xy" \
            else [block.current(mode)]
        out.append("# Reads the drone's position into the tracked position.")
        out.append("# Call it after anything else moves the drone.")
        out.append("def sync_position():")
        out += indent(["global " + name for name in written])
        out += indent(block.read_current(mode))
        # with several sizes the packed form needs the stride, set later
        if single or (load == "call" and mode != "packed"):
            out += ["sync_position()", ""]
        else:       # request_ws_update() reads it below; a number costs 0 ticks
            out += ["%s = 0" % name for name in written] + [""]

    # ---- operation hook and the user's own functions
    if any(f.op == "hook" for f in features):
        out += ["# Runs after every step. An enable_* function replaces it with",
                "# `global operation` followed by `def operation():`",
                "def enable_no_operation():",
                "\tglobal operation",
                "\tdef operation():",
                "\t\treturn",
                "enable_no_operation()", ""]
    if ops_text:
        keep.add(ops_text.rstrip())       # your own code stays as it is
        out += ["# ---- copied from your --ops file ----",
                ops_text.rstrip(), "# ---- end of the --ops file ----", ""]
    out += functions
    if routes:
        out += ["# ---- routes ----"] + route_legs + [""] * bool(route_legs) \
            + route_lines

    # ---- what happens once the tables exist
    def finish(loading_functions):
        lines = []
        for alias, body in upgrades:
            lines += ["global " + alias] + body
        for name in loading_functions:
            lines += ["global " + name, "def %s():" % name, "\treturn True"]
        return lines + ["return True"]

    declare = ["global " + name for name in names]
    aliases = block.alias_lines() if walks else []
    table_code = [line for _, lines, _ in parts for line in lines]
    table_ticks = sum(cost for _, _, cost in parts)
    build_ticks = len(items) + table_ticks

    # Names the block makes itself must not be reused for anything else
    built = {name for found, _ in per_size.values() for name in found.values()}
    built |= {block.named("paths", letter) for letter, _ in DIRECTIONS}
    for facts in route_info:
        built |= set(facts["legs"])
    built |= {label for label, _ in constants.own}
    if filler or (not single and kinds):
        built.add("_")                        # fills the gaps in tuples
    if "axis_direction" in kinds:
        built |= {block.named("paths", n) for n in
                  ["east_north", "west_south", "stay"]
                  + ["%s%d" % (p, d) for p in ("en", "ws")
                     for d in range(1, max(sizes) // 2 + 1)]}
    labelled = [(name, constants.groups[name][1]) for name in constants.groups]
    labelled = [(name, next(iter(values.values()))[0])
                for name, values in labelled] \
        + [(f.alias, f.source) for f in features] \
        + [(r.name, r.name) for r in routes]
    mine = [name for name, _ in labelled]
    for name, key in labelled:
        why = name_problem(name, block)
        if why:
            problem(why, key)
    keys = dict(labelled)
    for name in sorted(set(mine)):
        if mine.count(name) > 1:
            problem("%s: that name is used twice; pick another one (as=NAME "
                    "renames a function)" % name, keys[name])
        elif name in names:
            problem("%s is the name of a table in the block" % name, keys[name])
        elif name in defined | assigned:
            problem("%s is also defined in the --ops file" % name, keys[name])
    for name in sorted(defined | assigned):
        # an --ops file may well define `operation` itself
        if name not in ("operation", "enable_no_operation"):
            why = name_problem(name, block)
            if why:
                problem("--ops file: " + why)
    for name in sorted(set(mine) | defined | assigned):
        if name in built:
            problem("%s: the block uses that name itself; rename yours or add "
                    "--underscore paths" % name, keys.get(name))
    if problems:
        raise ExportError("\n".join(problems))

    if not single and kinds:
        # A bigger world contains every path of a smaller one, so each size
        # only builds the paths the smaller sizes don't have.
        if walks and not block.share_rows:
            out += ["# Directions the paths are made of."] + block.alias_lines()
            out.append("")
        seen, tiers, loaders, path_ticks, table_ticks = set(), [], [], 0, []
        previous = None
        for size in sizes:
            paths, parts = per_size[size]
            new = [(pair, name) for pair, name in paths.items()
                   if name not in seen]
            body = []
            if block.share_rows:      # @cache alone: the loaders hand rows on
                if new:
                    value, target = packed_names(new)
                    name = helper("load_rows%d" % size)
                    cache = helper("rows_world%d" % size)
                    # new rows are made of the pairs the smallest size built
                    define = ["global " + cache] + tiers[:1] \
                        + block.path_lines(new, size)
                    define += ["%s = %s" % (cache, value), "global " + name,
                               "def %s():" % name, "\treturn " + cache,
                               "return " + cache]
                    out += ["def %s():" % name] + indent(define) + [""]
                    tiers.append("%s = %s()" % (target, name))
                    path_ticks += len(new) + (len(new) > 1) + 1
                body = list(tiers)
            else:       # paths are globals; a size builds on the one below
                if previous and seen:
                    body += ["if not %d in %s:" % (previous[0],
                                                   helper("loaded")),
                             "\t%s[%d] = %s()" % (helper("loaded"),
                                                  previous[0], previous[1])]
                    path_ticks += CHAIN_TICKS
                body += ["global " + name for _, name in new]
                body += block.path_lines(new, size)
                path_ticks += len(new)
            seen.update(name for _, name in new)
            ticks = 0
            for _, lines, cost in parts:
                body += lines
                ticks += cost
            body.append("return " + ", ".join(names))
            table_ticks.append(ticks + (len(names) > 1))
            name = helper("load_world%d" % size)
            out += ["def %s():" % name] + indent(body) + [""]
            loaders.append((size, name))
            previous = (size, name)
        # the largest size builds every smaller one first, unless rows are
        # handed on, where only its own tables are built
        load_ticks = path_ticks + (max(table_ticks) if block.share_rows
                                   else sum(table_ticks))
        # a tuple costs 1 tick to build, a dictionary 1 more per size
        slots = ["_"] * (max(sizes) + 1)
        for size, name in loaders:
            slots[size] = name
        out += ["# Loaders by world size; _ fills the slots nothing reads.",
                "_ = None"]
        out += rows(helper("loaders"), slots, ROW)
        out += ["%s = {}" % helper("loaded"), ""]

    if not single:
        # the size is published only if something reads it
        code = "\n".join(
            line for line in functions + route_legs + route_lines
            + (ops_text or "").split("\n")
            if not line.lstrip().startswith("#"))
        used = [name for name in (block.ws, block.half)
                if re.search(r"\b%s\b" % re.escape(name), code)]
        nextgen = any(f.gen == "nextgen" for f in features)
        if nextgen:         # your own code packs positions with it too
            used.append(block.stride)
        body = ["global " + name for name in used] + declare
        body += ["global " + name for name in constants.per_size_names()]
        if kinds:
            body += ["if not new_ws in %s:" % helper("loaded"),
                     "\t%s[new_ws] = %s[new_ws]()"
                     % (helper("loaded"), helper("loaders")),
                     "%s = %s[new_ws]" % (", ".join(names), helper("loaded"))]
        if block.ws in used:
            body.append("%s = new_ws" % block.ws)
        if block.half in used:
            body.append("%s = new_ws // 2" % block.half)
        if nextgen:
            body.append("%s = 2 * new_ws + 1" % block.stride)
        lines, comments, ticks = constants.branches()
        body += lines
        keep.update("\t" + line for line in comments)
        data_ticks += ticks
        if mode:            # a new world size puts the drone back on (0, 0)
            body.append("sync_position()")
        body = body or ["return"]
        out += ["# Sets up the tables for a world size; each is built once.",
                "def request_ws_update(new_ws=get_world_size()):"] + indent(body)
        if load == "call":
            how = ["Call request_ws_update() before using any function,",
                   "and again after every world size change."]
        else:
            out.append("request_ws_update()")
            how = ["Call request_ws_update() again after a world size change."]

    elif kinds and load == "now":
        out += [TABLES_TITLE] + filler + aliases + block.path_lines(items,
                                                                    sizes[0])
        out += table_code
        load_ticks = build_ticks

    elif kinds and load == "parallel" and len(items) <= SPAWN_TICKS + 10:
        out += [TABLES_TITLE] + filler + aliases + block.path_lines(items,
                                                                    sizes[0])
        out += table_code
        load_ticks = build_ticks
        how = ["Too few paths for a helper drone to pay off, so they are",
               "built directly."]

    elif kinds and load == "parallel":
        theirs, ours = items[:len(items) // 2], items[len(items) // 2:]
        name, job = helper("load_half"), helper("load_job")
        half = helper("half_paths")
        value, target = packed_names(theirs)
        body = aliases + block.path_lines(theirs, sizes[0]) \
            + ["return " + value]
        out += ["# Built by the helper drone."]
        out += ["def %s():" % name] + indent(body) + [""]
        out += [TABLES_TITLE] + filler
        out += ["%s = spawn_drone(%s)" % (job, name)]
        out += aliases + block.path_lines(ours, sizes[0])
        out += ["if %s == None:" % job,
                "\t%s = %s()" % (half, name),
                "else:",
                "\t%s = wait_for(%s)" % (half, job),
                "%s = %s" % (target, half)]
        out += table_code
        load_ticks = SPAWN_TICKS + len(ours) + table_ticks + 3
        how = ["Uses one free drone while loading. Without one, building takes",
               "about %d ticks." % (build_ticks + 3)]

    elif kinds and load == "call":
        body = declare + aliases + block.path_lines(items, sizes[0]) \
            + table_code
        body += finish(["load_tables"])
        out += filler + ["# Builds every table. Returns True.",
                "def load_tables():"] + indent(body)
        load_ticks = build_ticks + len(upgrades) + 1
        how = ["Call load_tables() before using a table function."]

    elif kinds and load == "drone":
        body = aliases + block.path_lines(items, sizes[0]) + table_code
        body.append("return " + ", ".join(names))
        load_ticks = build_ticks + (len(names) > 1)
        name = helper("load_world%d" % sizes[0])
        job, install = helper("load_job"), helper("install_tables")
        out += filler + ["def %s():" % name] + indent(body)
        body = declare + ["%s = tables" % ", ".join(names)]
        body += finish(["load_step", "load_tables"])
        out += ["", "def %s(tables):" % install] + indent(body)
        out += ["", "%s = None" % job, "",
                "# Starts a helper drone, later collects its tables.",
                "def load_step():",
                "\tglobal " + job,
                "\tif %s == None:" % job,
                "\t\t%s = spawn_drone(%s)" % (job, name),
                "\telif has_finished(%s):" % job,
                "\t\treturn %s(wait_for(%s))" % (install, job),
                "\treturn False", "",
                "# Waits for the helper, or builds here if there is none.",
                "def load_tables():",
                "\tif %s == None:" % job,
                "\t\treturn %s(%s())" % (install, name),
                "\treturn %s(wait_for(%s))" % (install, job)]
        how = ["Call load_step() now and then; it returns True when done.",
               "It needs a free drone. load_tables() finishes at once."]
        if load_ticks > DRONE_TICKS:
            how.append("The main drone pays about %d of those ticks."
                       % (DRONE_TICKS + len(upgrades)))

    elif kinds:  # chunked
        out += filler
        for start in range(0, len(items), chunk):
            piece = items[start:start + chunk]
            name = helper("load_chunk%d" % len(chunks))
            body = ["global " + path for _, path in piece]
            body += aliases + block.path_lines(piece, sizes[0])
            out += ["def %s():" % name] + indent(body) + [""]
            chunks.append(name)
        name = helper("load_finish")
        # tables with paths written in them need the direction names too
        inline = any(kind in ("direction", "x_axis_direction",
                              "y_axis_direction") for kind in kinds)
        body = declare + (aliases if inline else []) + table_code \
            + finish(["load_step", "load_tables"])
        out += ["def %s():" % name] + indent(body) + [""]
        chunks.append(name)
        # each load_step() spends about 4 ticks besides building
        load_ticks = build_ticks + len(upgrades) + 2 + 4 * len(chunks)
        index, steps = helper("chunk_index"), helper("chunks")
        out += rows(steps, chunks, 8)
        out += ["%s = 0" % index, "",
                "# Builds one piece of the tables.",
                "def load_step():",
                "\tglobal " + index,
                "\t%s[%s]()" % (steps, index),
                "\t%s += 1" % index,
                "\treturn %s == %d" % (index, len(chunks)), "",
                "def load_tables():",
                "\twhile not load_step():",
                "\t\tcontinue",
                "\treturn True"]
        how = ["Call load_step() in waiting time; it returns True when done",
               "(%d steps). load_tables() finishes at once." % len(chunks)]

    if immediate and any(f.start for f in features):
        how.append("start=m has no effect here: the tables load at once.")

    any_size = not routes and all(f.name.startswith("bounded")
                                  for f in features)
    header = ["# " + "=" * 68,
              "# Movement utilities (generated: change the command, not this file)",
              "# World size: any" if any_size
              else "# World size: %s only" % ", ".join(map(str, sizes))]
    nextgen = any(f.gen == "nextgen" for f in features)
    if nextgen:
        s = block.stride
        if single:
            header.append("# A position is x*%s + y  (x = p // %s, y = p %% %s)."
                          % (s, s, s))
        else:
            header += ["# A position is x*%s + y, where %s = 2 * world size + 1"
                       % (s, s), "# (request_ws_update() sets it)."]
        header.append("# A game (x, y), such as get_companion()'s, packs as "
                      "x * %s + y." % s)
        if offsets or any(kind == "offset-list" for kind, _, _ in data) \
                or any(f.relative for f in features if f.gen == "nextgen"):
            header.append("# An offset is dx*%s + dy, east and north positive."
                          % s)
            header.append("# Offset constants store dx and dy as -%s..0: East 3 "
                          "is dx = %s."
                          % ((sizes[0] - 1, 3 - sizes[0]) if single
                             else ("(size-1)", "3 - size")))
    header.append("# Ticks in the comments are per call, not counting move().")
    if any(f.op != "none" for f in features):
        header.append("# Each step also calls your operation: it costs what the "
                      "operation does.")
    if load_ticks:
        header.append("# Building the tables takes about %d ticks%s."
                      % (load_ticks, "" if single else " for the largest size"))
    header += ["# " + line for line in how]
    if upgrades:
        header.append("# Until the tables are loaded these work like m: "
                      + ", ".join(alias for alias, _ in upgrades))
    if kinds:
        header.append("# Load the tables before spawn_drone(): a new drone gets "
                      "a copy of them.")
    if mode:
        header.append("# A new drone starts where its parent is, so a synced "
                      "tracked position stays right.")
    wrapping = any(r.wrap for r in routes) or any(
        f.is_move and not f.name.startswith("bounded") for f in features)
    if wrapping:
        header.append("# Shortest-way moves cross the world edges: not for the "
                      "dinosaur hat or mazes.")
    if mode:
        header.append("# A failed move, set_world_size(), or a move made by "
                      "other code, leaves")
        header.append("# the tracked position wrong: call %s."
                      % ("sync_position()" if single else
                         "sync_position() (request_ws_update()\n# does it too)"))
    if command:
        header.append("# Command: " + command)
    header += ["# " + "=" * 68, ""]
    warnings = []
    if compact:
        # what a full header warns about goes to the terminal instead
        warnings = [" ".join(how)] if how else []
        if upgrades:
            warnings.append("Until the tables are loaded these work like m: "
                            + ", ".join(alias for alias, _ in upgrades))
        if kinds:
            warnings.append("Load the tables before spawn_drone().")
        if wrapping:
            warnings.append("Shortest-way moves cross the world edges: not for "
                            "the dinosaur hat or mazes.")
        if mode:
            warnings.append("A failed move, set_world_size(), or a move made "
                            "by other code, leaves the tracked position wrong: "
                            "call sync_position()%s."
                            % ("" if single else
                               " (request_ws_update() does it too)"))
        warnings += ["%s(): %s runs after every leg and must leave the drone "
                     "on that tile."
                     % (r["name"], "%s()" % r["stop"] if r["stop"] in GAME_NAMES
                        else "define %s(); it" % r["stop"])
                     for r in route_info if r["stop"]]
        world = "any" if any_size else ", ".join(map(str, sizes))
        header = ([header[0], "# Movement utilities | World size: " + world]
                  + (["# Command: " + command] if command else [])
                  + header[-2:])
        out = only_titles(out, titles, keep)
    warnings += constants.notes
    warnings += ["%s hides the game's %s; rename it if your script uses that."
                 % (name, name) for name in mine if name in GAME_NAMES]
    text = "\n".join(header + out).rstrip() + "\n"
    if info is not None:
        own = data_ticks + sum(r["setup"] for r in route_info)
        main = None                       # main drone's share, --load drone
        if load == "drone" and kinds:
            # the helper's 200 ticks are paid even when the tables are small
            main = DRONE_TICKS + len(upgrades) + own
        info.update(warnings=warnings, ticks=load_ticks + own, main_ticks=main,
                    # running a def statement costs 1 tick
                    defs=sum(line.startswith("def ")
                             for line in text.split("\n")),
                    steps=len(chunks) if load == "chunked" and kinds else 0,
                    functions=costs, routes=route_info,
                    nodes=count_nodes(text), wrapping=wrapping)
    return text


# ---------------------------------------------------------------- suggestions
def report_lines(info):
    """Code size, setup ticks and ticks per call, for the terminal."""
    nodes = info["nodes"]
    lines = ["size    {:,} of {:,} code nodes ({}%), before your own code".format(
        nodes, NODE_LIMIT, round(nodes * 100 / NODE_LIMIT))]
    if nodes > NODE_LIMIT:
        lines.append("WARNING: this block alone is over the leaderboard limit; "
                     "a leaderboard run will refuse it")
    main, steps = info["main_ticks"], info["steps"]
    if main is not None and main < info["ticks"]:
        setup = ("about {:,} ticks on the main drone while a helper builds "
                 "({:,} in all)".format(main, info["ticks"]))
    elif main is not None:
        setup = ("about {:,} ticks on the main drone with --load drone, more "
                 "than the {:,} of --load now".format(main, info["ticks"]))
    else:
        setup = "about {:,} ticks".format(info["ticks"])
        if steps:
            setup += ", spread over %d load_step() calls" % steps
    if info["defs"]:
        setup += "; plus {:,} for the block's definitions".format(info["defs"])
    lines.append("setup   " + setup)
    label = "call    "
    for name, cost in info["functions"]:
        lines.append("%s%s %s" % (label, name, cost))
        label = " " * len(label)
    for r in info["routes"]:
        given = " (%d as given)" % r["given"] if r["order"] == "best" else ""
        lines.append("route   %s: %d moves%s, %s"
                     % (r["name"], r["moves"], given, r["cost"]))
    return lines


# ---------------------------------------------------------------- suggestions
def advise(features, sizes, options):
    """Better settings for what was asked for, as short sentences. The ticks
    come from generating the alternative."""
    load = options["load"]
    block = Block(sizes, options["underscore"], features)
    hints = []

    def cost(f, **changes):
        g = replace(f, **changes)
        return block.function(g, g.gen)[3]

    def ticks_to_build(chosen, how):
        figures = {}
        build([replace(f) for f in chosen], sizes, how, options["chunk"],
              options["underscore"], ops_text=options["ops_text"], info=figures)
        return figures["ticks"] if how != "drone" else figures["main_ticks"]

    for f in features:
        offered = FEATURES[f.name]
        best = next(iter(offered))
        if f.gen == best or any(g.name == f.name and g.gen == best
                                for g in features):
            continue
        inputs, trackable = offered[best]
        current = f.current if inputs[0] in trackable else "optional"
        now = cost(f)
        then = cost(f, gen=best, input=inputs[0], current=current)
        if then < now:
            needs = "packed positions x*(2*size+1) + y and more table setup" \
                if best == "nextgen" else "a small table"
            hints.append("%s: @%s costs %d ticks per call instead of %d (it "
                         "needs %s)." % (f.alias, best, then, now, needs))

    left_out = [f.alias for f in features
                if block.function(f, f.gen)[4] >= 4]
    if left_out:
        hints.append("%s: leaving `current` out costs 4 extra ticks a call; pass "
                     "it, or make every mover in the block current=tracked."
                     % ", ".join(left_out))

    movers = [f for f in features if f.gen == "nextgen" and f.table != "split"
              and f.name in ("move_to", "move_by_offset")]
    if movers and load == "now" and len(sizes) == 1:
        now = ticks_to_build(features, "now")
        if now > 300:
            main = ticks_to_build(features, "drone")
            if main < now - 100:
                hints.append("If a drone is free and your script has other "
                             "work to do first, --load drone costs the main "
                             "drone about %d setup ticks instead of %d. "
                             "(Single-drone boards have none to spare.)"
                             % (main, now))
            helper = ticks_to_build(features, "parallel")
            if helper < now - 100:
                hints.append("Setup is about %d ticks. --load parallel takes "
                             "about %d if a drone is free." % (now, helper))
            split = [replace(f, table="split") if f in movers else f
                     for f in features]
            cheap = ticks_to_build(split, "now")
            extra = max(cost(f, table="split") - cost(f) for f in movers)
            if cheap < now - 100 and extra > 0:
                hints.append("Setup is about %d ticks. table=split takes about "
                             "%d and costs %d more ticks per call, so it wins "
                             "below about %d calls."
                             % (now, cheap, extra, (now - cheap) // extra))

    full = [f.alias for f in movers]
    for f in features:
        if f.table == "split" and full:
            hints.append("%s: table=split saves no setup here, because %s "
                         "already builds the full table." % (f.alias, full[0]))

    immediate = load in ("now", "parallel")
    started = [f.alias for f in features if f.start]
    if started and immediate:
        hints.append("%s: start=m does nothing with --load %s. Use --load "
                     "chunked, drone or call to move before the tables exist."
                     % (", ".join(started), load))
    if not immediate and not started and len(sizes) == 1:
        waiting = [f.alias for f in features
                   if f.gen != "m" and f.name in ("move_to", "move_by_offset")]
        if waiting:
            hints.append("%s: add :start=m to use it before the tables are "
                         "loaded." % ", ".join(waiting))
    return hints


# ---------------------------------------------------------------- command line
def check_label(label, flag):
    """NAME, or NAME@SIZE for the value of one world size."""
    name, at, size = label.partition("@")
    if not name.isidentifier():
        raise ExportError("%s: %r is not a valid name" % (flag, name))
    if at and not (size.isdigit() and 3 <= int(size) <= 32):
        raise ExportError("%s %s: after @ comes a world size, 3 to 32"
                          % (flag, label))


def constant(text, flag):
    name, _, pair = text.partition("=")
    try:
        x, y = [int(part) for part in pair.split(",")]
    except ValueError:
        raise ExportError("%s wants NAME=X,Y, not %r" % (flag, text))
    check_label(name, flag)
    return name, x, y


def constant_list(text, flag):
    name, _, rest = text.partition("=")
    pairs = []
    for item in [part.strip() for part in rest.split(":") if part.strip()]:
        try:
            pairs.append(constant("%s=%s" % (name, item), flag)[1:])
        except ExportError:
            check_label(name, flag)
            raise ExportError("%s %s: an entry is X,Y, not %r"
                              % (flag, name, item))
    if not pairs:
        raise ExportError("%s wants NAME=X,Y:X,Y..., not %r" % (flag, text))
    return name, pairs


def refuse_packed(name):
    raise ExportError("%s: packed numbers are only for @nextgen functions; for "
                      "@m and @cache use --const-xy, --offset-xy or an [... xy] "
                      "section" % name)


def option_problem(words):
    """What is wrong with an option line of a recipe, or None."""
    known = arguments()._option_string_actions
    flag, equals, value = words[0].partition("=")
    if flag not in known:
        return "unknown option %s" % flag
    action = known[flag]
    if action.nargs == 0:
        return None
    if not equals:
        if len(words) < 2:
            return "%s wants a value" % flag
        value = words[1]
    if action.choices and value not in action.choices:
        return "%s must be one of %s" % (flag, ", ".join(action.choices))
    return None


def recipe_option(line, folder):
    """(key, words) for a line of [options]; words is what it stands for on
    the command line."""
    key, equals, value = [part.strip()
                          for part in line.split("#", 1)[0].partition("=")]
    if key not in RECIPE_OPTIONS:
        raise ExportError("unknown option %r (there are: %s)"
                          % (key, ", ".join(RECIPE_OPTIONS)))
    if not equals or not value:
        raise ExportError("expected %s = VALUE" % key)
    flag = RECIPE_OPTIONS[key][0]
    if key == "hints":
        if value not in ("yes", "no"):
            raise ExportError("hints must be yes or no")
        return key, [] if value == "yes" else [flag]
    if key in ("ops", "out"):
        value = str(folder / value)
    elif key in ("world", "underscore"):
        value = "".join(value.split())
    if key == "chunk" and not (value.isdigit() and int(value) > 0):
        raise ExportError("chunk must be 1 or more")
    wrong = option_problem([flag, value])
    if wrong:
        raise ExportError(wrong)
    return key, [flag, value]


def recipe_words(path, where, problems, defaults):
    """The arguments a recipe file stands for. Feature lines and --option
    lines, then optional sections: [options] [features] [const] [offset]
    [const-list] [offset-list] (add " xy" for (x, y) tuples; " packed" may be
    written) and [route NAME]. Bad lines are added to problems, and what
    [options] sets to defaults."""
    words, entries, section, current = [], [], None, None
    text = Path(path).read_text(encoding="utf-8-sig")
    for number, line in enumerate(text.splitlines(), 1):
        here = "%s line %d" % (Path(path).name, number)

        def bad(message):
            problems.append("%s: %s" % (here, message))

        def split():
            try:
                return shlex.split(line, comments=True)
            except ValueError as error:
                bad(str(error).lower())
                return []

        # tidy each X,Y pair; a comma after a complete pair only separates
        bare = re.sub(r"(-?\d+)\s*,\s*(-?\d+)(\s*,)?", r"\1,\2 ",
                      line.split("#", 1)[0]).strip()
        if not bare:
            continue
        if bare.startswith("["):
            title = bare[1:-1].split() if bare.endswith("]") else []
            current = None
            if title == ["options"]:
                section = "options"
            elif title == ["features"]:
                section = None
            elif len(title) == 2 and title[0] == "route":
                section = "route"
                current = ["--route", title[1], [], here]
                entries.append(current)
            elif " ".join(title) in DATA_SECTIONS:
                section = "-".join(title)
            elif title[1:] == ["packed"] and title[0] in DATA_SECTIONS:
                section = title[0]        # packed is what an untagged one means
            else:
                bad("unknown section %s" % bare)
                section = "skipped"       # its lines would only repeat that
        elif re.match(r"--?[A-Za-z]", bare):     # not a "-1,0" going on a list
            added = split()
            wrong = added and option_problem(added)
            if added and added[0].partition("=")[0] == "--init":
                wrong = "--init is for the command line, not for a recipe"
            if wrong:
                bad(wrong)
                continue
            for word in added[1:]:
                where[word] = where[word.partition("=")[0]] = here
            words += added
        elif section == "skipped":
            continue
        elif section == "options":
            try:
                defaults.append(recipe_option(line, Path(path).parent))
            except ExportError as error:
                bad(str(error))
        elif section is None:
            for feature in split():
                where.update((part.strip(), here) for part in feature.split(","))
                words += ["-f", feature]
        elif section == "route":
            current[2] += bare.split()
        elif "=" in bare:
            name, _, rest = bare.partition("=")
            current = ["--" + section, name.strip(), rest.split(), here]
            entries.append(current)
        elif current and "-list" in section:      # a list going on
            current[2] += bare.split()
        else:
            bad("expected NAME = ..., not %r (features go above the first "
                "[section])" % bare)
    for flag, name, parts, here in entries:
        value = "%s=%s" % (name, ":".join(parts))
        where[name] = where[value] = here
        words += [flag, value]
    return words


def expand_recipes(argv, where=None, problems=None):
    """Replace --recipe FILE with the arguments written in the file. Pass a dict
    as where to learn which line each one came from, and a list as problems to
    collect bad lines there instead of raising."""
    where = {} if where is None else where
    found = [] if problems is None else problems
    result, defaults, items = [], [], iter(argv)
    for item in items:
        if item != "--recipe" and not item.startswith("--recipe="):
            result.append(item)
            continue
        path = item[9:] if "=" in item else next(items, None)
        if not path:
            raise ExportError("--recipe needs a file")
        result += recipe_words(path, where, found, defaults)
    # [options] are defaults: the same flag anywhere else wins
    before = [words for key, words in defaults if not flag_given(result, key)]
    if problems is None and found:
        raise ExportError("\n".join(found))
    return [word for words in before for word in words] + result


def flag_given(argv, key):
    """Is the option that [options] calls key among these arguments?"""
    parser = arguments()
    dest = parser._option_string_actions[RECIPE_OPTIONS[key][0]].dest
    unset = object()
    if dest != "world_size":            # it collects values, so starts as None
        parser.set_defaults(**{dest: unset})
    value = getattr(parser.parse_known_args(argv)[0], dest)
    return value is not None if dest == "world_size" else value is not unset


def arguments():
    p = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("-f", "--feature", action="append", default=[])
    p.add_argument("-w", "--world-size", action="append")
    p.add_argument("-b", "--backend", choices=GENERATIONS)
    p.add_argument("--route", action="append", default=[])
    p.add_argument("--load",
                   choices=("now", "parallel", "call", "chunked", "drone"),
                   default="now")
    p.add_argument("--chunk", type=int, default=32)
    p.add_argument("--underscore", default="none")
    p.add_argument("--no-hints", action="store_true")
    p.add_argument("--comments", choices=("full", "compact"), default="full")
    p.add_argument("--const", action="append", default=[])
    p.add_argument("--offset", action="append", default=[])
    for kind in DATA_KINDS:
        p.add_argument("--" + kind, action="append", default=[])
    p.add_argument("--ops")
    p.add_argument("--out")
    p.add_argument("--stdout", action="store_true")
    p.add_argument("--list-features", action="store_true")
    p.add_argument("--init")
    p.add_argument("--check", action="store_true")
    return p


def make(argv, hints=None, info=None, where=None, typed=None, problems=()):
    """Arguments (recipes already expanded) -> (block text, sizes).
    Pass a list as hints and a dict as info to have them filled in. typed is
    the command as written, shown in the block's header. problems: what was
    already wrong, reported together with what is found here."""
    where = where or {}
    args = arguments().parse_args(argv)
    problems = list(problems)

    def attempt(key, action):
        try:
            return located(where, key, action)
        except ExportError as error:
            problems.append(str(error))

    try:
        sizes = sorted({int(item) for value in args.world_size or ["32"]
                        for item in value.split(",")})
        if sizes[0] < 3 or sizes[-1] > 32:
            problems.append("world size must be 3 to 32")
    except ValueError:
        problems.append("-w wants numbers such as 32 or 8,16,32")
    if args.chunk < 1:
        problems.append("--chunk must be 1 or more")
    underscore = () if args.underscore == "none" else (
        UNDERSCORE_GROUPS if args.underscore == "all"
        else tuple(args.underscore.split(",")))
    if set(underscore) - set(UNDERSCORE_GROUPS):
        problems.append("--underscore takes none, all or some of "
                        + ",".join(UNDERSCORE_GROUPS))
    ops_text = Path(args.ops).read_text(encoding="utf-8") if args.ops else ""
    default_op = "hook" if args.ops else "none"
    features = []
    for text in args.feature:
        for item in [part.strip() for part in text.split(",") if part.strip()]:
            feature = attempt(item, lambda: parse_feature(
                item, args.backend, default_op))
            if feature:
                feature.source = item
                features.append(feature)
    routes = [route for route in
              (attempt(text, lambda: parse_route(text)) for text in args.route)
              if route]
    data = []
    for kind in DATA_KINDS:
        reader = constant_list if "-list" in kind else constant
        for text in getattr(args, kind.replace("-", "_")):
            found = attempt(text, lambda: reader(text, "--" + kind))
            if found:
                pairs = found[1] if "-list" in kind else [found[1:]]
                data.append((kind, found[0], pairs))
    consts = [attempt(c, lambda: constant(c, "--const")) for c in args.const]
    offsets = [attempt(o, lambda: constant(o, "--offset")) for o in args.offset]
    if problems:
        raise ExportError("\n".join(problems))
    if not features and not routes:
        raise ExportError("nothing to build (-f NAME or --route NAME=...)")

    shown, words = [], iter(argv if typed is None else typed)
    for word in words:
        if word == "--out":
            next(words, None)
        elif word not in ("--stdout", "--no-hints", "--check") \
                and not word.startswith("--out="):
            shown.append(word)
    figures = {}
    code = build(features, sizes, args.load, args.chunk, underscore,
                 consts, offsets, ops_text,
                 "export_m_cache_next_gen.py " + shlex.join(shown),
                 routes, figures, data, where, args.comments == "compact")
    if info is not None:
        info.update(figures)
    if hints is not None and not args.no_hints:
        hints += advise(features, sizes, dict(
            load=args.load, chunk=args.chunk, underscore=underscore,
            ops_text=ops_text))
        if figures["wrapping"] and args.comments == "full":
            hints.append("Shortest-way moves cross the world edges: with the "
                         "dinosaur hat or in a maze use bounded_move_* or "
                         "wrap=false.")
    return code, sizes


def option_values(argv, flag):
    """Every value given to flag, written as --flag X or --flag=X."""
    values = []
    for index, word in enumerate(argv):
        if word == flag and index + 1 < len(argv):
            values.append(argv[index + 1])
        elif word.startswith(flag + "="):
            values.append(word[len(flag) + 1:])
    return values


def default_output(recipes, code, sizes):
    """farm.txt -> farm_block.py beside it; without a recipe, a file next to
    this tool named after the world size."""
    if recipes:
        recipe = Path(recipes[0])
        return recipe.with_name(recipe.stem + "_block.py")
    label = "any" if "World size: any\n" in code else "_".join(map(str, sizes))
    return Path(__file__).resolve().parent / ("m_embed_%s.py" % label)


def command_of(block):
    found = re.search(r"^# Command: (.*)$", block, re.MULTILINE)
    return found.group(1) if found else None


def write_block(path, code, named, inputs):
    """Write the block. named: the user chose the path (--out). inputs: files
    the block was built from, which are never overwritten. Returns a note when
    a block built by a different command was replaced."""
    if path.resolve() in [Path(item).resolve() for item in inputs]:
        raise ExportError("%s is one of the input files; pick another --out"
                          % path)
    note = None
    if path.exists():
        old = path.read_text(encoding="utf-8", errors="replace")
        ours = GENERATED_MARK in old[:400]
        if not ours and not named:
            raise ExportError("%s already exists and is not a block this tool "
                              "wrote; name the output with --out" % path)
        if not ours:
            note = "replaced %s, which this tool had not written" % path.name
        elif command_of(old) != command_of(code):
            note = "replaced %s, which was built with: %s" % (path.name,
                                                             command_of(old))
    path.write_text(code, encoding="utf-8", newline="\n")
    return note


def write_template(path):
    if path.exists():
        raise ExportError("%s already exists; --init never overwrites" % path)
    path.write_text(TEMPLATE % {"name": path.name,
                                "block": path.stem + "_block.py"},
                    encoding="utf-8", newline="\n")


def main(argv=None):
    try:
        typed = sys.argv[1:] if argv is None else list(argv)
        where, problems = {}, []
        argv = expand_recipes(typed, where, problems)
        args = arguments().parse_args(argv)
        if args.list_features:
            for name, offered in FEATURES.items():
                for gen, (inputs, trackable) in offered.items():
                    print("%-25s @%-8s input=%-18s tracked: %s"
                          % (name, gen, "|".join(inputs),
                             "|".join(trackable) or "-"))
            return 0
        if args.init:
            write_template(Path(args.init))
            print(args.init)
            return 0
        hints, info = [], {}
        code, sizes = make(argv, hints, info, where, typed, problems)
        path, note = None, None
        if not (args.check or args.stdout):
            recipes = option_values(typed, "--recipe")
            path = Path(args.out) if args.out \
                else default_output(recipes, code, sizes)
            note = write_block(path, code, bool(args.out),
                               recipes + ([args.ops] if args.ops else []))
        report = report_lines(info)
        report += ["note: " + text
                   for text in info["warnings"] + ([note] if note else [])]
        report += ["hint: " + text for text in hints]
        for line in report:
            print(line, file=sys.stderr)
        if args.check:
            print("checked; nothing was written", file=sys.stderr)
        elif args.stdout:
            sys.stdout.write(code)
        else:
            print(path)
    except (ExportError, OSError, UnicodeError) as error:
        for line in str(error).split("\n"):
            print("error: %s" % line, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
