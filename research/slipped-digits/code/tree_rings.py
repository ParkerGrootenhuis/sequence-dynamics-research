#!/usr/bin/env python3
"""Slipped look-and-say on a circle, S = 1, from 1, drawn as tree rings: media/tree_rings.svg.

python3 tree_rings.py                  prints the runs in each ring, after checking them against the rule on the word itself
python3 tree_rings.py FILE.svg         draws it

Each ring is one step.  Each arc is one run, coloured by its digit, lighter if it is longer.  Its slice is its share of all runs
at step LAST, so everything outside an arc comes from it.  (An inserted run comes from the run before it.)
"""
import sys
from itertools import groupby

import numpy as np

S, RINGS, LAST = 1, 40, 66
SHADE = {1: .80, 2: .92, 3: 1.06}
BACKGROUND = (13, 15, 24)
COLOUR = {1: (244, 232, 205), 2: (232, 84, 48), 3: (28, 118, 143)}      # cream, orange, teal


def history():
    """Digits and lengths of each ring, and where each run's slice begins (0 to 1)."""
    # 1 becomes 11 and then 21.  A circle with a single run is its own neighbour, so these two steps are written out:
    # the run of 1s stays, and the 2 is inserted behind it.
    one = np.array([1])
    rings, moves = [(one, one), (one, np.array([2]))], [np.array([0]), np.array([0])]
    v, k = np.array([1, 2]), np.array([1, 1])
    for _ in range(LAST - 2):
        rings.append((v, k))
        n, a, b = len(v), np.roll(k, -S), np.roll(k, -S - 1)
        inserts = (b != v) & (b != np.roll(v, -1))
        place = np.arange(n) + np.concatenate(([0], np.cumsum(inserts)[:-1]))
        nv, nk = np.empty((2, n + int(inserts.sum())), np.int64)
        nv[place], nk[place] = v, 1 + (a == v) + (b == v)
        nv[place[inserts] + 1], nk[place[inserts] + 1] = b[inserts], 1
        moves.append(place)
        v, k = nv, nk
    first, starts = np.arange(len(v)), []
    for place in reversed(moves):
        first = first[place]
        starts.append(first / len(v))
    return rings, starts[::-1], len(v)


def draw(path, size=4000):
    """One path for each digit and length.  Wide arcs get a thin gap at both sides, narrow ones overlap a little instead."""
    rings, starts, _ = history()
    outer = size * .475
    inner = outer * .055
    width = (outer - inner) / (RINGS + 1)
    paths = {(d, k): [] for d in COLOUR for k in SHADE}
    for t in range(RINGS + 1):
        r0 = inner + t * width
        r1 = r0 + .93 * width
        for v, k, a, b in zip(*rings[t], starts[t], np.append(starts[t][1:], 1.0)):
            around = 2 * np.pi * (r0 + r1) / 2
            inset = .035 * width / around if (b - a) * around > .5 * width else -.2 / around
            a, b = max(a + inset, 0), min(b - inset, 1)
            turns = np.linspace(a, b, int((b - a) / .2) + 2)      # long arcs in short pieces, or rounding would shift them
            s, c = np.sin(2 * np.pi * turns), np.cos(2 * np.pi * turns)
            there = [f"{r1 * p:.1f} {-r1 * q:.1f}" for p, q in zip(s, c)]
            back = [f"{r0 * p:.1f} {-r0 * q:.1f}" for p, q in zip(s[::-1], c[::-1])]
            paths[int(v), int(k)].append(
                f"M{there[0]}" + "".join(f"A{r1:.1f} {r1:.1f} 0 0 1 {q}" for q in there[1:]) +
                f"L{back[0]}" + "".join(f"A{r0:.1f} {r0:.1f} 0 0 0 {q}" for q in back[1:]) + "Z")
    with open(path, "w", newline="\n") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-size // 2} {-size // 2} {size} {size}">\n'
                f"<title>Slipped look-and-say, slip {S}, from 1 on a circle, as tree rings</title>\n"
                f'<rect x="{-size // 2}" y="{-size // 2}" width="{size}" height="{size}" fill="rgb{BACKGROUND}"/>\n')
        for (d, k), arcs in paths.items():
            fill = tuple(min(255, round(c * SHADE[k])) for c in COLOUR[d])
            f.write(f'<path fill="rgb{fill}" d="{"".join(arcs)}"/>\n')
        f.write("</svg>\n")

if __name__ == '__main__':
    if len(sys.argv) > 1:
        draw(sys.argv[1])
    else:
        rings, starts, last = history()
        word = "1"
        for v, k in rings[:RINGS + 1]:
            while len(set(word)) > 1 and word[0] == word[-1]:
                word = word[1:] + word[0]
            runs = [(int(c), len(list(g))) for c, g in groupby(word)]
            ours = list(zip(v.tolist(), k.tolist()))
            assert len(runs) == len(ours) and any(ours[i:] + ours[:i] == runs for i in range(len(ours)))
            word = "".join(str(runs[(i + S) % len(runs)][1]) + str(runs[i][0]) for i in range(len(runs)))
        print("runs in each ring:", *[len(v) for v, _ in rings[:RINGS + 1]])
        print("runs at step", LAST, "in all:", last)
