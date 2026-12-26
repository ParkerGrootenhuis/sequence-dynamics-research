"""EVERY_SLIP_FACTS.md, fact 1: second program for the graph.  [Finite]     python3 five_steps_second.py

By Claude, written from the rules in the text. First the arrows of a single row, then three rows joined; components by Tarjan's
algorithm. It shares no code with five_steps.py and prints the same three lines.
"""
import sys
from collections import Counter
from itertools import product

sys.setrecursionlimit(10000)
BITS = list(product((0, 1), repeat=2))
CELL = list(product(BITS, (1, 2, 3)))                   # one row: the pair p and the digit u to its left

# arrows of one row: (p, u) -> (q, v), with the pair that the row below must have
single = {c: [] for c in CELL}
for (p, u), (q, v) in product(CELL, repeat=2):
    lengths = [2 + a - b for a, b in zip(p, q)]
    if u != v and all(k == u or k == v for k in lengths):
        single[p, u].append(((q, v), tuple(int(k == v) for k in lengths)))

graph = {}
for a, b, c in product(CELL, repeat=3):
    graph[a, b, c] = [(x, y, z) for x, f in single[a] if f == b[0] for y, h in single[b] if h == c[0] for z, _ in single[c]]
used = {x for x in graph if graph[x]} | {y for x in graph for y in graph[x]}

index, low, stack, on, parts = {}, {}, [], set(), []


def visit(x):
    index[x] = low[x] = len(index)
    stack.append(x)
    on.add(x)
    for y in graph[x]:
        if y not in index:
            visit(y)
            low[x] = min(low[x], low[y])
        elif y in on:
            low[x] = min(low[x], index[y])
    if low[x] == index[x]:
        part = []
        while not part or part[-1] != x:
            part.append(stack.pop())
            on.discard(part[-1])
        parts.append(part)


for x in sorted(used):
    if x not in index:
        visit(x)
big = max(parts, key=len)
equal = all(p[0] == p[1] for state in big for p, _ in state)
others = all(any(all(s[r][0] == w for s in part) for r in range(3) for w in ((0, 1), (1, 0))) for part in parts if 1 < len(part) < len(big))
print("states", len(used), "arrows", sum(map(len, graph.values())), "loops", sum(x in graph[x] for x in graph))
print("components, size: how many", dict(sorted(Counter(map(len, parts)).items())))
if not (equal and others):
    sys.exit("not as claimed")
print(f"in the component of {len(big)} both entries of every pair are equal; every other one has a row with the pair (0,1) or (1,0) throughout")
