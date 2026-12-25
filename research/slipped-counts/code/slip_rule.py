#!/usr/bin/env python3
"""Look-and-say with slipped digits: the rule itself, and tests of the elementary claims of ../README.md.

The rule: walk along the runs, say each count right away but its digit S runs late, and at the end say the
digits that are left. In other words, write the counts in a row and the digits below them, S places further
right, and read down the columns, skipping gaps. `overhang` does this on a line, for S of either sign. `circle` does it
around a circle, and `padded` is the older line version, which writes 0 for a missing length on the right
and drops what sticks out on the left. Standard library only; a few seconds.
"""
import itertools
import random


def runs(word, around=False):
    out = []
    for x in word:
        if out and out[-1][1] == x:
            out[-1][0] += 1
        else:
            out.append([1, x])
    if around and len(out) > 1 and out[0][1] == out[-1][1]:
        out[0][0] += out.pop()[0]
    return out


def overhang(word, s):
    r, out = runs(word), []
    for j in range(min(0, s), len(r) + max(0, s)):
        if 0 <= j < len(r):
            out.append(r[j][0])
        if 0 <= j - s < len(r):
            out.append(r[j - s][1])
    return out


def circle(word, s):
    r = runs(word, around=True)
    return [x for i in range(len(r)) for x in (r[(i + s) % len(r)][0], r[i][1])]


def padded(word, s, plus=0):
    r = runs(word)
    return [x for i in range(len(r)) for x in (plus + (r[i + s][0] if i + s < len(r) else 0), r[i][1])]


def conway(word):
    return [x for g in runs(word) for x in g]


def turned(w):                                      # one name for all rotations of a circle
    return min(w[i:] + w[:i] for i in range(len(w)))


def text(w):
    return "".join(map(str, w))


def main():
    for word, name, expected in (("1123334444", overhang, "21123344 21132434 21314234 21341234"),
                                 ("1222332", circle, "11322312 31221312 21121332 11123322")):
        assert [text(name([int(c) for c in word], s)) for s in range(4)] == expected.split()

    rng = random.Random(1)
    words = [list(w) for n in range(1, 7) for w in itertools.product((0, 1, 2), repeat=n)]
    words += [[rng.randint(0, 4) for _ in range(rng.randint(1, 30))] for _ in range(20000)]
    words += [[x for x in w[:8] for _ in range(rng.randint(1, 9))] for w in words[-3000:]]
    for w in words:
        s = rng.randint(0, 6)
        assert overhang(w, 0) == conway(w)
        out = overhang(w, s)
        assert sorted(out) == sorted(conway(w))                                 # every count and value once
        assert max(k for k, _ in runs(out)) <= s + 3
        assert overhang(w, -(s + 1)) == overhang(w[::-1], s)[::-1]              # back S+1 mirrors ahead S
        assert overhang(w, -1) == [x for k, d in runs(w) for x in (d, k)]        # slip -1 says the digit first
        assert turned(circle(w, -(s + 1))) == turned(circle(w[::-1], s)[::-1])
        assert padded([x + 1 for x in w], s, plus=1) == [x + 1 for x in padded(w, s)]   # the older encoding
    print(f"{len(words)} words: slip 0 is look-and-say; every count and value is written once; no run is longer")
    print("than S + 3; digits S + 1 runs early mirror digits S runs late; the older encoding only renames digits")

    a, b, table = [1], [1], []
    while len(a) < 50000:                                                       # look-and-say and its reflection
        table.append((text(a), text(b)))
        a, b = overhang(a, 0), overhang(b, -1)
        assert a == b[::-1]
    assert table[6] == ("13112221", "12221131")
    print("slip -1 says the digit first, then how many; from 1 it gives look-and-say's words backwards")

    print("from the single symbol 1:")
    for name in (overhang, circle, padded):
        for s in range(4):
            w, lengths, first = [1], [1], ["1"]
            while len(w) < 50000 and len(lengths) < 90:
                w = name(w, s)
                lengths.append(len(w))
                first.append(text(w))
            stops = lengths[-1] < 50000
            assert stops == (name is padded and s > 0)
            end = f"stops at length {lengths[-1]}" if stops else f"length {lengths[-1]} after {len(lengths) - 1} steps"
            print(f"  {name.__name__:8} slip {s}: {', '.join(first[:7])}, ...  {end}")

    for s, blocks in ((1, ("11331222", "1122133222")), (2, ("11222133", "1133221222")), (3, ("1133113312221222",))):
        for block in blocks:
            for k in (1, 2, 3):
                w = [int(x) for x in block * k]
                assert turned(circle(w, s)) == turned(w)
                v = w
                while len(v) < 20000:                                          # the same word grows on a line
                    v = overhang(v, s)
    print("the listed blocks are loops on a circle and grow on a line\nPASSED")


if __name__ == "__main__":
    main()
