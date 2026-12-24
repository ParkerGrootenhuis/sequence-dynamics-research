#!/usr/bin/env python3
"""Self-consistent cuts: close the cut-certificate grammar through frozen periodic regions.

Usage: python3 self_consistent_cuts.py right-only|left-only-vf|range [--margin RUNS]
Run it from a directory holding ./bm, compiled from research/nc4/code/bm.cpp (as for family.py).

Some rules contain periodic regions whose block the rule maps to itself (possibly shifted). Cuts at
some of the block's run boundaries are permanent, but Rule.cert cannot confirm them, because the
rule preserves length there and the checked window shrinks (see fixed_points.py). A self-consistent
cut is justified differently: assume what the neighbour looks like, then check that every reachable
state keeps the assumption true. This script:

 1. builds the ordinary grammar and, if it does not close, finds the periodic region in its largest
    piece: the block (smallest period in runs), whether the rule maps it to itself up to a shift,
    and its permanent boundaries (each run emits two symbols; a boundary is permanent when the
    boundary between the two runs' emitted pairs is again a symbol change, at the same phase of the
    block);
 2. adds a self-consistent cut at each permanent boundary, recognised by MARGIN runs of the region on
    each side, giving each side a constant driver: the run lengths the block passes across that
    boundary. These drivers are written as a constant repeated n >= 2 times (n differs per boundary),
    a form the ordinary minimal-period drivers never take, so states beside such a cut are
    recognisable. Ordinary certified cuts take priority where both apply;
 3. builds the grammar again and, if it closes, checks self-consistency: every state whose right
    driver is such a driver must end with exactly the run the block has just left of that boundary,
    and every state whose left driver is one must begin with exactly the run just right of it.
    The two pieces beside a cut are created together and keep these outer drivers in all their
    descendants, so if every reachable state passes, induction on time shows the assumption is true
    forever: at every step the pieces really have the assumed boundary runs, so they exchange
    exactly the assumed lengths, their adjacent values differ (adjacent runs of the block have
    different values), so they never merge, and their children are again checked states. If any
    state fails, the cuts are rejected and nothing is claimed;
 4. if the check passes: compares the grammar with the real sequence through generation 60 and
    reports the dominant component, its period, the growth constant and the recurrence degree
    (modular Berlekamp-Massey on the dominant component).

Written for this repository.
"""
import argparse, collections, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.join(sys.path[0], "..", "..", "nc-closure", "code"))
import seeded

RULES = {  # name: (seed, how to build the rule on module nc)
    "right-only": ((1, 2, 1), lambda nc: nc.Rule((0, 0, 1), 1, "fv")),
    "left-only-vf": ((1, 2, 1), lambda nc: nc.Rule((1, 0, 0), 1, "vf")),
    "range": ((1,), lambda nc: seeded.variant_rule("range", nc)),
}


def find_block(rr, maxp=60):
    """smallest run-period with the longest periodic stretch in rr; returns (block, start, end)"""
    best = None
    for p in range(1, maxp + 1):
        i, n = 0, len(rr)
        while i + p < n:
            j = i
            while j + p < n and rr[j] == rr[j + p]:
                j += 1
            if best is None or j - i > best[2] - best[1]:
                best = (p, i, j + p)
            i = j + 1
    p, s, e = best
    return list(rr[s:s + p]), s, e


def categorise(nc, rule, block):
    """is the block's periodic word mapped to itself, up to a shift of `shift` symbols? and which
    run boundaries of the block map onto boundaries of the same phase, with different symbols on
    the two sides (so the two sides never merge)?"""
    sym = tuple(x for v, k in block for x in [v] * k); n, P = len(sym), len(block)
    w = sym * 40; out = tuple(rule.step(w)); shift = None
    for s in range(n):
        if out[n * 5:n * 30] == w[n * 5 + s:n * 30 + s]:
            shift = s; break
    perm = []
    if shift is not None:
        # every run emits two symbols, so the boundary before input run r (counted from the start of
        # w) is carried to output position 2r. It is permanent if the symbols there differ and the
        # output position has the same phase in the shifted block as the input boundary had.
        starts = [sum(k for _, k in block[:j]) for j in range(P)]
        for j in range(P):                                             # boundary before block run j
            r = 10 * P + j; x = 10 * n + starts[j]; img = 2 * r
            if out[img - 1] != out[img] and (img + shift - x) % n == 0:
                perm.append((j - 1) % P)                               # boundary after block run j-1
    return shift, perm


