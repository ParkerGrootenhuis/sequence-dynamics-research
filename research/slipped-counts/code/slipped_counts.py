#!/usr/bin/env python3
"""Look-and-say with slipped digits: say the length of the run S places ahead, then this run's digit.

Usage: python3 slipped_counts.py 1|2
Writes slip<S>.in (the dominant component) in the current directory, in the format read by
research/nc4/code/krylov_bm.cpp and verify_poly.cpp. S = 1 is the right-only rule of this project
(the control); S = 2 is "the run after next". Both add 1 to every count, which away from the ends
only renames the digits. Seed (1,2,1,1,3,1,2): shorter seeds stop growing, because the last S runs
have nothing ahead of them.

What differs from ../../nc4/code/ncgen2.py, which this builds on:

 * Certificates. A cut is certified by following a window around it. ncgen2 discards R+1 runs from
   both ends of the window at every step, whatever the rule reads. Here only runs whose inputs are
   unknown are discarded: a rule that looks S to the right loses S+1 runs on the right and none on
   the left. The window's outermost runs may continue outside it, so their lengths count as
   unknown; an unknown length that is read by mistake raises an error. Each certificate also
   requires the lengths it passes across the cut to be fully known.
 * Self-consistent cuts (self_consistent_cuts.py) for the frozen region. The rule reads S runs
   ahead, so S runs of information cross a cut. The check therefore requires the first S runs right
   of every such cut, and the last run left of it, to equal the block's runs in every state.

Exits non-zero unless the grammar closes, the check passes and the grammar agrees with the real
sequence through generation 45. Written for this repository."""
import collections, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.join(sys.path[0], "..", "..", "nc-closure", "code"))
import seeded
import self_consistent_cuts as scc

SEED = (1, 2, 1, 1, 3, 1, 2)
UNKNOWN = -10 ** 6


def make(S):
    nc = seeded.load(SEED)

    class Slip(nc.Rule):
        def __init__(self):
            super().__init__((0,) * (2 * S) + (1,), 1, "fv")

        def evolve(self, l, r):
            L, Rr = nc.runs(l), nc.runs(r); both = L + Rr; n = len(both)
            if len(Rr) <= S + 1:
                return (), ()
            ks = [k for _, k in both]; ks[-1] = UNKNOWN; ks[0] = UNKNOWN
            out = []
            for i in range(n - S - 1):
                f = ks[i + S] + 1
                assert 0 <= f < 250, "read an unknown length"
                out.append((f, both[i][0]))
            flat = lambda part: tuple(x for pair in part for x in pair)
            return flat(out[:len(L)]), flat(out[len(L):])

        def boundary(self, l, r):
            return (0,) * S, tuple(k for _, k in nc.runs(r)[:S])

        def cert(self, l, r, h=40, cap=300):
            l0, r0 = l, r; phases = []
            for _ in range(h):
                if not l or not r or l[-1] == r[0] or len(nc.runs(r)) < S + 1:
                    return None
                phases.append((*self.boundary(l, r), l[-1], r[0]))
                l, r = self.evolve(l, r)
                if l and r and l[-1] != r[0] and l[-len(l0):] == l0 and r[:len(r0)] == r0:
                    return phases
                l, r = l[-cap:], r[:cap]
            return None

    return nc, Slip()


