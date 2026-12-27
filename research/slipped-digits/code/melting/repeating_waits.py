#!/usr/bin/env python3
"""Small checks for REPEATING_WAITS.md.  Usage: python3 repeating_waits.py ROUNDS

1. Frozen pieces: every piece of up to 5 runs that can be frozen, with all lengths it asks for.   [Finite]
2. A new run in a frozen stretch: no run behind it in the stretch has the length 3.   [Empirical, random rows]
3. The row 3^1 1^1 2^1 3^1 (1^1 2^3 1^2 3^2)... comes back after two steps for S = 5, 9, 13, ...   [Finite pieces of it]
Steps of 2 and 3 are made by writing the text out and grouping it again.
"""
import random
import sys
from itertools import groupby, product


def alternate(lengths):
    """Do the 3s and the 1s take turns?"""
    odd = [k for k in lengths if k != 2]
    return all(a != b for a, b in zip(odd, odd[1:]))


def step(row, S):
    """What comes from the runs 0 to n - S - 2, as (digit, length, inserted?)."""
    n = len(row)
    text = [(row[S][1], 0)] if row[S][1] == row[0][0] else []
    for i in range(n - S - 1):
        text += [(row[i][0], 1), (row[i + S + 1][1], 0)]
    new = []
    for symbol, g in groupby(text, key=lambda x: x[0]):
        g = list(g)
        new.append((symbol, len(g), not any(x[1] for x in g)))
    if new[-1][0] == row[n - S - 1][0]:
        new.pop()
    return new


def frozen(row, i, S):
    v, k = row[i][:2]
    x, y = row[i + S][1], row[i + S + 1][1]
    return k == 1 + (x == v) + (y == v) and y in (v, row[i + 1][0])


pieces = threes = wrong = 0
for n in range(2, 6):
    for v in product((1, 2, 3), repeat=n + 1):
        if any(a == b for a, b in zip(v, v[1:])):
            continue
        for x in product((1, 2, 3), repeat=n + 1):
            if any(x[i + 1] not in (v[i], v[i + 1]) for i in range(n)):
                continue
            k = [1 + (x[i] == v[i]) + (x[i + 1] == v[i]) for i in range(n)]
            pieces += 1
            wrong += not alternate(k)
            if alternate(x):
                for i in range(n):
                    if k[i] == 3:
                        threes += 1
                        wrong += not x[i] == x[i + 1] == v[i] == 2
print(f"1. frozen pieces {pieces}, runs of length 3 in them {threes}, wrong {wrong}")

for S in (1, 2, 3, 4, 5, 8):
    rng = random.Random(S)
    new_runs = frozen_new = wrong = longest = 0
    for _ in range(int(sys.argv[1])):
        row = []
        for _ in range(8 * S + 20):
            row.append((rng.choice([d for d in (1, 2, 3) if not row or d != row[-1][0]]), rng.choice((1, 2, 3))))
        new = step(row, S)
        for p in range(1, len(new)):
            if not new[p][2]:
                continue
            new_runs += 1
            q = p
            while q + S + 1 < len(new) and frozen(new, q, S):
                q += 1
            frozen_new += q > p
            longest = max(longest, q - p)
            wrong += any(k == 3 for _, k, _ in new[p:q])
    print(f"2. S={S}: new runs {new_runs}, frozen at once {frozen_new}, longest frozen piece from there {longest}, wrong {wrong}")

good = []
for S in range(1, 62):
    row = [(3, 1), (1, 1), (2, 1), (3, 1)] + [(1, 1), (2, 3), (1, 2), (3, 2)] * (S + 30)
    r = row
    for _ in range(2):
        r = [x[:2] for x in step(r, S)]
    if r[:120] == row[:120]:
        good.append(S)
print("3. comes back after two steps for S =", *good)
