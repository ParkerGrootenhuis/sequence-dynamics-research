"""Build and check the closed grammar for one rule, then write the dominant component for bm.

Uses the NC4 pipeline (research/nc4/code/ncgen2.py) with the formula replaced.
Usage (from a run directory holding the NC4 code and the compiled bm):
    python3 build.py rebellion|blind_max|blind_sum
Writes bm_<rule>.in (12 primes), cuts_<rule>.json and prints grammar statistics.
"""
import sys, json, numpy as np, scipy.sparse as sp, scipy.sparse.linalg
from scipy.sparse.csgraph import connected_components
from collections import Counter
import ncgen2 as G
import rules

class Rule(G.Rule):
    def __init__(self, name):
        self.nm, self.fn = name, rules.RULES[name]
        self.order, self.R, self.w, self.d = 'fv', 1, (1, 1, 1), 0
    def name(self):
        return self.nm
    def f(self, ctx):
        return self.fn(*ctx)

PRIMES = [1000000007, 1000000009, 998244353, 469762049, 167772161, 104857601,
          23068673, 7340033, 5767169, 786433, 65537, 754974721]

def build(name):
    r = Rule(name)
    a, gen, lens = G.simulate(r)
    lib = G.census(r, a, samples=30000, h=36, cap=160, win=16)
    g = G.Grammar(r, lib)
    check = min(gen, 24)
    assert g.verify(check), 'grammar lengths disagree with the real sequence'
    st, ed, closed = g.graph()
    rounds = 0
    while not closed and rounds < 6:            # adaptive refinement, as in ncgen2.run
        big = max(st, key=lambda z: len(z[0]))[0]
        extra = G.census(r, tuple(big) + r.step(tuple(big)), samples=6000, seed=rounds + 7, h=40, cap=200, win=16)
        new = {k: v for k, v in extra.items() if k not in lib}
        if not new:
            break
        lib.update(new)
        g = G.Grammar(r, lib)
        assert g.verify(check)
        st, ed, closed = g.graph()
        rounds += 1
    assert closed, 'grammar did not close'
    return r, lib, st, ed, check

if __name__ == '__main__':
    name = sys.argv[1]
    r, lib, st, ed, check = build(name)
    n = len(st); ii = []; jj = []; vv = []
    for i, e in enumerate(ed):
        for b, c in e.items():
            ii.append(i); jj.append(b); vv.append(c)
    M = sp.csr_matrix((vv, (ii, jj)), shape=(n, n))
    k, lab = connected_components(M, directed=True, connection='strong')
    best = None
    for L, size in Counter(lab).items():
        if size < 2:
            continue
        ix = np.where(lab == L)[0]
        B = M[ix][:, ix].astype(float)
        rho = max(abs(np.linalg.eigvals(B.toarray()))) if size < 400 else \
            float(abs(sp.linalg.eigs(B, k=1, which='LM', return_eigenvectors=False, maxiter=20000)[0]))
        if best is None or rho > best[0]:
            best = (rho, ix)
    rho, ix = best
    ids = {int(i): j for j, i in enumerate(ix)}
    E = [(ids[int(i)], ids[b], c) for i in ix for b, c in ed[int(i)].items() if b in ids]
    with open(f'bm_{name}.in', 'w') as f:
        f.write(f"{len(ix)} {len(E)}\n" + "\n".join(f"{a} {b} {c}" for a, b, c in E) + "\n"
                + " ".join(str(len(st[int(i)][0])) for i in ix) + "\n0\n" + "\n".join(map(str, PRIMES)) + "\n")
    json.dump({'rule': name, 'cuts': [[list(l), list(rr), p] for (l, rr), p in lib.items()]},
              open(f'cuts_{name}.json', 'w'))
    print(f'{name}: grammar agrees with the real sequence to generation {check}; {len(lib)} cut certificates; '
          f'{n} states; dominant component {len(ix)}; rho {rho:.10f}')
