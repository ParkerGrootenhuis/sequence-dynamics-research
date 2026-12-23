#!/usr/bin/env python3
"""The two rules that look towards the side their count is written on: exact growth polynomials.

  left-only   writes (length of the previous run + 1, value)        look-and-say in disguise
  left+self   writes (length of the previous run + this one, value)

Usage: python3 research/nc-closure/code/toward_side.py          (needs numpy, scipy, sympy)

 1. Each rule's grammar is built with the ordinary cuts of ../../nc4/code/ncgen2.py from the seeds
    121 and 112, and compared with the real sequence. The characteristic polynomial of its dominant
    component is computed exactly and factored over the integers. The factor whose largest root is
    the growth constant must be the polynomial in data/toward/, for both seeds.
 2. The same is done for ordinary look-and-say from the seed 1. Its polynomial, of degree 71, must
    equal left-only's.
 3. Why: for a word with runs v1^k1 ... vn^kn, left-only writes 1 v1 (k1+1) v2 (k2+1) ... vn, and
    left+self writes k1 v1 (k1+k2) v2 (k2+k3) ... vn. Checked on random words. So left-only is
    look-and-say with the value written first and every count one larger, except at the ends.
Written for this repository."""
import collections, csv, os, random, sys
import numpy as np, scipy.sparse as sp
from scipy.sparse.csgraph import connected_components
from sympy import Matrix, Poly, symbols
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import seeded
x = symbols("x")


def growth_polynomial(weights, d, seed):
    nc = seeded.load(seed); rule = nc.Rule(weights, d, "fv"); word, gen, _ = nc.simulate(rule)
    lib = nc.census(rule, word, samples=30000, h=36, cap=160, win=16); g = nc.Grammar(rule, lib)
    states, edges, closed = g.graph(); assert closed and g.verify(min(gen, 40))
    n = len(states); M = np.zeros((n, n), dtype=int)
    for i, e in enumerate(edges):
        for j, c in e.items():
            M[i, j] = c
    _, lab = connected_components(sp.csr_matrix(M), directed=True, connection="strong"); best = (0, None)
    for c, size in collections.Counter(lab.tolist()).items():
        ix = np.where(lab == c)[0]; B = M[np.ix_(ix, ix)]
        if B.any():
            best = max(best, (max(abs(np.linalg.eigvals(B.astype(float)))), tuple(ix)))
    rho, ix = best; F = Poly(Matrix(M[np.ix_(ix, ix)].tolist()).charpoly(x).as_expr(), x).factor_list()[1]
    top = lambda f: max(abs(np.roots([float(c) for c in f.all_coeffs()]))) if f.degree() else 0
    fit = [f for f, _ in F if abs(top(f) - rho) < 1e-7]; assert len(fit) == 1
    return n, len(ix), rho, [int(c) for c in fit[0].all_coeffs()]


def main():
    ok = True; found = {}
    for name, w, d, seeds in (("left_only", (1, 0, 0), 1, [(1, 2, 1), (1, 1, 2)]), ("left_self", (1, 1, 0), 0, [(1, 2, 1), (1, 1, 2)]),
                              ("look_and_say", (0, 1, 0), 0, [(1,)])):
        for seed in seeds:
            n, m, rho, H = growth_polynomial(w, d, seed); found.setdefault(name, H); same = found[name] == H
            if name != "look_and_say":
                rows = list(csv.reader(open(os.path.join(HERE, "..", "data", "toward", name + ".csv"))))[1:]
                same &= H == [int(r[1]) for r in rows]
            ok &= same
            print(f"{'PASS' if same else 'FAIL'} {name} from {''.join(map(str, seed))}: {n} states, dominant component {m}, growth {rho:.10f}, degree {len(H) - 1}")
    same = found["left_only"] == found["look_and_say"]; ok &= same
    print(f"{'PASS' if same else 'FAIL'} left-only and look-and-say have the same growth polynomial")
    nc = seeded.load((1,)); A, B = nc.Rule((1, 0, 0), 1, "fv"), nc.Rule((1, 1, 0), 0, "fv"); R = random.Random(1); good = True
    for _ in range(5000):
        w = tuple(R.randint(1, 4) for _ in range(R.randint(1, 30))); r = nc.runs(w)
        good &= tuple(A.step(w)) == (1,) + tuple(y for v, k in r for y in (v, k + 1))[:-1]
        good &= tuple(B.step(w)) == (r[0][1],) + tuple(y for (v, k), (_, l) in zip(r, r[1:]) for y in (v, k + l)) + (r[-1][0],)
    ok &= good; print(f"{'PASS' if good else 'FAIL'} both word identities on 5,000 random words"); print("ALL PASSED" if ok else "FAILED"); sys.exit(not ok)


if __name__ == "__main__":
    main()
