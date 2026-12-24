#!/usr/bin/env python3
"""Build the closed right-only grammar with self-consistent cuts and write its dominant component.

Usage: python3 build_component.py right-only|left-only-vf
Writes bm_<rule>.in (with '-' as '_') in the current directory, in the format read by
research/nc4/code/bm.cpp, krylov_bm.cpp and verify_poly.cpp: "n m", m lines "i j count", the n
state lengths (symbols), the root index 0, then the 12 primes bm.cpp uses. Exits non-zero unless
the grammar closes, every state beside a self-consistent cut passes the check, and the grammar
agrees with the real sequence through generation 60.

Written for this repository.
"""
import collections, os, sys
import numpy as np, scipy.sparse as sp
from scipy.sparse.csgraph import connected_components
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.join(sys.path[0], "..", "..", "nc-closure", "code"))
import seeded
import self_consistent_cuts as scc

PRIMES = [1000000007, 1000000009, 998244353, 469762049, 167772161, 104857601,
          23068673, 7340033, 5767169, 786433, 65537, 754974721]
BLOCK = [(3, 3), (2, 2), (3, 2), (2, 1), (4, 2)]     # right-only's frozen block (count first)


def main():
    name = sys.argv[1]
    assert name in ("right-only", "left-only-vf"), __doc__
    seed, mk = scc.RULES[name]
    nc = seeded.load(seed); rule = mk(nc)
    block = BLOCK if name == "right-only" else [(v, k) for v, k in reversed(BLOCK)]
    a, gen, lens = nc.simulate(rule)
    lib = nc.census(rule, a, samples=30000, h=36, cap=160, win=16)
    shift, perm = scc.categorise(nc, rule, block)
    assert shift is not None and len(perm) == 2, (shift, perm)
    g = scc.RegionGrammar(nc, rule, lib, block, perm, 2 * len(block))
    st, ed, closed = g.graph()
    assert closed, "grammar did not close"
    used, bad = g.soundness(st)
    assert used and not bad, f"self-consistency check failed: {bad[:3]}"
    assert g.verify(min(gen, 60)), "grammar lengths disagree with the real sequence"
    n = len(st); ii, jj, vv = [], [], []
    for i, e in enumerate(ed):
        for b, c in e.items():
            ii.append(i); jj.append(b); vv.append(c)
    M = sp.csr_matrix((vv, (ii, jj)), shape=(n, n))
    _, lab = connected_components(M, directed=True, connection="strong")
    best = None
    for L, size in collections.Counter(lab).items():
        if size < 2:
            continue
        ix = np.where(lab == L)[0]
        rho = max(abs(np.linalg.eigvals(M[ix][:, ix].toarray().astype(float))))
        if best is None or rho > best[0]:
            best = (rho, ix)
    rho, ix = best
    ids = {int(i): j for j, i in enumerate(ix)}
    E = [(ids[int(i)], ids[b], c) for i in ix for b, c in ed[int(i)].items() if b in ids]
    tag = name.replace("-", "_")
    with open(f"bm_{tag}.in", "w") as f:
        f.write(f"{len(ix)} {len(E)}\n" + "\n".join(f"{x} {y} {c}" for x, y, c in E) + "\n"
                + " ".join(str(len(st[int(i)][0])) for i in ix) + "\n0\n" + "\n".join(map(str, PRIMES)) + "\n")
    print(f"{name}: {n} states, {used} cut ends checked, agrees to generation {min(gen, 60)}; "
          f"dominant component {len(ix)}; rho {rho:.10f}; wrote bm_{tag}.in")


if __name__ == "__main__":
    main()
