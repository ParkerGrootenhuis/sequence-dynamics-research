#!/usr/bin/env python3
"""The picture of a frozen stretch that melts, media/melting.png.

python3 melting_picture.py              prints, for each step, the runs in the circle and where the long frozen stretch lies
python3 melting_picture.py FILE.png     draws it (needs numpy and matplotlib)

The start was picked from random circles because its stretch waits for 6 steps, the longest wait there is for S = 1.
"""
import sys

START = "11121122122332221133122211331222113312221122133222113312221133211132322"
S, STEPS, LEFT, RIGHT = 1, 42, -58, 42


def runs(word):
    out = []
    for c in map(int, word):
        if out and out[-1][0] == c:
            out[-1][1] += 1
        else:
            out.append([c, 1])
    assert out[0][0] != out[-1][0]
    return [(v, k, i) for i, (v, k) in enumerate(out)]


def step(r, fresh):
    """One step on the circle, and which runs of the old circle are frozen.  The third entry of a run is its name."""
    n, new, frozen = len(r), [], []
    for i, (v, k, name) in enumerate(r):
        a, b = r[(i + S) % n][1], r[(i + S + 1) % n][1]
        length = 1 + (a == v) + (b == v)
        inserts = b not in (v, r[(i + 1) % n][0])
        frozen.append(length == k and not inserts)
        new.append((v, length, name))
        if inserts:
            new.append((b, 1, next(fresh)))
    return new, frozen


def history():
    """For each step: place of the first run of the stretch, its length, runs in the circle, and the row to draw."""
    r, fresh, place = runs(START), iter(range(10 ** 6, 10 ** 9)), None
    for _ in range(STEPS):
        new, frozen = step(r, fresh)
        n, best = len(r), None
        for i in range(n):
            if frozen[i] and not frozen[i - 1]:
                j = 0
                while frozen[(i + j) % n]:
                    j += 1
                names = [r[(i + a) % n][2] for a in range(j)]
                if (place is None or any(q in place for q in names)) and (best is None or j > best[1]):
                    best = (i, j, names)
        i, j, names = best
        first = 0 if place is None else next(place[q] - a for a, q in enumerate(names) if q in place)
        place = {q: first + a for a, q in enumerate(names)}          # a frozen run keeps its place in the picture
        before = (n - j) // 2
        row = [0] * (RIGHT - LEFT)
        for a in range(-before, n - before):
            if LEFT <= first + a < RIGHT:
                row[first + a - LEFT] = 1 if 0 <= a < j else 2 if frozen[(i + a) % n] else 3
        yield first, j, n, row
        r = new


def draw(rows, path):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.patheffects as pe
    import matplotlib.pyplot as plt
    import numpy as np
    from matplotlib.colors import ListedColormap
    from matplotlib.patches import Patch
    ink, soft, white = '#191919', '#666666', '#ffffff'
    A = np.array([row for *_, row in rows])
    H = len(A)
    fig, ax = plt.subplots(figsize=(10, 10.2), dpi=170)
    fig.patch.set_facecolor(white)
    ax.pcolormesh(np.arange(LEFT, RIGHT + 1), np.arange(H + 1) - .5, A, vmin=0, vmax=3, edgecolors=white, linewidth=.45,
                  cmap=ListedColormap([white, '#257de0', '#b6d5f8', '#f47230']))
    ax.set_xlim(LEFT, RIGHT + 25)
    ax.invert_yaxis()
    ax.set_xticks([])
    ax.set_yticks(range(0, H, 5))
    ax.tick_params(colors=soft, length=0, labelsize=11)
    ax.set_ylabel('Step (time runs down)', color=soft, fontsize=12)
    for s in ax.spines.values():
        s.set_visible(False)

    def note(text, t, side, x):
        edge = rows[t][0] + (rows[t][1] if side == 'right' else 0)
        ax.annotate(text, xy=(edge, t), xytext=(x, t), ha='left', va='center', fontsize=11.5, color=ink,
                    arrowprops=dict(arrowstyle='-', color=ink, lw=1.4, shrinkB=0,
                                    path_effects=[pe.Stroke(linewidth=4.5, foreground=white), pe.Normal()]))
    note('It grows\non the left', 3, 'left', LEFT + 6)
    note('The right end\nwaits for 6 steps …', 3, 'right', RIGHT + 3)
    note('… then it melts\nfrom the right', 14, 'right', RIGHT + 3)
    note('It melts faster\nthan it grows', 30, 'right', RIGHT + 3)
    fig.text(.075, .965, 'A frozen stretch melts', fontsize=19, color=ink, weight='bold')
    fig.text(.075, .923, 'Slipped look-and-say, S = 1, on a circle. Each cell is one run. Each row is one step later. After step 8 '
             'the circle\nis too long for the picture, so only the part around the stretch is shown.', fontsize=11, color=soft)
    fig.legend(handles=[Patch(color='#257de0', label='The long frozen stretch'), Patch(color='#b6d5f8', label='Other frozen runs'),
                        Patch(color='#f47230', label='Active runs')], loc='upper left', bbox_to_anchor=(.066, .918), ncol=3,
               frameon=False, fontsize=11, labelcolor=soft, handlelength=1, handleheight=1)
    fig.subplots_adjust(left=.085, right=.985, top=.88, bottom=.02)
    fig.savefig(path)


if __name__ == '__main__':
    rows = list(history())
    if len(sys.argv) > 1:
        draw(rows, sys.argv[1])
    else:
        print("step, runs in the circle, runs in the stretch, place of its first run, place behind its last run")
        for t, (first, j, n, _) in enumerate(rows):
            print(t, n, j, first, first + j)
