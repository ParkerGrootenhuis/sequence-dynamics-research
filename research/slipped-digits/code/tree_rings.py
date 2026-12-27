#!/usr/bin/env python3
"""Slipped look-and-say on a circle, S = 1, from 1, drawn as tree rings: media/tree_rings.png.

python3 tree_rings.py                  prints the runs in each ring, after checking them against the rule on the word itself
python3 tree_rings.py FILE.png [PX]    draws it, PX pixels wide (also needs Pillow)

Each ring is one step.  Each arc is one run, coloured by its digit, lighter if it is longer.  Its slice is its share of all runs
at step LAST, so everything outside an arc comes from it.  (An inserted run comes from the run before it.)
"""
import sys
from itertools import groupby

import numpy as np

S, RINGS, LAST = 1, 40, 66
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


def draw(path, px):
    from PIL import Image
    rings, starts, _ = history()
    fine = 2                                                             # each pixel is the mean of 2 x 2 points
    n = px * fine
    outer = n * .475
    inner = outer * .055
    width = (outer - inner) / (RINGS + 1)
    colour = np.array([(0, 0, 0)] + [COLOUR[d] for d in (1, 2, 3)], float)
    shade = np.array([0, .80, .92, 1.06])
    out = np.zeros((px, px, 3), np.float32)
    xs = np.arange(n) + .5 - n / 2
    for y in range(0, n, 200):
        X, Y = np.meshgrid(xs, np.arange(y, min(n, y + 200)) + .5 - n / 2)
        radius, turn = np.hypot(X, Y), (np.arctan2(X, -Y) / (2 * np.pi)) % 1
        depth = (radius - inner) / width
        ring = np.floor(depth).astype(int)
        image = np.tile(np.array(BACKGROUND, float), X.shape + (1,))
        for t in range(RINGS + 1):
            m = ring == t
            if not m.any():
                continue
            i = np.searchsorted(starts[t], turn[m], side='right') - 1
            end = np.append(starts[t][1:], 1.0)[i]
            c = colour[rings[t][0][i]] * shade[rings[t][1][i]][:, None]
            around = 2 * np.pi * radius[m]
            edge = np.minimum(turn[m] - starts[t][i], end - turn[m]) * around
            gap = (depth[m] - t > .93) | ((edge < width * .035) & ((end - starts[t][i]) * around > width * .5))
            c[gap] = BACKGROUND
            image[m] = np.minimum(c, 255)
        rows = X.shape[0] // fine
        out[y // fine:y // fine + rows] = image.reshape(rows, fine, px, fine, 3).mean(axis=(1, 3))
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(path, optimize=True)


if __name__ == '__main__':
    if len(sys.argv) > 1:
        draw(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 4000)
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
