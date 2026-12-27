#!/usr/bin/env python3
"""The computer checks of TWO_PHASES.md.        python3 two_phases.py COUNTS CIRCLES SMAX

1. [Finite] Pairs of texts c1 v1 c2 v2 ... with up to COUNTS counts, the same digits and the same first count, which stands
   alone.  Let c_j be the first count that differs and m the first group with another length.  Both texts must have at least
   m - j counts that stand alone, and one of them more.
2. [Empirical] Lemma 24: how the gap behind a frozen stretch grows once the stretch melts.  CIRCLES circles for each slip.
3. [Finite] Which frozen runs can be put before a stretch, against the text written out, S = 1..SMAX.
"""
import random
import sys
from itertools import combinations, groupby, product


def pairs(n):
    """All texts with n counts, in pairs: how many pairs, how many break the claim, how often the bound is reached."""
    tests = bad = reached = 0
    for v0, *v in product((1, 2, 3), repeat=n + 1):
        if any(a == b for a, b in zip(v, v[1:])):
            continue
        texts = []
        for c in product((1, 2, 3), repeat=n):
            if c[0] in (v0, v[0]):
                continue
            w = [x for p in zip(c, v) for x in p]
            alone = sum(c[i] != v[i] and c[i] != (v[i - 1] if i else v0) for i in range(n))
            texts.append((c, [len(list(g)) for _, g in groupby(w)][:-1], alone))     # the last group may go on
        for (c, x, p), (d, y, q) in combinations(texts, 2):
            if c[0] != d[0]:
                continue
            j = next(i for i in range(n) if c[i] != d[i]) + 1
            m = next((i + 1 for i, (a, b) in enumerate(zip(x, y)) if a != b), None)
            if m is None:
                continue
            tests += 1
            bad += min(p, q) < m - j or max(p, q) <= m - j
            reached += min(p, q) == m - j
    return tests, bad, reached


def step(row, S, name):
    """One step on a circle of runs (name, digit, length).  Returns the new row and which old runs were frozen."""
    n, new, frozen = len(row), [], []
    for i, (r, v, k) in enumerate(row):
        a, b = row[(i + S) % n][2], row[(i + S + 1) % n][2]
        length = 1 + (a == v) + (b == v)
        new.append((r, v, length))
        inserted = b != v and b != row[(i + 1) % n][1]
        if inserted:
            new.append((next(name), b, 1))
        frozen.append(length == k and not inserted)
    return new, frozen


def text_agrees(row, new, S):
    """The new row against the word k v k v ... itself, read as a circle."""
    n = len(row)
    w = "".join(f"{row[(i + S) % n][2]}{row[i][1]}" for i in range(n))
    u = "".join(str(v) * k for _, v, k in new)
    return len(u) == len(w) and u in w + w


def circle(S, rng):
    v, k = [rng.randint(1, 3)], [rng.randint(1, 3)]
    for _ in range(rng.randint(1, 3)):
        for _ in range(rng.randint(S + 2, 2 * S + 6)):
            v.insert(0, rng.choice([d for d in (1, 2, 3) if d != v[0]]))
            k.insert(0, rng.randint(1, 3))
        for _ in range(rng.randint(5 * S + 12, 8 * S + 40)):                          # frozen runs
            a, b = k[S - 1], k[S]
            d = rng.choice([d for d in (1, 2, 3) if d != v[0] and b in (d, v[0])])
            v.insert(0, d)
            k.insert(0, 1 + (a == d) + (b == d))
    while v[0] == v[-1]:
        v.pop(0), k.pop(0)
    return v, k


def melting(S, circles, rng):
    followed = steps = 0
    least = None
    for _ in range(circles):
        v, k = circle(S, rng)
        name = iter(range(len(v), 10 ** 9))
        row, history = [(i, a, b) for i, (a, b) in enumerate(zip(v, k))], []
        while len(history) < 40 and len(row) < 1200:
            new, frozen = step(row, S, name)
            assert history or text_agrees(row, new, S)
            history.append(([r for r, _, _ in row], frozen))
            row = new
        names, fr = history[0]
        n = len(names)
        firsts = []
        for i in range(n):
            if fr[i] and not fr[i - 1]:
                size = next(j for j in range(n) if not fr[(i + j) % n])
                if size >= 4 * S + 8:
                    firsts.append(names[i])
        for p, q in zip(firsts, firsts[1:] + firsts[:1]):                              # followed by their first runs
            last, start = None, None
            for names, fr in history:
                n, at = len(names), {r: i for i, r in enumerate(names)}
                size = {r: next((j for j in range(n) if not fr[(at[r] + j) % n]), n) for r in (p, q)}
                if min(size.values()) < S + 2:
                    break
                right = (at[p] + size[p] - 1) % n
                left = at[q]
                while fr[left - 1]:
                    left = (left - 1) % n
                gap = (left - right - 1) % n
                if start is not None:
                    T += 1
                    steps += 1
                    extra = gap - start - (T - 1)
                    least = extra if least is None else min(least, extra)
                elif last is not None and (at[last] - at[p]) % n >= size[p]:           # its last run is no longer in it
                    start, T = gap, 0
                    followed += 1
                last = names[right]
    return followed, steps, least


def before(S):
    """State: first digit and the lengths k_0..k_S of a stretch.  One run put before it, by the rule and by the text."""
    tests = bad = 0
    for v, *k in product((1, 2, 3), repeat=S + 2):
        for d, length in product((1, 2, 3), repeat=2):
            if d == v:
                continue
            rule = k[S] in (d, v) and length == 1 + (k[S - 1] == d) + (k[S] == d)
            groups = [(x, len(list(g))) for x, g in groupby((k[S - 1], d, k[S], v))]
            own = next(n for x, n in groups if x == d)
            text = own == length and all(x in (d, v) for x, _ in groups[-2:])
            tests += 1
            bad += rule != text
    return tests, bad


def main():
    counts, circles, smax = map(int, sys.argv[1:4])
    print("1. Texts with the same digits and the same first count, in pairs")
    for n in range(2, counts + 1):
        tests, bad, reached = pairs(n)
        print(f"   {n} counts: {tests} pairs, {bad} break the claim, bound reached {reached} times")
        assert not bad
    print("2. The gap behind a frozen stretch, once the stretch has lost runs")
    rng = random.Random(148)
    for S in range(1, 9):
        followed, steps, least = melting(S, circles, rng)
        print(f"   S = {S}: {followed} stretches, {steps} steps, growth of the gap minus (T - 1) is at least {least}")
        assert least >= 0
    print("3. Frozen runs that can be put before a stretch")
    for S in range(1, smax + 1):
        tests, bad = before(S)
        print(f"   S = {S}: {tests} choices, {bad} differ from the text")
        assert not bad


main()
