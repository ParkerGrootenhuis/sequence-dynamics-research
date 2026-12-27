#!/usr/bin/env python3
"""The other checks of FEW_INSERTIONS.md, with the texts written out slot by slot.        python3 few_insertions_second.py

1. Lemma 26 on all strings of 3 to 10 lengths.
2. The bound S0(G) from section 4.
3. The search of few_insertions.cpp for some small slips, with no early dropping.
4. Cutting out a period (section 3) in real candidates: the shorter one must end in the same way, at the place moved along.
"""
import sys
from itertools import product
from math import lcm

sys.setrecursionlimit(10000)


def clean(lengths, kind):
    """kind 0: the first group starts at a count, 1: at a digit.  No lone count, and no 3 at a digit?"""
    for L in lengths:
        if (L == 3 and kind) or (L == 1 and not kind):
            return False
        kind ^= L & 1
    return True


def lemma(v0):
    a, b = [d for d in (1, 2, 3) if d != v0]
    mirror = {v0: v0, a: b, b: a}
    found = bad = 0
    for m in range(3, 11):
        for x in product((1, 2, 3), repeat=m):
            y = [mirror[d] for d in x]
            kinds = [(k, l) for k in (0, 1) for l in (0, 1) if clean(x, k) and clean(y, l)]
            if not kinds:
                continue
            found += 1
            at = [i for i in range(m) if x[i] == v0]
            third = at and at == list(range(at[0], m, 3)) and at[0] < 3
            bad += not third or any(p == q for p, q in zip(x, x[1:])) or len(kinds) > 1
    return found, bad


def bound(G):
    best = 0, 0
    for h in range(3, G // 2 + 1):
        for d in range(3, h + 1, 3):
            for both in range(2 * h, G + 1):
                period = lcm(2 * d, both)
                zone = period + d + 2 * (both - h) + 8
                best = max(best, (2 * (G + 2) + G - h + (G - h + 1) * (2 * zone + d + 2), period))
    return best


def forced(v0, first, cap, top):
    """Follow what the first S lengths force.  Returns the place that both texts reach, why they stop, and the rows."""
    S = len(first)
    b = 2 if v0 == 1 else 1
    length = [[None] + list(first), [None] + list(first)]
    digit = [{0: v0, 1: 6 - v0 - b}, {0: v0, 1: b}]
    count = [{}, {}]
    slot, group, lone = [0, 0], [1, 1], [0, 0]
    delay, kind = [[0], [0]], [[0], [0]]
    valid = 0                                            # the last place that both texts reach within the cap
    while True:
        done = min(group) - 1
        rows = length, digit, kind, delay
        if sum(lone) > cap:
            return valid, "cap", rows
        valid = done
        if done >= top:
            return done, "top", rows
        for x in (0, 1) if group[0] <= group[1] else (1, 0):
            p = group[x]
            L = None if p > top else first[p - 1] if p <= S else count[1 - x].get(p - S)
            if L is None:
                continue
            slots = range(slot[x], slot[x] + L)          # slot 2i - 2 is count i, slot 2i - 1 is digit i
            inside = [(s + 1) // 2 for s in slots if s % 2]
            i = slot[x] // 2 + 1
            if len(inside) == 2:
                return done, "two digits", rows
            if any(j not in digit[x] for j in inside or [i - 1, i]):
                continue
            if inside:
                d = digit[x][inside[0]]
            else:
                d = 6 - digit[x][i - 1] - digit[x][i]
                lone[x] += 1
            for s in slots:
                if s % 2 == 0:
                    count[x][s // 2 + 1] = d
            assert digit[1 - x].get(p, d) == d
            digit[1 - x][p] = d
            kind[x].append(slot[x] % 2)
            delay[x].append(lone[x])
            if p > S:
                length[1 - x].append(L)
            slot[x] += L
            group[x] += 1
            break
        else:
            return done, "crossing", rows


def firsts(S, cap):
    """All first S lengths with at most cap // 2 lone counts and no group with two digits."""
    out = []

    def go(w, at, lone):
        if lone > cap // 2:
            return
        if len(w) == S:
            out.append(tuple(w))
            return
        for L in (1, 2, 3):
            if L < 3 or at % 2 == 0:
                go(w + [L], at + L, lone + (L == 1 and at % 2 == 0))

    go([1], 1, 1)
    return out


def cutting(v0, cap, S):
    """Candidates that begin with any 13 lengths, then 2s, and get past 2S.  Look for equal windows one period apart."""
    tried = done = 0
    for w in firsts(13, cap):
        for end in ((2,), (2, 1), (1, 2), (2, 2, 2, 1)):
            first = w + (2,) * (S - 13 - len(end)) + end
            if any(L == 3 and sum(first[:i]) % 2 for i, L in enumerate(first)):
                continue
            place, why, (length, digit, kind, delay) = forced(v0, first, cap, 3 * S)
            if place <= 2 * S:
                continue
            tried += 1
            both = [delay[x][S + S // 2] for x in (0, 1)]
            period = lcm(2 * delay[0][S // 2], sum(both))
            R = max(both) + 2
            for m in range(20 + R, S - 10 - period - R):
                third = place >= 2 * S + m + period
                if not all(row[x][q] == row[x][q + period] for row in (length, digit, kind) for x in (0, 1)
                           for level in ((0, S, 2 * S) if third else (0, S)) if row is not digit or level < 2 * S
                           for q in range(level + m - R, level + m + 1)):
                    continue
                short, same, _ = forced(v0, first[:m] + first[m + period:], cap, 3 * (S - period))
                assert same == why and place - short == (3 if third else 2) * period, first
                done += 1
                break
    return tried, done


print("1. Lengths of neighbouring groups with no lone count in either text (3 to 10 groups)")
for v0 in (1, 3):
    found, bad = lemma(v0)
    print(f"   digit {v0}: {found} strings, {bad} against Lemma 26")
    assert not bad
print("2. From which slip on a period can be cut out")
for G in (6, 8, 10, 12, 14):
    print(f"   cap {G}: S0 = {bound(G)[0]}")
print("3. The search again, small slips")
for v0 in (1, 3):
    for S in (11, 12, 13):
        cap = 8 if S % 2 else 10
        ends = [forced(v0, w, cap, 3 * S)[:2] for w in firsts(S, cap)]
        assert all(why != "crossing" for _, why in ends)
        print(f"digit {v0}, cap {cap}, S = {S}: furthest place {max(e[0] for e in ends)}, {sum(e[1] == 'top' for e in ends)} get to 3S")
print("4. Cutting out a period")
for v0, cap, S in ((1, 8, 90), (3, 8, 90), (3, 10, 72)):
    tried, done = cutting(v0, cap, S)
    print(f"   digit {v0}, cap {cap}, S = {S}: {tried} candidates get past 2S; a period was cut out of {done}, all end in the same way")
