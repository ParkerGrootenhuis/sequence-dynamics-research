"""alpha = 2m - 1/2 from many random starts. About a minute on 8 processes."""
from fractions import Fraction
from multiprocessing import Pool
import numpy as np
from rule import runs, step


def many(a):
    al, circ, seed = a
    rng = np.random.default_rng([seed, int(Fraction(al) * 2) + 50, circ])
    w = rng.integers(1, rng.integers(3, 6), int(rng.integers(5, 401)))
    L = []
    while len(w) < 1e6 and len(L) < 90:
        L.append(len(w))
        w = step(w, al, circ)
    return al, circ, (L[-1] / L[-9]) ** .125 if L[-1] > 1e5 else None


def larger(a):
    m, seed, circ, n = a
    rng = np.random.default_rng([m + 50, seed])
    w = rng.integers(1, 4, n)
    L = []
    while len(w) < 1.2e7 and len(L) < 600:
        L.append(len(w))
        share = ((w[1:] != 1) & (w[:-1] != 1)).mean()
        w = step(w, Fraction(4 * m - 1, 2), circ, seed % 2)
    return m, circ, (L[-1] / L[-9]) ** .125, share


if __name__ == "__main__":
    A = ("-1/2", "3/2", "-5/2")
    M = (0, 1, 2, 3, 4, 6, -1, -2)
    with Pool(8) as p:
        R = p.map(many, [(al, c, s) for al in A for c in (False, True) for s in range(100)], chunksize=5)
        Q = p.map(larger, [(m, s, c, n) for m in M for c, n in ((True, 3000), (False, 5)) for s in range(8)], chunksize=1)
    print("100 random starts of 5 to 400 symbols each; growth per step over the last 8 steps below a million symbols")
    for al in A:
        for c in (False, True):
            r = [g for a, b, g in R if a == al and b == c]
            g = [x for x in r if x]
            print(f"  {al:>4} {'circle' if c else 'line  '}  {len(g)} of {len(r)} grew, by {min(g):.5f} to {max(g):.5f}")
    print("eight starts each, up to 12 million symbols: growth over the last 8 steps, and the share of neighbours without a 1")
    for m in M:
        for c in (True, False):
            r = [x for x in Q if x[0] == m and x[1] == c]
            print(f"  {2 * m - .5:5.1f} {'circle from 3000 symbols' if c else 'line from 5 symbols     '}  "
                  f"{min(x[2] for x in r):.4f} to {max(x[2] for x in r):.4f}   {min(x[3] for x in r):.4f} to {max(x[3] for x in r):.4f}")