#!/usr/bin/env python3
"""Slipping the count back by S runs is the mirror image of slipping it ahead by S-1 runs.

Usage: python3 research/nc-closure/code/slip_mirror.py
For S = 1..6 and random words w, checks that back_S(w) without its first symbol equals the reversal of
ahead_(S-1)(reversed w) without its first symbol. Here back_S and ahead_S write, before each run's
value, 1 + the length of the run S places back or ahead (0 beyond the ends). The proof is in the
README; this only tests the statement. Standard library only. Written for this repository."""
import random, sys
from itertools import groupby


def step(w, s):
    r = [(v, len(list(g))) for v, g in groupby(w)]; n = len(r)
    return [y for i, (v, _) in enumerate(r) for y in (1 + (r[i + s][1] if 0 <= i + s < n else 0), v)]


R = random.Random(1); ok = True
for S in range(1, 7):
    good = True
    for _ in range(4000):
        w = [R.randint(1, 4) for _ in range(R.randint(1, 40))]
        good &= step(w, -S)[1:] == step(w[::-1], S - 1)[1:][::-1]
    ok &= good; print(f"{'PASS' if good else 'FAIL'} {S} back = mirror image of {S - 1} ahead, apart from the first symbol")
print("ALL PASSED" if ok else "FAILED"); sys.exit(not ok)
