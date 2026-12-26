"""EVERY_SLIP_FACTS.md, fact 1: the graph with 1628 states, for every slip at once.  [Finite]     python3 five_steps.py

By ChatGPT, as posted on pull request 129 (without its optional last part). A state is (p, u): for each of three rows r the pair
p[r] = e at times r and r + 1, and the digit u[r]. C is the set of strongly connected components.
"""
import sys
from itertools import product
from collections import Counter

if not __debug__:
    sys.exit("run without -O: the checks are assertions")

D = (1, 2, 3)
bits = list(product((0, 1), repeat=2))
V = list(product(product(bits, repeat=3), product(D, repeat=3)))
G = {z: set() for z in V}
for p, u in V:
    for q in product(bits, repeat=3):
        choices = []
        for r in range(3):
            L = tuple(2+a-b for a,b in zip(p[r], q[r]))
            ok = []
            for v in D:
                if v == u[r] or any(k not in (u[r], v) for k in L):
                    continue
                if r < 2 and tuple(int(k == v) for k in L) != p[r+1]:
                    continue
                ok.append(v)
            if not ok:
                break
            choices.append(ok)
        else:
            for v in product(*choices):
                G[p,u].add((q,v))
active = {x for x in V if G[x]}.union(*G.values())
assert len(active) == 1628 and sum(map(len,G.values())) == 5424
assert all(x not in G[x] for x in V)

def reach(x):
    seen, stack = {x}, [x]
    while stack:
        for y in G[stack.pop()]:
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return seen

R = {x: reach(x) for x in active}
C = {frozenset(y for y in R[x] if x in R[y]) for x in active}
assert Counter(map(len,C)) == {1:1406, 4:4, 5:4, 12:4, 138:1}
for c in C:
    if len(c) == 138:
        assert all(a == b for p,u in c for a,b in p)
    elif len(c) > 1:
        assert any({p[r] for p,u in c} in ({(0,1)}, {(1,0)}) for r in range(3))
print("states", len(active), "arrows", sum(map(len, G.values())), "loops 0")
print("components, size: how many", dict(sorted(Counter(map(len, C)).items())))
print("in the component of 138 both entries of every pair are equal; every other one has a row with the pair (0,1) or (1,0) throughout")
