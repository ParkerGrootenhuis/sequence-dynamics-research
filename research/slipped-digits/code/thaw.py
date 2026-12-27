#!/usr/bin/env python3
"""A long frozen stretch inside a growing circle: does it last?

A block that slip S maps to itself (up to rotation) is repeated 60 times, and a short random word is put in the gap of the
circle. The stretch is then followed until fewer than 5 blocks are left. The growing part soon gets too long to keep, but
it is not needed: a new symbol depends only on runs from its own place to S places ahead, so the symbols near the two edges of
the stretch determine the same symbols one step later. The program keeps 400 symbols on either side and drops the rest. As a
check, it first compares the length of the stretch with the whole circle for as long as that has at most 60,000 symbols.
Standard library only; about ten seconds. An argument sets the number of words per block (12). With the word "more" after it
the program tests other loops from loops.py: the rest of those for S = 2, and all others with up to 12 runs for S = 3.
"""
import random
import sys
from collections import Counter

BLOCKS = {1: ["11331222", "1122133222"], 2: ["11222133", "1133221222"], 3: ["1133113312221222"]}
MORE = {2: ["1122212233", "1122232233", "1133223222"],
        3: ["1122233122", "1133113312223222", "112233112332221222", "112233112332223222"]}
if sys.argv[2:] == ["more"]:
    BLOCKS = MORE
COPIES, SIDE = 60, 400
TRIALS = int(sys.argv[1]) if len(sys.argv) > 1 else 12


def runs(w):
    r = []
    for x in w:
        if r and r[-1][1] == x:
            r[-1][0] += 1
        else:
            r.append([1, x])
    return r


def circle(w, S):
    r = runs(w)
    if len(r) > 1 and r[0][1] == r[-1][1]:
        r[0][0] += r.pop()[0]
    return "".join(str(r[(i + S) % len(r)][0]) + r[i][1] for i in range(len(r)))


def middle(w, S):
    """One step of a part of a longer word, without the ends that depend on symbols outside it."""
    r = runs(w)
    return "".join(str(r[i + S][0]) + r[i][1] for i in range(1, len(r) - S - 1))


def stretch(w, B):
    """The longest stretch of w that repeats the block B."""
    p, best, start = len(B), (0, 0), None
    for i in range(p, len(w)):
        if w[i] == w[i - p] and w[i - p + 1:i + 1] in B + B:
            if start is None:
                start = i - p
            if i + 1 - start > best[1] - best[0]:
                best = (start, i + 1)
        else:
            start = None
    return best


def trim(w, B):
    a, b = stretch(w, B)
    return w[max(0, a - SIDE):b + SIDE], b - a


random.seed(2026)
for S, blocks in BLOCKS.items():
    for B in blocks:
        assert circle(B, S) in B + B
        rates, slowest, compared = Counter(), None, 0
        for trial in range(TRIALS):
            gap = "".join(random.choice("123") for _ in range(random.randint(1, 9)))
            w = B * COPIES + gap
            while len(w) < COPIES * len(B) + 900:
                w = circle(w, S)
            a, b = stretch(w + w, B)
            turn = (b + (len(w) - (b - a)) // 2) % len(w)            # start the word in the middle of the growing part
            w = w[turn:] + w[:turn]
            part, n = trim(w, B)
            lengths = [n]
            while lengths[-1] >= 5 * len(B):
                assert len(lengths) < 1000 and lengths[-1] < 2 * COPIES * len(B), "this stretch does not melt"
                if w:
                    w = circle(w, S) if len(w) <= 60000 else ""
                part, n = trim(middle(part, S), B)
                lengths.append(n)
                if w and n < len(w) // 2:
                    a, b = stretch(w + w[:len(w) // 2], B)
                    assert b - a == n, "the edges alone do not agree with the whole circle"
                    compared += 1
            half = lengths[len(lengths) // 2:]
            rate = (half[0] - half[-1]) / (len(half) - 1)
            rates[f"{rate:.1f}"] += 1
        listed = ", ".join(f"{r} ({c})" for r, c in sorted(rates.items(), key=lambda q: float(q[0])))
        print(f"slip {S}, block {B}: all {TRIALS} melted; symbols lost per step (how often): {listed}; {compared} lengths compared")
print("PASSED: every stretch melted")
