#!/usr/bin/env python3
"""Two pictures of a pair for S = 7: media/pair_flips.svg and media/pair_melts_ice.svg.

python3 pair_pictures.py          checks the rows and that both files are up to date
python3 pair_pictures.py draw     draws both files

The pair is the one of PAIRS.md for S = 7 only, with a changing part of 8 runs.  The frozen runs in front of it (the
ice) were found by a small search.  Every step is done on the written text.
"""
import sys
from pathlib import Path

MEDIA = Path(__file__).resolve().parents[2] / "media"
S, ICE = 7, 24
FULL = {1: "#2f6fd0", 2: "#c96f0a", 3: "#2a8a55"}
PALE = {1: "#cfdef5", 2: "#f8e2c4", 3: "#cdeadb"}
INK, GREY, RED, BLUE = "#22252b", "#5b6370", "#b3261e", "#1f6f99"


def runs(text):
    return [(int(r[0]), len(r)) for r in text.split()]


A = runs("3 2 11 2 3 1 222 3 2") + runs("11 33 22 3 222") * 30
B = runs("3 1 22 1 222 3 11 3") + runs("22 3 222 11 33") * 30
CHANGING = (8, 7)                                     # in A and in B, without the first run


def step(row):
    """The next row, and the old place of each run (None if it is new).  The end that sees too little is left out."""
    text = [(row[S][1], None)]                        # the count that ends up before the first digit
    for i in range(len(row) - S - 1):
        text += [(row[i][0], i), (row[i + S + 1][1], None)]
    out, i = [], 0
    while i < len(text):
        j = i
        while j < len(text) and text[j][0] == text[i][0]:
            j += 1
        out.append((text[i][0], j - i, next((p for _, p in text[i:j] if p is not None), None)))
        i = j
    if out[0][2] is None:                             # it belongs behind the run before the first one
        out = out[1:]
    return [r[:2] for r in out[:-1]], [r[2] for r in out[:-1]]


def frozen(row, i):
    v, k = row[i]
    a, c = row[i + S][1], row[i + S + 1][1]
    return k == 1 + (a == v) + (c == v) and c in (v, row[i + 1][0])


def with_ice(row, n):
    """n runs in front of the row, all frozen."""
    if n == 0:
        return row
    for v in (2, 1, 3):
        if v != row[0][0] and row[S][1] in (v, row[0][0]):
            found = with_ice([(v, 1 + (row[S - 1][1] == v) + (row[S][1] == v))] + row, n - 1)
            if found:
                return found
    return None


class Svg:
    def __init__(self, width, height, title, words):
        self.out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" '
                    f'font-family="DejaVu Sans, Verdana, Arial, sans-serif">', f"<title>{title}</title>",
                    f"<desc>{words}</desc>", f'<rect width="{width}" height="{height}" fill="#ffffff"/>']

    def text(self, x, y, words, size, fill=INK, anchor="start", bold=False):
        weight = ' font-weight="bold"' if bold else ""
        self.out.append(f'<text x="{x:g}" y="{y:g}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{weight}>{words}</text>')

    def box(self, x, y, w, h, fill, line="none", width=0, r=6):
        self.out.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" fill="{fill}" stroke="{line}" stroke-width="{width}"/>')

    def path(self, d, line, width, more=""):
        self.out.append(f'<path d="{d}" fill="none" stroke="{line}" stroke-width="{width}"{more}/>')

    def brace(self, a, b, y, words, fill, size):
        self.path(f"M{a:g} {y + 9:g}V{y:g}H{b:g}V{y + 9:g}", fill, 2)
        self.text((a + b) / 2, y - 9, words, size, fill, "middle")

    def run(self, x, y, w, h, run, kind, size):
        v, k = run
        fill, line, ink = {"ice": ("#ffffff", "#a9d5ec", BLUE), "pale": (PALE[v], "none", "#4b5563"),
                           "full": (FULL[v], "none", "#ffffff")}[kind]
        self.box(x + 2, y, w - 4, h, fill, line, 1.2, 5)
        self.text(x + w / 2, y + h / 2 + size * .36, str(v) * k, size if k < 3 else size * .85, ink, "middle", kind == "full")

    def done(self):
        return "\n".join(self.out + ["</svg>", ""])