class RegionGrammar:
    def __init__(self, nc, rule, lib, block, perm, margin):
        self.g = nc.Grammar(rule, lib); self.rule = rule; self.nc = nc; self.R = rule.R
        P = len(block); self.region = []    # (pattern bytes, cut offset, left-driver-for-right-piece, right-driver-for-left-piece, need_left_end, need_right_start)
        for idx, b in enumerate(perm):
            # runs left of the boundary: block[..b] repeated; right: block[b+1..] repeated
            left_runs = [block[(b - m) % P] for m in range(margin)][::-1]
            right_runs = [block[(b + 1 + m) % P] for m in range(margin)]
            l = nc.expand(left_runs); r = nc.expand(right_runs)
            rep = 2 + idx                                     # distinct non-minimal representation per boundary type
            to_right = ((tuple(k for _, k in reversed(left_runs[-self.R:])),) * rep)   # right piece sees left side's last R runs, nearest first
            to_left = ((tuple(k for _, k in right_runs[:self.R]),) * rep)              # left piece sees right side's first R runs
            self.region.append((bytes(l) + bytes(r), len(l), to_right, to_left, left_runs[-1], right_runs[0]))

    def split(self, a, L, R):
        cuts = {}
        for w, k, l, r in self.g.lib:                         # ordinary certified cuts first
            i = a.find(w)
            while i >= 0:
                j = i + k
                if j in cuts and cuts[j] != (l, r):
                    raise ValueError("inconsistent cut certificates")
                cuts[j] = (l, r); i = a.find(w, i + 1)
        for w, k, l, r, _, _ in self.region:                  # self-consistent cuts only where no ordinary cut is
            i = a.find(w)
            while i >= 0:
                cuts.setdefault(i + k, (l, r)); i = a.find(w, i + 1)
        start, out = 0, []
        for j, (l, r) in sorted(cuts.items()):
            out.append((a[start:j], L, r)); start = j; L = l
        out.append((a[start:], L, R))
        return out

    def advance(self, z):
        a, L, R = z
        b = bytes(self.rule.step(a, L[0], R[0]))
        return self.split(b, self.nc.rotate(L), self.nc.rotate(R))

    def graph(self, limit=300000, maxlen=40000, timeout=3600):
        z0 = ((0,) * self.R,); root = (bytes(self.nc.SEED), z0, z0); ids = {root: 0}; states = [root]; edges = []; i = 0; t0 = time.time()
        while i < len(states):
            if i >= limit or time.time() - t0 > timeout:
                return states, edges, False
            z = states[i]
            if not z[0] or len(z[0]) > maxlen or max(z[0]) > 250:
                return states, edges, False
            row = {}
            for x, c in collections.Counter(self.advance(z)).items():
                if x not in ids:
                    ids[x] = len(states); states.append(x)
                row[ids[x]] = c
            edges.append(row); i += 1
        return states, edges, True

    def verify(self, n):
        actual = tuple(self.nc.SEED); z0 = ((0,) * self.R,); m = collections.Counter({(bytes(self.nc.SEED), z0, z0): 1})
        for t in range(n + 1):
            if len(actual) != sum(len(z[0]) * c for z, c in m.items()):
                return False
            if t == n:
                break
            actual = self.rule.step(actual); o = collections.Counter()
            for z, c in m.items():
                for x in self.advance(z):
                    o[x] += c
            m = o
        return True

    def soundness(self, states):
        need_end = {to_left: le for _, _, _, to_left, le, _ in self.region}      # state's right driver -> required last run
        need_start = {to_right: rs for _, _, to_right, _, _, rs in self.region}  # state's left driver -> required first run
        bad, used = [], 0
        for z in states:
            a, L, R = z; rr = self.nc.runs(tuple(a))
            if R in need_end:
                used += 1
                if not rr or rr[-1] != need_end[R]:
                    bad.append(("end", rr[-1] if rr else None, need_end[R]))
            if L in need_start:
                used += 1
                if not rr or rr[0] != need_start[L]:
                    bad.append(("start", rr[0] if rr else None, need_start[L]))
        return used, bad


