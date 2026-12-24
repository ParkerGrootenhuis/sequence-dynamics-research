#!/usr/bin/env python3
"""Infinite slip: write all run lengths, then all run values. Tests LARGE_SLIPS.md, parts 1 and 2.

Checks the formulas of each step of the proof on every word of up to 7 symbols from 1, 2, 3 (8 with the
argument "full"), and on 3,000 larger words with symbols up to 400. Standard library only.
"""
import itertools
import random
import sys

from slip_rule import overhang


def runs(w):
    k, v = [], []
    for x in w:
        if v and v[-1] == x:
            k[-1] += 1
        else:
            k.append(1)
            v.append(x)
    return k, v


def lengths_of(w):
    return runs(w)[0]


def ones(k):
    a = 0
    while a < len(k) and k[-1 - a] == 1:
        a += 1
    return a


def study(w, steps):
    """None if w is the fixed point, else the generation from which the length grows by 6 every step."""
    w = list(w)
    length, first, table = [len(w)], [], []
    for _ in range(steps):
        k, v = runs(w)
        table.append(k)
        first.append(w[0])
        w = k + v
        length.append(len(w))
    if table[0] == [2] and first[0] == 2:
        assert length == [2] * (steps + 1)
        return None
    for t in range(steps - 2):
        k, r = table[t], len(table[t])
        b = int(k[-1] == first[t])                      # does the join of lengths and values merge?
        assert len(table[t + 1]) == r + len(lengths_of(k)) - b
        a = ones(k)
        if a >= 2:
            p = k[:r - a]
            assert table[t + 1] == lengths_of(p) + [a + b] + [1] * (r - b)
            two = table[t + 2]
            assert 3 * (len(two) - ones(two)) <= 2 * len(p) + 7
    t = steps
    while t and length[t] == length[t - 1] + 6:
        t -= 1
    assert steps - t >= 20
    return t


def main():
    full = sys.argv[1:] == ["full"]
    count, fixed, latest = 0, 0, 0
    for n in range(1, 9 if full else 8):
        for w in itertools.product((1, 2, 3), repeat=n):
            t = study(w, 40)
            count += 1
            fixed += t is None
            latest = max(latest, t or 0)
    assert fixed == 1
    print(f"{count} words over 1, 2, 3: only 22 is fixed; all others grow by 6 per step from generation {latest} or earlier")

    rng, latest = random.Random(3), 0
    for i in range(3000):
        w = [rng.choice((1, 2, 3, 7, 12, rng.randint(1, 400))) for _ in range(rng.randint(1, rng.choice((3, 20, 100, 400))))]
        if i % 3 == 0:
            w = [x for x in w[:40] for _ in range(rng.choice((1, 1, 2, 3, rng.randint(1, 60))))]
        latest = max(latest, study(w, 70) or 0)
    print(f"3000 larger words: from generation {latest} or earlier")

    w, length = [1], [1]
    for _ in range(60):
        k, v = runs(w)
        w = k + v
        length.append(len(w))
    assert all(length[t] == 6 * t - 24 for t in range(7, 61))
    print("from 1:", ", ".join(map(str, length[:13])), "... and 6t - 24 from generation 7 on")

    top = 260 if full else 130
    for s in range(12, top):                            # finite slips agree with it while there are few runs
        a, b, t, r = [1], [1], 0, 0
        while a == b:
            k, v = runs(a)
            r, t = len(k), t + 1
            a, b = overhang(a, s), k + v
        assert r > s + 1 and t == s // 3 + (6 if s % 6 in (1, 2, 5) else 5)
    print(f"slips 12 to {top - 1}, from 1: they leave infinite slip at generation S//3 + 5 or 6, never with S + 1 runs or fewer")

    blocks = {tuple(lengths_of(q) + [1]) for n in range(7) for q in itertools.product((1, 2), repeat=n)}
    sizes = [len(blocks)]                               # every composition of 0..6, with a 1 added
    while True:
        image = {tuple(lengths_of(q) + [1]) for q in blocks}
        if image == blocks:
            break
        blocks = image
        sizes.append(len(blocks))
    assert blocks == {(1, 1, 1), (3, 1)}
    print("step 3 by enumeration: image sizes", *sizes, "; what remains is 111 and 31\nPASSED")


if __name__ == "__main__":
    main()
