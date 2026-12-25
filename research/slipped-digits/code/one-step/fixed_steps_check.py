"""Computer checks used in FIXED_STEPS.md (standard library only).

1. The two loops of 4 and 5 runs are unchanged by a step in which every digit meets the count of the next run.
2. The growths of the first three steps of the limit rule from uniform rows, exactly, and that no two ancestors meet.
3. The same for a start near the steady state, with the proved enclosure of its growth.
4. Rows for which g_2 g_3 - 1 - g_3 is positive. It is negative for uniform rows, so for some rows between them it is zero.
5. The step above against a literal one, symbol by symbol.
6. A test of the formula for the ancestors' places in one circle, with the symbols read there.  [Empirical]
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

later = [1.265949682, 1.269910049, 1.268042320]              # g_4, g_5, g_6 in floating point: data/fixed_steps.txt
closest = gap([float(g) for g in growths] + later)
assert closest > 0.004
print("uniform rows, 7 steps, floating point: no two ancestors closer than %.4f S" % (int(closest * 1e4) / 1e4))

mid, err = 1.2654103, 6e-7                                  # PROVEN_DIGITS.md: the growth is within err of mid
for terms in range(1, 12):
    slack = err * sum(s * (mid - err) ** (-s - 1) for s in range(1, terms + 1)) + 1e-12
    assert gap([mid] * terms) > slack, terms
print("near the steady state: no two ancestors meet for up to 12 steps; closest %.2e S, uncertainty at most %.2e S" % (gap([mid] * 11), slack))

def words(T, n):
    """Exact word law of a stationary chain on 1, 2, 3 with transition matrix T."""
    p = []
    for i in range(3):
        j, k = [x for x in range(3) if x != i]
        p.append(T[j][i] * T[k][i] + T[j][k] * T[k][i] + T[k][j] * T[j][i])
    out = {}
    for w in itertools.product(range(3), repeat=n):
        x = p[w[0]] / sum(p)
        for a, b in zip(w, w[1:]):
            x *= T[a][b]
        if x:
            out[tuple(a + 1 for a in w)] = x
    assert sum(out.values()) == 1
    return out


e, h = F(1, 1000), F(1, 1000)
C = words([[e, e, 1 - 2 * e], [e, e, 1 - 2 * e], [1 - 2 * e, e, e]], 4)
V = words([[0, h, 1 - h], [h, 0, 1 - h], [1 - h, h, 0]], 4)
special = []
for j in (3, 2, 1):
    C, V, g = limit_step(C, V, j)
    special.append(g)
excess = special[1] * special[2] - 1 - special[2]
print("special rows: growths %.4f %.4f %.4f," % tuple(map(float, special)), "g2 g3 - 1 - g3 = %+.3f;" % excess, "uniform rows: %+.3f" % (growths[1] * growths[2] - 1 - growths[2]))
assert excess > 0 > growths[1] * growths[2] - 1 - growths[2]


def literal(k, d, S):
    """One step of slip S on a circle of runs, by writing all symbols and reading runs. Rotated to start at run 0."""
    n = len(k)
    s = [x for i in range(n) for x in (k[(i + S) % n], d[i])]
    cut = next(i for i in range(len(s)) if s[i] != s[i - 1])
    runs = [(len(list(g)), x) for x, g in itertools.groupby(s[cut:] + s[:cut])]
    return runs


random.seed(3)
inserted = 0
for _ in range(300):
    n, S = random.randint(8, 40), random.randint(1, 60)
    d = [1]
    while len(d) < n:
        d.append(random.choice([x for x in (1, 2, 3) if x != d[-1]]))
    if d[-1] == d[0]:
        d[-1] = next(x for x in (1, 2, 3) if x not in (d[-2], d[0]))
    k = [random.randint(1, 3) for _ in range(n)]
    a, b, _ = step([k[(i + S) % n] for i in range(n)], d)
    mine, other = list(zip(a, b)), literal(k, d, S)
    assert len(mine) == len(other) and any(mine[i:] + mine[:i] == other for i in range(len(mine)))
    inserted += len(a) - n
assert inserted > 500
print("300 random circles: the step equals a literal one, slip and insertions included")

random.seed(5)
S, n = 20000, 260000
c, v = [random.randint(1, 3) for _ in range(n)], [1]
while len(v) < n:
    v.append(random.choice([x for x in (1, 2, 3) if x != v[-1] and (len(v) < n - 1 or x != v[0])] or [v[-1] % 3 + 1]))
firsts, measured, rows, made = [], [], [], []
for t in range(4):
    k, d, first = step(c, v)
    firsts.append(first)
    rows.append((c, v))
    made.append((k, d))
    measured.append(len(k) / len(c))
    c, v = k[S:] + k[:S], d
assert all(abs(x - float(g)) < 0.01 for x, g in zip(measured, growths))
worst = 0
for e in itertools.product((0, 1), repeat=3):
    x, formula, w = 10000, 10000.0, 1.0
    for g in measured:
        formula /= g
    for g, on in zip(measured, e):
        w /= g
        formula += on * w * S
    for t in (3, 2, 1, 0):
        y = bisect.bisect_right(firsts[t], x) - 1                       # run x was made at place y
        assert made[t][1][x] == (rows[t][1][y] if x == firsts[t][y] else rows[t][0][y + 1])
        x = y
        if t:                                                           # the digit or the count read there, one step earlier
            x = y + e[t - 1] * S
            assert rows[t][e[t - 1] ^ 1][y] == made[t - 1][e[t - 1] ^ 1][x]
    worst = max(worst, abs(x - formula) / S)
print("ancestors' places after 4 steps at slip 20000: formula right within 0.02 S:", worst < 0.02)
assert worst < 0.02
print("ALL CHECKS PASSED")
