#!/usr/bin/env python3
"""REPEATING_WAITS.md, Theorem E: how long can a walk in the graph of fact 1 stay outside its big component?   [Finite]

The graph is made by code/frozen/five_steps_second.py.  On a path of components that avoids the big one, count the single states
and the other components, and find the longest stay if each of the others can hold S + 2 places.
"""
import contextlib
import functools
import io
import pathlib
import runpy
import sys

sys.setrecursionlimit(10000)
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path(str(pathlib.Path(__file__).parent.parent / "frozen" / "five_steps_second.py"))
parts, graph = g["parts"], g["graph"]
big = parts.index(g["big"])
part_of = {x: i for i, part in enumerate(parts) for x in part}
after = {i: set() for i in range(len(parts))}
for x in part_of:
    for y in graph[x]:
        if part_of[y] not in (part_of[x], big):
            after[part_of[x]].add(part_of[y])


@functools.lru_cache(None)
def longest(i, single, other):
    """The largest total weight of a path of components that begins with i."""
    return (single if len(parts[i]) == 1 else other) + max((longest(j, single, other) for j in after[i]), default=0)


def outside(single, other):
    return max(longest(i, single, other) for i in range(len(parts)) if i != big)


print("outside the big component: at most", outside(1, 0), "single states and", outside(0, 1), "other components on a path")
stay = [outside(1, S + 2) - 2 * S for S in range(1, 201)]
print("longest stay for S = 1 to 200: 2S +", *sorted(set(stay)))