def shrink(rule, l, r, h):
    """shorten a certified window while it stays certified"""
    for side in (0, 1):
        step = max(len((l, r)[side]) // 2, 1)
        while step:
            a, b = (l[step:], r) if side == 0 else (l, r[:-step])
            if a and b and rule.cert(a, b, h):
                l, r = a, b
            else:
                step //= 2
    return l, r


def census(nc, rule, word, samples=20000, win=16, cap=300):
    rr = nc.runs(word); lib = {}
    for i in random.Random(1).sample(range(win, len(rr) - win), min(samples, len(rr) - 2 * win)):
        l, r = nc.expand(rr[i - win:i]), nc.expand(rr[i:i + win])
        if any(l[-len(x):] == x and r[:len(y)] == y for x, y in lib):
            continue
        p = rule.cert(l, r)
        if not p:
            continue
        l, r = shrink(rule, l, r, len(p))
        for _ in range(len(p)):                               # every phase of the cut
            q = rule.cert(l, r, len(p))
            if not q:
                break
            lib.setdefault((l, r), q)
            l, r = rule.evolve(l, r); l, r = l[-cap:], r[:cap]
            if not l or not r or not rule.cert(l, r, len(p)):
                break
            l, r = shrink(rule, l, r, len(p))
    return lib


def check(nc, S, region, block, perm, states):
    """self-consistency: the block's runs really stand beside every self-consistent cut"""
    P = len(block); end, start, bad, used = {}, {}, 0, 0
    for (_, _, to_right, to_left, _, _), b in zip(region, perm):
        end[to_left] = [block[b]]
        start[to_right] = [block[(b + 1 + m) % P] for m in range(S)]
    for a, L, R in states:
        rr = nc.runs(tuple(a))
        if R in end:
            used += 1; bad += rr[-1:] != end[R]
        if L in start:
            used += 1; bad += rr[:S] != start[L]
    return used, bad


def main():
    S = int(sys.argv[1]); nc, rule = make(S)
    word, gen, _ = nc.simulate(rule)
    lib = census(nc, rule, word)
    states, _, closed = nc.Grammar(rule, lib).graph()
    print(f"slip {S}: {len(lib)} certified cuts; ordinary grammar closed: {closed}, {len(states)} states", flush=True)
    piece = nc.runs(tuple(max((z[0] for z in states), key=len)))
    block, s, e = scc.find_block(piece); shift, perm = scc.categorise(nc, rule, block)
    print(f"frozen block {' '.join(f'{v}^{k}' for v, k in block)} covers {e - s} of {len(piece)} runs of the "
          f"largest piece; self-consistent cuts after {[f'{block[b][0]}^{block[b][1]}' for b in perm]}", flush=True)
    assert perm, "no permanent boundary"
    g = scc.RegionGrammar(nc, rule, lib, block, perm, 2 * len(block))
    states, edges, closed = g.graph()
    assert closed, "grammar did not close"
    used, bad = check(nc, S, g.region, block, perm, states)
    assert used and not bad, f"self-consistency check failed: {bad} of {used}"
    assert g.verify(min(gen, 45)), "grammar disagrees with the real sequence"
    import numpy as np, scipy.sparse as sp
    from scipy.sparse.csgraph import connected_components
    n = len(states); T = [(i, j, c) for i, e in enumerate(edges) for j, c in e.items()]
    M = sp.csr_matrix(([t[2] for t in T], ([t[0] for t in T], [t[1] for t in T])), shape=(n, n), dtype=float)
    _, lab = connected_components(M, directed=True, connection="strong")
    best = None
    for c, size in collections.Counter(lab.tolist()).items():
        ix = np.where(lab == c)[0]; B = M[ix][:, ix]
        if not B.nnz:
            continue
        v = np.ones(size)                                     # power iteration on B + 1
        for _ in range(5000):
            w = B @ v + v; r = w.max(); w /= r
            if abs(w - v).max() < 1e-14:
                break
            v = w
        if best is None or r - 1 > best[0]:
            best = (r - 1, ix)
    rho, ix = best; ids = {int(i): j for j, i in enumerate(ix)}
    E = [(ids[i], ids[j], c) for i in map(int, ix) for j, c in edges[i].items() if j in ids]
    with open(f"slip{S}.in", "w") as f:
        f.write(f"{len(ix)} {len(E)}\n" + "".join(f"{a} {b} {c}\n" for a, b, c in E)
                + " ".join(str(len(states[int(i)][0])) for i in ix) + "\n0\n")
    print(f"slip {S}: closed, self-consistent; {n} states, {used} cut ends checked, agrees through generation "
          f"{min(gen, 45)}; dominant component {len(ix)}, growth constant {rho:.10f}; wrote slip{S}.in")


if __name__ == "__main__":
    main()
