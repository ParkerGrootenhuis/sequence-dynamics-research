#!/usr/bin/env python3
"""All roots of the growth polynomials of slipped look-and-say, slips 0, 1 and 2: found, proved and drawn.

python3 roots_pictures.py 0 1          prints the counts, and checks every dot in ../media/roots_slip_0.svg and roots_slip_1.svg
python3 roots_pictures.py draw 0 1 2   prints the counts and draws the pictures again

Needs numpy and python-flint.  Slips 0 and 1 take seconds; slip 2 takes 1.5 minutes on 24 threads.

Finding: the Ehrlich-Aberth iteration, all roots at once.  Proof: H has a root within n |H(z)/H'(z)| of any point z.  These radii are
computed with ball arithmetic, so rounding is included.  If the n discs are disjoint, each holds exactly one root.
"""
import csv, json, lzma, math, multiprocessing, os, re, sys
os.environ.setdefault("OMP_NUM_THREADS", "1")
import flint
import numpy as np
from polynomials import RESEARCH, cyclotomic, load

MEDIA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "media")
BITS = {0: 600, 1: 1800, 2: 2600}
DOT = {0: 20, 1: 11, 2: 6}                  # diameter; the unit circle has radius 1000


def polynomial(slip):
    """Leading coefficient first."""
    if slip == 0:                           # Conway's: nc-closure/code/toward_side.py proves that left-only has the same one
        rows = list(csv.reader(open(os.path.join(RESEARCH, "nc-closure", "data", "toward", "left_only.csv"))))[1:]
        H = [int(r[1]) for r in rows]
    elif slip == 1:
        H = load("right_only")
    else:
        P = json.loads(lzma.open(os.path.join(RESEARCH, "slipped-digits", "data", "exact", "P_run_after_next.json.xz")).read())
        q, r = divmod(flint.fmpz_poly(P[::-1]), flint.fmpz_poly(cyclotomic(5)))
        assert r == 0
        H = [int(c) for c in q.coeffs()][::-1]
    assert H[0] == 1 and len(H) - 1 == {0: 71, 1: 1757, 2: 13697}[slip]
    return H


def ratio(z):
    z = flint.acb(z[0], z[1])
    return P(z) / D(z)


def step(z):
    w = ratio(z)
    return float(w.real.mid()), float(w.imag.mid())


def radius(z):
    return float((P.degree() * ratio(z).abs_upper()).mid()) * (1 + 1e-9) + 1e-300


def first_guess(H):
    """Points on circles whose radii come from the sizes of the coefficients (the Newton polygon)."""
    n = len(H) - 1
    size = [math.log2(abs(c)) if c else -math.inf for c in reversed(H)]
    hull = []
    for k in range(n + 1):
        if size[k] == -math.inf:
            continue
        while len(hull) > 1 and (size[hull[-1]] - size[hull[-2]]) * (k - hull[-2]) <= (size[k] - size[hull[-2]]) * (hull[-1] - hull[-2]):
            hull.pop()
        hull.append(k)
    z = []
    for i, (p, q) in enumerate(zip(hull, hull[1:])):
        r = 2 ** ((size[p] - size[q]) / (q - p))
        z += [r * np.exp(1j * (2 * math.pi * j / (q - p) + .7 + .37 * i)) for j in range(q - p)]
    return np.array(z)


def roots(slip):
    """Every root to about 15 digits, largest first, and a proved radius for each."""
    global P, D
    H = polynomial(slip)
    n = len(H) - 1
    flint.ctx.prec = BITS[slip]
    P = flint.acb_poly(flint.fmpz_poly(H[::-1]))
    D = P.derivative()
    z, live = first_guess(H), np.ones(n, bool)
    with multiprocessing.get_context("fork").Pool(min(os.cpu_count(), 24)) as pool:
        for _ in range(200):
            i = np.flatnonzero(live)
            if not len(i):
                break
            newton = np.array([complex(*w) for w in pool.map(step, [(z[j].real, z[j].imag) for j in i], chunksize=8)])
            push = np.empty(len(i), complex)
            for a in range(0, len(i), 500):
                d = z[i[a:a + 500], None] - z[None, :]
                d[np.arange(len(d)), i[a:a + 500]] = 1
                push[a:a + 500] = (1 / d).sum(axis=1) - 1
            move = newton / (1 - newton * push)
            z[i] -= move
            live[i] = np.abs(move) > 1.6e-15 * np.abs(z[i])
        rad = np.array(pool.map(radius, [(w.real, w.imag) for w in z], chunksize=8))
    order = np.argsort(-np.abs(z))
    return z[order], rad[order]


def prove(z, rad):
    """The discs are disjoint, and none touches the unit circle."""
    assert np.isfinite(rad).all() and rad.max() < 1e-9
    o = np.argsort(z.real)
    x = z.real[o]
    for a in range(len(z)):
        b = a + 1
        while b < len(z) and x[b] - x[a] < 1e-6:
            assert abs(z[o[a]] - z[o[b]]) > 1.001 * (rad[o[a]] + rad[o[b]]) + 1e-15
            b += 1
    assert (np.abs(np.abs(z) - 1) > rad + 1e-15).all()


def draw(slip, z, path):
    dots = sorted((round(1000 * w.real, 1) + 0.0, round(-1000 * w.imag, 1) + 0.0) for w in z[1:])
    x = 1000 * z[0].real
    with open(path, "w", newline="\n") as f:
        f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="-1400 -1400 2800 2800" font-family="Helvetica, Arial, sans-serif">\n'
                f"<title>The {len(z):,} roots of the growth polynomial of look-and-say with slip {slip}</title>\n"
                '<rect x="-1400" y="-1400" width="2800" height="2800" fill="#0d0f18"/>\n'
                '<circle r="1000" fill="none" stroke="#1c768f" stroke-width="4"/>\n'
                f'<path stroke="#f4e8cd" stroke-width="{DOT[slip]}" stroke-linecap="round" d="'
                + "".join(f"M{a:g} {b:g}h0" for a, b in dots) + '"/>\n'
                f'<circle cx="{x:.1f}" cy="0" r="{max(14, DOT[slip])}" fill="#e85430"/>\n'
                f'<text x="{x:.1f}" y="82" text-anchor="middle" font-size="52" fill="#e85430">{z[0].real:.4f}</text>\n</svg>\n')


def check(z, path):
    """The picture has one dot for each root, in the right place."""
    svg = open(path).read()
    dots = np.array([complex(float(a), -float(b)) for a, b in re.findall(r"M(\S+) (\S+?)h0", svg)]
                    + [complex(float(re.search(r'cx="(\S+?)"', svg)[1]), 0)]) / 1000
    assert len(dots) == len(z)
    left = set(range(len(z)))
    for w in dots:                          # each root is used once
        near = [i for i in np.flatnonzero(np.abs(z - w) < 1e-4) if i in left]
        assert near, w
        left.remove(near[0])


if __name__ == "__main__":
    names = sys.argv[1:]
    for slip in [int(s) for s in names if s != "draw"]:
        z, rad = roots(slip)
        prove(z, rad)
        path = os.path.join(MEDIA, f"roots_slip_{slip}.svg")
        if "draw" in names:
            draw(slip, z, path)
        check(z, path)
        m = np.abs(z)
        print(f"slip {slip}: {len(z)} roots, {(m > 1).sum()} outside the unit circle, {(m < 1).sum()} inside, "
              f"{(np.abs(z.imag) <= rad).sum()} real; largest {m[0]:.12f}, next {m[1]:.12f}, smallest {m[-1]:.6f}", flush=True)
