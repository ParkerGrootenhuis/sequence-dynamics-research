"""Checks of the definition, the reflection, "digit count digit" and the coin flip. About 20 seconds."""
import itertools
import random
from fractions import Fraction
import numpy as np
from rule import pattern, runs, step, write

rng = np.random.default_rng(1)


def by_sorting(c, d, s):
    """the definition, word for word"""
    t = [(2 * x, x, int(c[x])) for x in range(len(c))] + [(2 * (x + int(s[x])) + 1, x, int(d[x])) for x in range(len(c))]
    return [v[2] for v in sorted(t)]


def ordinary(c, d, S):
    if S == -1:
        return [int(v) for p in zip(d, c) for v in p]
    o = []
    for i in range(len(c)):
        o.append(int(c[i]))
        if i >= S:
            o.append(int(d[i - S]))
    return o + [int(v) for v in d[max(0, len(c) - S):]]


for _ in range(2000):
    w = rng.integers(1, 4, rng.integers(1, 30))
    c, d = runs(w)
    s = rng.integers(-4, 5, len(c))
    assert list(write(c, d, s)) == by_sorting(c, d, s)
for S in (-1, 0, 1, 2, 3):
    w = np.array([1])
    for _ in range(30):
        c, d = runs(w)
        n = write(c, d, pattern(len(c), S))
        assert list(n) == ordinary(c, d, S)
        w = n
for q in range(1, 13):
    for p in range(-3 * q, 2 * q + 1):
        s = pattern(60 * q, Fraction(p, q))
        assert set(s.tolist()) <= {p // q, -(-p // q)} and s.sum() == 60 * p
print("definition: agrees with sorting by time; whole alpha gives ordinary slips -1 to 3")

for _ in range(20000):
    R = int(rng.integers(1, 40))
    c, d, s = rng.integers(1, 4, R), rng.integers(1, 4, R), rng.integers(-4, 5, R)
    assert (write(c, d, s)[::-1] == write(c[::-1], d[::-1], -1 - s[::-1])).all()
for q in range(2, 8):
    for p in range(1, q):
        a = Fraction(p, q)
        if a.denominator == q:
            assert all((-1 - pattern(R, a)[::-1] == pattern(R, -1 - a)).all() for R in range(q, 10 * q + 1, q))
print("reflection: any slips s become -1 - s; patterns match when the number of runs is a multiple of the denominator")

# "digit count digit": every start except 333 grows
M = [[2, 1, 0], [0, 0, 1], [1, 2, 0]]            # x -> x x 1 (x not 1);  1 -> 111;  111 -> 1 1 x
for v in (-2, -1, 0, 1, 2, 3):                   # a cubic is fixed by four values
    a = [[v * (i == j) - M[i][j] for j in range(3)] for i in range(3)]
    det = (a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1]) - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
           + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0]))
    assert det == (v - 1) * (v * v - v - 3)


def dcd(w):
    return [x for k, g in itertools.groupby(w) for x in (k, len(list(g)), k)]


fixed = 0
for n in range(1, 7):
    for w in itertools.product((1, 2, 3, 4), repeat=n):
        x = list(w)
        for _ in range(9):
            x = dcd(x)
        if len(x) < 100:
            assert w == (3, 3, 3)
            fixed += 1
assert fixed == 1
print("digit count digit: of 5,460 starts only 333 does not grow; polynomial (x - 1)(x^2 - x - 3)")

# the coin flip: from some step on a 1 can stand at the edge of every word but 22
r, bad = random.Random(5), []
for n in range(1, 6):
    for w in itertools.product((1, 2, 3, 4), repeat=n):
        seen = set()
        for _ in range(250):
            x = list(w)
            for t in range(1, 8):
                pairs = [(k, len(list(g))) for k, g in itertools.groupby(x)]
                x = [y for p in pairs for y in (p if r.random() < 0.5 else p[::-1])]
                if x[-1] == 1:
                    seen.add(t)
            if {6, 7} <= seen:
                break
        if not {6, 7} <= seen:
            bad.append(w)
assert bad == [(2, 2)], bad
print("coin flip: every word of up to 5 symbols from 1 to 4 can show a 1 at its edge after 6 and 7 steps, except 22")
print("PASSED")