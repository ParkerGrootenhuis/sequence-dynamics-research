#!/usr/bin/env python3
"""Exact small-case checks of the structural statements in research/sandpile-source/README.md.

Usage: python3 research/sandpile-source/code/check_structure.py      (standard library, a few seconds)

 1. The rule in terms of topple counts: a square's count rises by 1 exactly when the average of its
    neighbours' counts, plus a quarter of its initial grains, is at least 1 larger.
 2. Two histories with the same initial grains: the largest gap between their counts never grows, and if one
    is ahead everywhere it stays ahead. Adding initial grains never lowers a count.
 3. Stopping the source: the pile after t steps, with 4 grains put on the centre and left to settle, is
    exactly the classic pile made by dropping (its grains + 4) on one square.
The proofs are in the README; this tests the statements. Written for this repository."""
import random, sys
NEAR = lambda p: ((p[0] + 1, p[1]), (p[0] - 1, p[1]), (p[0], p[1] + 1), (p[0], p[1] - 1))


def step(u, s0, box):
    """one step in terms of counts only"""
    out = dict(u)
    for p in box:
        if p == (0, 0) or s0.get(p, 0) + sum(u.get(q, 0) for q in NEAR(p)) - 4 * u.get(p, 0) >= 4:
            out[p] = u.get(p, 0) + 1
    return out


def settle(s):
    todo = [p for p, g in s.items() if g >= 4]
    while todo:
        p = todo.pop(); k = s[p] // 4
        if k:
            s[p] -= 4 * k
            for q in NEAR(p):
                s[q] = s.get(q, 0) + k
                if s[q] >= 4:
                    todo.append(q)
    return {p: g for p, g in s.items() if g}


def main():
    R = random.Random(1); ok = True; good = True
    s, u = {}, {}; box = [(x, y) for x in range(-14, 15) for y in range(-14, 15)]
    for t in range(1, 301):
        u = step(u, {}, box)
        top = [p for p, g in s.items() if g >= 4] + [(0, 0)]
        for p in top:
            if p != (0, 0):
                s[p] -= 4
        for p in top:
            for q in NEAR(p):
                if q != (0, 0):
                    s[q] = s.get(q, 0) + 1
        good &= all(g == sum(u.get(q, 0) for q in NEAR(p)) - 4 * u.get(p, 0) for p, g in s.items())
    ok &= good; print(f"{'PASS' if good else 'FAIL'} 1. the count rule gives the sandpile, 300 steps")

    good = True; box = [(x, y) for x in range(-9, 10) for y in range(-9, 10)]
    for trial in range(12):
        s0 = {p: R.randint(0, 3) for p in box}; u = {p: R.randint(0, 5) for p in box}; v = {p: u[p] + R.randint(-3, 3) for p in box}
        lead = {p: u[p] + R.randint(0, 3) for p in box}; more = {p: g + R.randint(0, 2) for p, g in s0.items()}; w = dict(u)
        for _ in range(60):
            gap = max(abs(u[p] - v[p]) for p in box)
            u, v, lead, w = step(u, s0, box), step(v, s0, box), step(lead, s0, box), step(w, more, box)
            good &= max(abs(u[p] - v[p]) for p in box) <= gap and all(u[p] <= lead[p] and u[p] <= w[p] for p in box)
    ok &= good; print(f"{'PASS' if good else 'FAIL'} 2. gaps never grow, order is kept, extra grains never lower a count")

    good = True; s = {}
    for t in range(1, 1201):
        top = [p for p, g in s.items() if g >= 4] + [(0, 0)]
        for p in top:
            if p != (0, 0):
                s[p] -= 4
        for p in top:
            for q in NEAR(p):
                if q != (0, 0):
                    s[q] = s.get(q, 0) + 1
        if t in (1, 2, 7, 50, 333, 1200):
            n = sum(s.values()); a = dict(s); a[0, 0] = 4; good &= settle(a) == settle({(0, 0): n + 4})
    ok &= good; print(f"{'PASS' if good else 'FAIL'} 3. a stopped source settles to the classic pile")
    print("ALL PASSED" if ok else "FAILED"); sys.exit(not ok)


if __name__ == "__main__":
    main()
