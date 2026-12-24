#!/usr/bin/env python3
"""Slipped counts on a circle and on a line: checks the elementary claims of SLIPPED_COUNTS.md.

Rule: before each run's value, write the length of the run S places ahead. On a circle "ahead" goes
round; on a line a missing run has length `missing`. `plus` is added to every count.
Standard library only; a few seconds.
"""
import random


def runs(word, circle):
    out = []
    for x in word:
        if out and out[-1][0] == x:
            out[-1][1] += 1
        else:
            out.append([x, 1])
    if circle and len(out) > 1 and out[0][0] == out[-1][0]:
        out[0][1] += out.pop()[1]
    return out


def step(word, s, circle, plus=0, missing=0):
    r, out = runs(word, circle), []
    n = len(r)
    for i in range(n):
        j = i + s
        count = r[j % n][1] if circle else (r[j][1] if 0 <= j < n else missing)
        out += [count + plus, r[i][0]]
    return out


def least_rotation(w):
    return min(w[i:] + w[:i] for i in range(len(w)))


def main():
    rng, trials, differ = random.Random(1), 20000, 0
    for _ in range(trials):
        w = [rng.randint(0, 3) for _ in range(rng.randint(1, 14))]
        s, up = rng.randint(0, 5), [x + 1 for x in w]
        for circle in (True, False):     # adding 1 to every count renames digits, ends included
            assert step(up, s, circle, plus=1) == [x + 1 for x in step(w, s, circle)]
        # one step: the same symbols whatever the slip
        assert sorted(step(w, s, True)) == sorted(step(w, 0, True))
        if s:                            # back S = mirror image of ahead S-1, exactly
            mirror = step(w[::-1], s - 1, True)[::-1]
            assert least_rotation(step(w, -s, True)) == least_rotation(mirror)
        a = b = w
        for _ in range(3):
            a, b = step(a, s, True), step(b, 0, True)
        differ += sorted(a) != sorted(b)
    assert differ > 0
    print(f"{trials} random words: +1 is a renaming; one step gives the same symbols for every slip; "
          "back S mirrors ahead S-1")
    print(f"after three steps the symbols differ from slip 0 in {differ} of them")

    print("from the single symbol 1:")
    for circle in (True, False):
        for s in range(4):
            w, lengths = [1], [1]
            while len(w) < 50000 and len(lengths) < 80:
                w = step(w, s, circle)
                lengths.append(len(w))
            frozen = lengths[-1] == lengths[-20]
            assert frozen == (not circle and s > 0)
            end = f"stops at length {lengths[-1]}" if frozen else f"reaches {lengths[-1]} after {len(lengths) - 1} steps"
            print(f"  {'circle' if circle else 'line  '} slip {s}: {', '.join(map(str, lengths[:12]))}, ...  {end}")

    # a missing run counted as 1 instead of 0 is a different rule
    for missing, grows in ((0, True), (1, False)):
        w = [0, 1, 0]
        for _ in range(60):
            w = step(w, 1, False, missing=missing)
        assert (len(w) > 1000) == grows
    print("line, slip 1, start 010: grows if a missing run counts as 0, stops at length", len(w), "if as 1")

    for s, blocks in ((1, ("11331222", "1122133222")), (2, ("11222133", "1133221222")), (3, ("1133113312221222",))):
        for b in blocks:
            for k in (1, 2, 3):
                w = [int(x) for x in b * k]
                assert least_rotation(step(w, s, True)) == least_rotation(w)
    print("the listed loops map to themselves\nPASSED")


if __name__ == "__main__":
    main()