def flips(ice):
    rows, origin = [A], [None]
    for _ in range(4):
        row, old = step(rows[-1])
        rows.append(row)
        origin.append(old)
    for t, row in enumerate(rows):
        assert row[:60] == (B if t % 2 else A)[:60]
    differ = [p for p in range(S + 1) if A[p][1] != B[p][1]]
    assert differ == [4, 6]
    c, h, gap, left, top, n = 54, 58, 128, 330, 185, 17
    x, y = (lambda p: left + p * c), (lambda t: top + t * gap)
    g = Svg(left + n * c + 60, 950, "A row that flips between A and B for ever, slip 7",
            "Five rows of coloured boxes, A, B, A, B, A. On the left of the first row stand frozen runs, the ice. In each step "
            "two or three new runs appear in the changing part and push the frozen tail to the right. A comparison of the "
            "sizes of the first eight boxes shows that two of them differ.")
    g.text(30, 46, "A row that flips between A and B for ever (slip 7)", 29, bold=True)
    g.text(30, 78, "Each box is one run, with its digits written out. Full color: changing. Pale: frozen. Lines: where each run goes.", 17, GREY)
    g.text(30, 102, "Red: the size of the box differs in A and B.", 17, GREY)
    for t in range(1, 5):
        for p in range(n):
            q = origin[t][p]
            if q is not None and q < n:
                still = p > CHANGING[t % 2] and q > CHANGING[(t - 1) % 2]
                g.path(f"M{x(q) + c / 2:g} {y(t - 1) + h:g}L{x(p) + c / 2:g} {y(t):g}", "#c3c8d0" if still else "#7d8592", 1.5 if still else 2.2)
    for t, row in enumerate(rows):
        for p in range(n):
            g.run(x(p), y(t), c, h, row[p], "full" if p <= CHANGING[t % 2] else "pale", 19)
            if p in differ:
                g.box(x(p) + 2, y(t), c - 4, h, "none", RED, 4, 5)
            if t and origin[t][p] is None:
                g.box(x(p) + 7, y(t) - 23, c - 14, 18, "#ffffff", r=0)
                g.text(x(p) + c / 2, y(t) - 8, "new", 14, RED, "middle", True)
        g.text(30, y(t) + h / 2 + 6, f"step {t}", 17, GREY)
        g.text(x(0) - 14 if t else 125, y(t) + h / 2 + 11, "AB"[t % 2], 31, INK, "end", True)
        g.text(x(n) + 8, y(t) + h / 2 + 6, "…", 24, GREY)
    g.box(x(-3) - 4, top - 6, 3 * c + 4, h + 12, "#dff1fb", "#7cc0e4", 2, 8)
    for i in range(3):
        g.run(x(i - 3) - 2, top, c, h, ice[ICE - 3 + i], "ice", 19)
    g.text(x(-3) - 12, top + h / 2 + 6, "…", 24, BLUE, "end")
    for i, words in enumerate(("Only drawn at", "step 0: it melts", "from step 1 on.")):
        g.text(x(-3), top + h + 32 + 21 * i, words, 15, BLUE)
    g.brace(x(-3), x(0) - 6, top - 20, "ice", BLUE, 17)
    g.brace(x(0) + 2, x(1) - 2, top - 20, "first run", INK, 15)
    g.brace(x(1) + 2, x(9) - 2, top - 20, "changing part (8 runs in A, 7 in B)", INK, 17)
    g.brace(x(9) + 2, x(n) - 2, top - 20, "frozen tail, for ever: only pushed right", GREY, 17)
    low = y(4) + h + 52
    g.text(x(0), low, "Now compare only the sizes (how many digits are in each box):", 18, bold=True)
    for j, (words, row) in enumerate((("size in A", A), ("size in B", B))):
        g.text(x(0) - 14, low + 42 + 32 * j, words, 16, INK, "end")
        for p in range(S + 1):
            g.text(x(p) + c / 2, low + 42 + 32 * j, row[p][1], 22, RED if p in differ else INK, "middle", True)
    for p in range(S + 1):                            # drawn, as not every font has these two signs
        m, z = x(p) + c / 2, low + 98
        if p in differ:
            g.path(f"M{m - 7:g} {z - 7:g}L{m + 7:g} {z + 7:g}M{m + 7:g} {z - 7:g}L{m - 7:g} {z + 7:g}", RED, 3.5)
            g.box(x(p) + 5, low + 16, c - 10, 98, "none", RED, 3, 3)
        else:
            g.path(f"M{m - 8:g} {z:g}L{m - 2:g} {z + 7:g}L{m + 9:g} {z - 8:g}", FULL[3], 3.5)
    for j, words in enumerate(("The ice depends on these sizes, and never on", "the digits. For a wait all of them must match.", "Two do not, so this is not a wait.")):
        g.text(x(S + 1) + 24, low + 42 + 27 * j, words, 17)
    return g.done()


