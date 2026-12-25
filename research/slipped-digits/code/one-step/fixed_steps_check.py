"""Computer checks used in FIXED_STEPS.md (standard library only).

1. The two loops of 4 and 5 runs are unchanged by a step in which every digit meets the count of the next run.
2. The growths of the first three steps of the limit rule from uniform rows, exactly, and that no two ancestors meet.
3. The same for a start near the steady state, with the proved enclosure of its growth.
4. A test of the formula for the ancestors' places in one circle.  [Empirical]
"""
import bisect
import itertools
import random
from fractions import Fraction as F


def step(c, v):
    """One step on a circle of aligned (count, digit) pairs. New counts, new digits, first new run of every place."""
    n, k, d, first = len(c), [], [], []
    for y in range(n):
        a, b = c[y], c[(y + 1) % n]
        first.append(len(k))
        k.append(1 + (a == v[y]) + (b == v[y]))
        d.append(v[y])
        if b != v[y] and b != v[(y + 1) % n]:
            k.append(1)
            d.append(b)
    return k, d, first


def limit_step(C, V, j):
    """Exact laws of j new counts and j new digits, from independent rows with word laws C, V of length j + 1."""
    A, B, g = {}, {}, F(0)
    for c, p in C.items():
        for v, q in V.items():
            runs = []                                       # (count, digit, inserted?) from the run of v[0] on
            for y in range(j):
                runs.append((1 + (c[y] == v[y]) + (c[y + 1] == v[y]), v[y]))
                if c[y + 1] != v[y] and c[y + 1] != v[y + 1]:
                    runs.append((1, c[y + 1]))
            for s in range(1 + (c[1] not in (v[0], v[1]))):
                if len(runs) < s + j:                       # started at the inserted run: one more place is needed
                    raise ValueError
                w = runs[s:s + j]
                a, b = tuple(x[0] for x in w), tuple(x[1] for x in w)
                A[a], B[b], g = A.get(a, 0) + p * q, B.get(b, 0) + p * q, g + p * q
    return {a: x / g for a, x in A.items()}, {b: x / g for b, x in B.items()}, g


def gap(growths):
    """Smallest |sum of d_s / (g_1 ... g_s)| over d in {-1, 0, 1}, not all zero."""
    sums, w = [0 * growths[0]], 1
    for g in growths:
        w = w / g
        sums = [x + e * w for x in sums for e in (0, 1, -1)]
    return min(abs(x) for x in sums[1:])                    # sums[0] is the one with all d = 0


for digits, counts in (((1, 3, 1, 2), (2, 2, 1, 3)), ((1, 2, 1, 3, 2), (2, 2, 1, 2, 3))):
    n = len(digits)
    k, d, _ = step([counts[(y + 1) % n] for y in range(n)], list(digits))
    assert (tuple(k), tuple(d)) == (counts, digits)
print("loops of 4 and 5 runs: unchanged, nothing inserted")

C = {c: F(1, 81) for c in itertools.product((1, 2, 3), repeat=4)}
V = {v: F(1, 24) for v in itertools.product((1, 2, 3), repeat=4) if all(a != b for a, b in zip(v, v[1:]))}
growths = []
for j in (3, 2, 1):
    C, V, g = limit_step(C, V, j)
    growths.append(g)
assert growths == [F(4, 3), F(4, 3), F(61, 48)]
print("uniform rows: growths 4/3, 4/3, 61/48 exactly; no two ancestors closer than", gap(growths), "S")
assert gap(growths) > 0

mid, err = 1.2654103, 6e-7                                  # PROVEN_DIGITS.md: the growth is within err of mid
for terms in range(1, 12):
    slack = err * sum(s * (mid - err) ** (-s - 1) for s in range(1, terms + 1)) + 1e-12
    assert gap([mid] * terms) > slack, terms
print("near the steady state: no two ancestors meet for up to 12 steps; closest %.2e S, uncertainty at most %.2e S" % (gap([mid] * 11), slack))

random.seed(5)
S, n = 20000, 260000
c, v = [random.randint(1, 3) for _ in range(n)], [1]
while len(v) < n:
    v.append(random.choice([x for x in (1, 2, 3) if x != v[-1] and (len(v) < n - 1 or x != v[0])] or [v[-1] % 3 + 1]))
firsts, measured = [], []
for t in range(4):
    k, d, first = step(c, v)
    firsts.append(first)
    measured.append(len(k) / len(c))
    c, v = k[S:] + k[:S], d
worst = 0
for e in itertools.product((0, 1), repeat=3):
    x, formula, w = 10000, 10000.0, 1.0
    for g in measured:
        formula /= g
    for g, on in zip(measured, e):
        w /= g
        formula += on * w * S
    for t in (3, 2, 1, 0):
        x = bisect.bisect_right(firsts[t], x) - 1 + (e[t - 1] * S if t else 0)
    worst = max(worst, abs(x - formula) / S)
print("ancestors' places after 4 steps at slip 20000: formula right within 0.02 S:", worst < 0.02)
assert worst < 0.02
print("ALL CHECKS PASSED")
