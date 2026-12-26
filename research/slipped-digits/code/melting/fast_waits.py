#!/usr/bin/env python3
"""Tests of four steps of FAST_WAITS.md on random rows.   [Empirical]

Usage: python3 fast_waits.py ROUNDS SLIP [SLIP ...]

Each row is written out as text and grouped again; no formula from the proofs is used to make a step.
  agreement  Lemma 4: rows that agree up to n agree up to n - S - 1 + I after a step
  gain       Lemma 2: before a run that makes a wait step, a stretch gains 0 to S + 1 runs
  wall       Lemma 8: new digits and runs behind such a run change nothing before it, neither runs nor wait steps nor what is frozen
  before     Lemma 6: a long stretch that makes a wait step has made one in the step before
"""
import random
import sys
from itertools import groupby


def step(row, S):
    """What comes from the runs 0 to n - S - 2, as (digit, length, parent)."""
    n = len(row)
    text = [(row[S][1], 0, 0)] if row[S][1] == row[0][0] else []  # the count before digit 0, if it joins it
    for i in range(n - S - 1):
        text += [(row[i][0], i, 1), (row[i + S + 1][1], i, 0)]  # digit i, then the count before digit i + 1
    new = []
    for symbol, g in groupby(text, key=lambda x: x[0]):
        g = list(g)
        new.append((symbol, len(g), next((p for _, p, is_digit in g if is_digit), g[0][1])))
    if new[-1][0] == row[n - S - 1][0]:
        new.pop()  # the last group goes on
    return new


def frozen(row, i, S):
    (v, k), x, y = row[i][:2], row[i + S][1], row[i + S + 1][1]
    return k == 1 + (x == v) + (y == v) and y in (v, row[i + 1][0])


def wait_step(row, new, p, S):
    """Is this a wait step for run p?  And where is the run now?"""
    q = next(j for j, x in enumerate(new) if x[2] == p)
    if q + S >= len(new):
        return None, q
    return new[q + 1][2] == p and all(new[q + x][1] == row[p + x][1] for x in range(S + 1)), q


def random_row(rng, n, before=None):
    row = []
    for _ in range(n):
        last = row[-1][0] if row else before
        row.append((rng.choice([d for d in (1, 2, 3) if d != last]), rng.choice((1, 2, 3))))
    return row


def row_with_stretch(rng, n, frozen_runs, S):
    """A random row with frozen runs put in front of it, one by one; None if that gets stuck."""
    row = random_row(rng, n)
    for _ in range(frozen_runs):
        x, y = row[S - 1][1], row[S][1]
        fits = [(v, 1 + (x == v) + (y == v)) for v in (1, 2, 3) if v != row[0][0] and y in (v, row[0][0])]
        if not fits:
            return None
        row.insert(0, rng.choice(fits))
    return row


def test(S, rounds):
    rng = random.Random(1000 + S)
    count = dict(agreement=0, gain=0, wall=0, before=0)
    largest = wrong = 0
    while rounds:
        n = rng.randrange(S + 2, 4 * S + 12)
        a = random_row(rng, n + 1)
        x, y = (step(a + random_row(rng, 4 * S + 10, a[-1][0]), S) for _ in range(2))
        known = sum(r[2] <= n - S - 1 for r in y)
        wrong += [r[:2] for r in x[:known]] != [r[:2] for r in y[:known]]
        count["agreement"] += 1

        size = rng.choice((0, 0, 1, 2, 3, S + 4, 2 * S + 6))
        right = row_with_stretch(rng, 5 * S + 16, size, S)
        if right is None:
            continue
        rounds -= 1
        left = rng.randrange(2 * S + 4, 2 * S + 8)
        row = random_row(rng, left)
        while row[-1][0] == right[0][0]:
            row = random_row(rng, left)
        row += right
        new = step(row, S)
        for p in range(S + 3, len(row) - 2 * S - 3):
            waits, q = wait_step(row, new, p, S)
            if not waits:
                continue
            a, b = p, q
            while a and frozen(row, a - 1, S):
                a -= 1
            while b and frozen(new, b - 1, S):
                b -= 1
            if a and b:
                gain = (q - b) - (p - a)
                count["gain"] += 1
                largest = max(largest, gain)
                wrong += not 0 <= gain <= S + 1
            # another row with the same runs up to p and the same lengths up to p + S
            other = row[:p + 1]
            for x in range(p + 1, p + S + 1):
                other.append((rng.choice([d for d in (1, 2, 3) if d != other[-1][0]]), row[x][1]))
            other += random_row(rng, 3 * S + 8, other[-1][0])
            made = step(other, S)
            if wait_step(other, made, p, S) != (True, q):
                continue
            count["wall"] += 1
            wrong += made[:q + 1] != new[:q + 1] or [r[1] for r in made[:q + S + 1]] != [r[1] for r in new[:q + S + 1]]
            wrong += any(frozen(made, j, S) != frozen(new, j, S) for j in range(q))
            wrong += any(wait_step(other, made, j, S) != wait_step(row, new, j, S) for j in range(1, p))

        if size >= S + 4:
            b = left
            while b + S + 2 < len(row) and frozen(row, b, S):
                b += 1
            if b + 2 * S + 6 > len(row):
                continue
            q = next(j for j, r in enumerate(new) if r[2] == left)
            while q + S + 2 < len(new) and frozen(new, q, S):
                q += 1
            if q + 2 * S + 4 <= len(new) and wait_step(new, step(new, S), q, S)[0]:
                count["before"] += 1
                wrong += not wait_step(row, new, b, S)[0]
    print(f"S={S}: " + ", ".join(f"{k} {v}" for k, v in count.items()) + f"; largest gain {largest}; wrong {wrong}")


for S in map(int, sys.argv[2:]):
    test(S, int(sys.argv[1]))
