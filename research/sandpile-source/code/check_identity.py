#!/usr/bin/env python3
"""Exact checks of the statements in research/sandpile-source/README.md. Standard library only.

Usage: python3 research/sandpile-source/code/check_identity.py [STEPS]     (default 1500)

 * The first terms agree with OEIS A328506.
 * Identity: 4 * (steps so far) = sum of grains(x) * a(x) over squares x other than the centre, where a
   is the potential kernel of the square lattice. Its values have the form p + q/pi with p, q
   rational, so the two parts are checked separately and exactly: q sums to 0 and p to 4t.
 * No square ever holds more than 7 grains.
 * The lemmas of the lower bound: topple counts do not increase under the reflections used, two
   neighbouring squares that have both toppled are never both empty, and the toppled squares contain
   the diamond they should.
Written for this repository."""
import sys
from fractions import Fraction as F

OEIS = [1, 5, 16, 36, 66, 101, 160, 218, 285, 374, 464, 565, 680, 815, 969, 1124, 1282, 1467, 1659, 1863, 2091,
        2346, 2559, 2824, 3100, 3411, 3690, 4043, 4380, 4697, 5060, 5468, 5833, 6266, 6670, 7132, 7595, 8006]


def kernel(size):
    """a(x, y) = p + q/pi for 0 <= y <= x <= size: 0 at the centre, 1 beside it, a(k,k) = (4/pi)(1 + 1/3 + ... + 1/(2k-1)),
    and equal to the average of its neighbours everywhere except at the centre"""
    a = {(0, 0): (F(0), F(0)), (1, 0): (F(1), F(0))}; d = F(0)
    for k in range(1, size + 1):
        d += F(4, 2 * k - 1); a[k, k] = (F(0), d)
    g = lambda x, y: a[max(abs(x), abs(y)), min(abs(x), abs(y))]
    for x in range(1, size):
        for y in range(x + 1):
            c = g(x, y); s = [g(x, y + 1), g(x, y - 1)] if y < x else None
            if y == x:                                   # neighbours are two copies each of (x+1,x) and (x,x-1)
                e = g(x, x - 1); a[x + 1, x] = tuple(2 * c[i] - e[i] for i in (0, 1))
            else:
                w = g(x - 1, y); a[x + 1, y] = tuple(4 * c[i] - w[i] - s[0][i] - s[1][i] for i in (0, 1))
    return g


def main():
    steps = int(sys.argv[1]) if len(sys.argv) > 1 else 1500
    centre = (0, 0); grains, count = {}, {}; ring, first, highest = 0, [], 0; checked = 0; bad = []
    size = next((n for n, t in enumerate(OEIS, 1) if t > steps), len(OEIS)) + 1; a = kernel(size)
    near = lambda p: ((p[0] + 1, p[1]), (p[0] - 1, p[1]), (p[0], p[1] + 1), (p[0], p[1] - 1))
    for t in range(1, steps + 1):
        for p in [p for p, g in grains.items() if g >= 4] + [centre]:
            count[p] = count.get(p, 0) + 1
            if p != centre:
                grains[p] -= 4
            for q in near(p):
                if q != centre:
                    grains[q] = grains.get(q, 0) + 1
        r = max(max(map(abs, p)) for p in near(max(count, key=lambda p: max(map(abs, p)))))
        if r > ring:
            ring = r; first.append(t)
        highest = max(highest, max(grains.values()))
        if t > 40 and t % 50 and t != steps:
            continue
        checked += 1
        part = [sum(g * a(*p)[i] for p, g in grains.items()) for i in (0, 1)]
        if part != [4 * t, 0]:
            bad.append(("identity", t))
        u = lambda x, y: count.get((x, y), 0)
        for x in range(-ring, ring + 1):
            for y in range(-ring, ring + 1):
                if any(u(x, y) < u(k - x, y) for k in range(max(1, 2 * x + 1), 2 * ring + 2)):
                    bad.append(("reflection in x = k/2", t))
                if any(u(x, y) < u(y + k, x - k) for k in range(max(1, x - y + 1), 2 * ring + 2)):
                    bad.append(("reflection in x - y = k", t))
        m = max(max(map(abs, p)) for p in count)
        if any((x, y) not in count for x in range(-m, m + 1) for y in range(abs(x) - m, m - abs(x) + 1)):
            bad.append(("diamond", t))
        empty = {p for p in count if p != centre and grains.get(p, 0) == 0}
        if any(q in empty for p in empty for q in near(p)):
            bad.append(("two empty neighbours", t))
    if first != OEIS[:len(first)]:
        bad.append(("OEIS terms", 0))
    if highest > 7:
        bad.append(("height", highest))
    print(f"{steps} steps, {len(first)} terms equal to A328506, {checked} steps checked in full, highest square {highest}")
    print("ALL CHECKS PASSED" if not bad else f"FAILED: {bad[:5]}"); sys.exit(bool(bad))


if __name__ == "__main__":
    main()