def melts(first):
    rows = [first]
    for _ in range(3):
        rows.append(step(rows[-1])[0])
    size = []
    for row in rows:
        size.append(next(i for i in range(len(row)) if not frozen(row, i)))
    change = [None] + [next(i for i in range(60) if rows[t][i][1] != rows[t - 1][i][1]) for t in (1, 2, 3)]
    assert size == [24, 20, 13, 5]
    for t in (1, 2, 3):                               # the ice ends S + 1 places before the first size that changed
        assert size[t] == change[t] - S - 1 and rows[t][:size[t]] == first[:size[t]]
    c, h, gap, left, n = 34, 50, 118, 110, ICE + 15
    g = Svg(left + n * c + 50, 1270, "The same ice melting, seen in two ways, slip 7",
            "Two groups of four rows with the same runs. In the first the block of ice stays in place and gets shorter from the "
            "right: 24, 20, 13 and 5 runs. In the second the ice slides 7 places to the right in each step, and its right end "
            "stays almost in the same place.")
    g.text(30, 46, "The same ice melting, seen in two ways (slip 7)", 29, bold=True)
    g.text(30, 78, "Blue block: the ice. Pale: frozen too, but not part of the ice. Full color: not frozen.", 17, GREY)
    g.text(30, 102, "Red box: the first box from the left whose size has just changed.", 17, GREY)
    for part, (top, shift, words) in enumerate(((225, 0, "1. Digits held still: the ice stays put, and the melting edge moves left"),
                                                (795, S, "2. Counts held still: the ice slides right, into the melting edge"))):
        x, y = (lambda p: left + p * c), (lambda t: top + t * gap)
        g.text(30, top - 78, words, 21, bold=True)
        if part:
            edge = [S * t + size[t] for t in range(4)]
            assert edge == [24, 27, 27, 26]
            g.path(f"M{x(27):g} {y(1) - 34:g}V{y(3) + h + 10:g}", RED, 2.5, ' stroke-dasharray="8 6"')
            g.text(x(27) + 10, y(1) - 18, "the melting edge stays almost here", 15, RED, bold=True)
        for t, row in enumerate(rows):
            o = shift * t
            g.box(x(o) - 3, y(t) - 6, size[t] * c + 5, h + 12, "#dff1fb", "#7cc0e4", 2, 8)
            for p in range(n - o):
                g.run(x(o + p), y(t), c, h, row[p], "ice" if p < size[t] else "pale" if frozen(row, p) else "full", 14)
            g.text(30, y(t) + h / 2 + 6, f"step {t}", 17, INK, bold=True)
            g.text(x(n) + 6, y(t) + h / 2 + 6, "…", 22, GREY)
            if t:
                g.text(x(o), y(t) - 14, f"ice: {size[t]} runs", 16, BLUE, bold=True)
                q = o + change[t]
                g.box(x(q) + 2, y(t), c - 4, h, "none", RED, 4, 5)
                if part:
                    g.path(f"M{x(o - S) + 8:g} {y(t) + h / 2:g}H{x(o) - 14:g}m-10 -7l10 7l-10 7", BLUE, 2.5)
                    g.text(x(o) - S * c / 2, y(t) + h / 2 - 10, "7 places", 15, BLUE, "middle")
                else:
                    a, b = x(size[t]) + c / 2, x(q) + c / 2
                    g.path(f"M{a:g} {y(t) - 5:g}Q{(a + b) / 2:g} {y(t) - 52:g} {b:g} {y(t) - 6:g}m-12 -3l12 3l-3 -12", RED, 2.5)
                    g.text(b + 14, y(t) - 14, f"depends on this size: it was {rows[t - 1][change[t]][1]}, now {row[change[t]][1]}", 15, RED, bold=True)
        g.brace(x(0), x(ICE) - 3, top - 20, "ice: 24 runs", BLUE, 16)
        g.brace(x(ICE) + 2, x(ICE + 9) - 2, top - 20, "the row that flips", INK, 16)
        g.brace(x(ICE + 9) + 2, x(n) - 2, top - 20, "its frozen tail", GREY, 16)
    g.text(30, 1240, "In both views each run needs the sizes 7 and 8 places further right. So the ice depends on the row that flips, not the other way round.", 16.5)
    return g.done()


if __name__ == "__main__":
    ice = with_ice(A, ICE)
    assert all(frozen(ice, i) for i in range(ICE)) and not frozen(ice, ICE)
    for name, svg in (("pair_flips.svg", flips(ice)), ("pair_melts_ice.svg", melts(ice))):
        if sys.argv[1:] == ["draw"]:
            (MEDIA / name).write_text(svg, encoding="utf-8", newline="\n")
        assert (MEDIA / name).read_text(encoding="utf-8") == svg, f"{name} is not up to date"
        print(name, "is up to date")