def spectral(states, edges, bm_exe, prime=1000000007):
    """dominant strongly connected component (dense eigenvalues; ARPACK fails on imprimitive components),
    its period, and the recurrence degree of the length sequence from ./bm"""
    import subprocess, numpy as np, scipy.sparse as sp
    from scipy.sparse.csgraph import connected_components
    n = len(states); ii, jj, vv = [], [], []
    for a, e in enumerate(edges):
        for b, c in e.items():
            ii.append(a); jj.append(b); vv.append(c)
    M = sp.csr_matrix((vv, (ii, jj)), shape=(n, n))
    _, labels = connected_components(M, directed=True, connection="strong")
    best = None
    for lab, size in collections.Counter(labels).items():
        ix = np.where(labels == lab)[0]
        if size < 2 and not M[ix[0], ix[0]]:
            continue
        ev = np.linalg.eigvals(M[ix][:, ix].toarray().astype(float))
        rho = max(abs(ev)); per = int(sum(abs(abs(ev) - rho) < 1e-7 * rho))
        if best is None or rho > best[0]:
            best = (rho, size, ix, per)
    rho, size, ix, per = best
    ids = {int(i): j for j, i in enumerate(ix)}
    E = [(ids[int(i)], ids[b], c) for i in ix for b, c in edges[int(i)].items() if b in ids]
    inp = (f"{len(ix)} {len(E)}\n" + "\n".join(f"{a} {b} {c}" for a, b, c in E) + "\n"
           + " ".join(str(len(states[int(i)][0])) for i in ix) + f"\n0\n{prime}\n")
    out = subprocess.run([bm_exe], input=inp, capture_output=True, text=True).stdout.split()
    return rho, size, per, (int(out[1]) if len(out) > 1 else -1)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("rule", choices=RULES); ap.add_argument("--margin", type=int, default=0)
    args = ap.parse_args(); seed, mk = RULES[args.rule]
    nc = seeded.load(seed); rule = mk(nc); t0 = time.time()
    say = lambda m: print(f"[{time.time() - t0:6.0f}s] {m}", flush=True)
    a, gen, lens = nc.simulate(rule)
    lib = nc.census(rule, a, samples=30000, h=36, cap=160, win=16)
    say(f"{args.rule}: {gen} generations simulated; {len(lib)} ordinary certificates")
    states, edges, closed = nc.Grammar(rule, lib).graph()
    say(f"ordinary grammar: {len(states)} states, closed={closed}")
    if closed:
        return
    rr = nc.runs(tuple(max(states, key=lambda z: len(z[0]))[0]))
    block, s, e = find_block(rr)
    say(f"largest piece {len(rr)} runs; periodic stretch of {e - s} runs with block {' '.join(f'{v}^{k}' for v, k in block)}")
    shift, perm = categorise(nc, rule, block); fixed = shift is not None
    say(f"block is a fixed point up to a shift of {shift} symbols; permanent boundaries after block runs "
        f"{[f'{block[b][0]}^{block[b][1]}' for b in perm]}")
    if not fixed or not perm:
        say("no usable self-consistent cuts"); return
    margin = args.margin or 2 * len(block)
    rg = RegionGrammar(nc, rule, lib, block, perm, margin)
    states, edges, closed = rg.graph()
    say(f"grammar with self-consistent cuts (margin {margin} runs): {len(states)} states, closed={closed}")
    if not closed:
        big = max(states, key=lambda z: len(z[0])); say(f"largest piece now {len(big[0])} symbols"); return
    used, bad = rg.soundness(states)
    reg = {d for _, _, l, r, _, _ in rg.region for d in (l, r)}
    both = sum(L in reg and R in reg for _, L, R in states); one = sum((L in reg) != (R in reg) for _, L, R in states)
    say(f"states beside self-consistent cuts: {one} with one on one side, {both} with one on both sides")
    say(f"self-consistency: {used} state ends beside the cuts checked, {len(bad)} violations"
        + (f"; first: {bad[:3]}" if bad else ""))
    if bad:
        say("SELF-CONSISTENT CUTS REJECTED"); return
    say(f"grammar agrees with the real sequence through generation {min(gen, 60)}: {rg.verify(min(gen, 60))}")
    rho, size, per, deg = spectral(states, edges, "./bm")
    say(f"RESULT: closed, self-consistent; {len(states)} states, dominant component {size} (period {per}), "
        f"growth constant {rho:.10f}, recurrence degree {deg} (dominant component, mod {1000000007})")


if __name__ == "__main__":
    main()
