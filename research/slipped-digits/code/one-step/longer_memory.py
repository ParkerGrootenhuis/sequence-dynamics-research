"""The calculation of all_generations.py with chains of any order m, on a graphics card.  [Numerical]
See ONE_STEP.md, part 5. No simulation and no fitted number. Same linear theory; only the memory m is longer.

The limit state is a Markov chain of order m, and the excess laws are kept for words of m letters instead of two.
With m = 2 the numbers of all_generations.py must come out again. Row j = 1 is the effect of one generation, which
one_generation.py computes in another way.

  python longer_memory.py M GENS S [S ...]        needs PyTorch; runs on the processor if there is no graphics card
"""
import sys
import time

import numpy as np
import torch

import lawtools as L
import one_generation as O

DEV = 'cuda' if torch.cuda.is_available() else 'cpu'


def gpu(x):
    return torch.as_tensor(np.asarray(x), device=DEV)


class Chain:
    def __init__(self, m):
        st = self.st = O.setup(m)
        self.m, self.g = m, st['g']
        cs, vs = st['cs'], st['vs']
        nc, nv = self.nc, self.nv = len(cs), len(vs)
        n, nX = self.n, self.nX = nc * nv, nc + nv                      # digit words first, then count words
        self.pi, self.ins = np.outer(st['pc'], st['pv']).ravel(), st['ins'].ravel()
        self.kD = st['kD'].ravel()
        eD, eI = np.zeros((n, nX)), np.zeros((n, nX))
        pairs, self.lost = [], 0.0                                      # (s0, s1, weight, shift, digit X, count X)
        nextC, nextV = [np.nonzero(r)[0] for r in st['TC']], [np.nonzero(r)[0] for r in st['TV']]
        for i in range(n):
            a, b = divmod(i, nv)
            for a2 in nextC[a]:
                for b2 in nextV[b]:
                    p = st['TC'][a, a2] * st['TV'][b, b2]
                    c, v = cs[a] + cs[a2][-1:], vs[b] + vs[b2][-1:]
                    for start, e in ((0, eD), (1, eI)):
                        r = L.new_runs(c, v, start, m)
                        if r is None:
                            continue
                        kw, dw = tuple(k - 1 for k in r[0]), tuple(r[1])
                        if kw not in st['ic'] or dw not in st['iv']:
                            self.lost += self.pi[i] * p                 # words with a share below 1e-13 are not kept
                            continue
                        x, y = st['iv'][dw], nv + st['ic'][kw]
                        e[i, x] += p
                        e[i, y] += p
                        pairs.append((i, a2 * nv + b2, self.pi[i] * p, 0 if start else int(self.ins[i]), x, y))
        self.pX = (self.pi @ eD + self.pi @ eI) / self.g
        self.eD, self.eI = gpu(eD), gpu(eI)
        s0, s1, w, sh, xa, xb = [np.array(z) for z in zip(*pairs)]
        self.groups = []
        for k in (0, 1):
            for x in range(nX):
                p = np.nonzero((sh == k) & ((xa == x) | (xb == x)))[0]
                if len(p):
                    self.groups.append((k, x, gpu(s0[p]), gpu(s1[p]), gpu(w[p])[:, None]))
        self.a_of, self.b_of = gpu(np.repeat(np.arange(nc), nv)), gpu(np.tile(np.arange(nv), nc))
        self.TC, self.TV, self.insT = gpu(st['TC']), gpu(st['TV']), gpu(self.ins)

    def source(self, dmax):
        """Digits (runs 0..m-1) with counts (runs d..d+m-1) in the limit state, minus the product, for |d| <= dmax."""
        st, m, n, nv = self.st, self.m, self.n, self.nv
        T = np.kron(st['TC'], st['TV'])
        ix = np.nonzero(self.ins)[0]
        N = n + len(ix)
        U = np.zeros((N, N))
        U[:n, :n] = T * ~self.ins[:, None]
        U[ix, n + np.arange(len(ix))] = 1
        U[n:, :n] = T[ix]
        p = np.concatenate([self.pi, self.pi[ix]]) / self.g
        c1 = np.array([c[1] for c in st['cs'] for _ in st['vs']])
        v0 = np.array([v[0] for _ in st['cs'] for v in st['vs']])
        dig, cnt = np.concatenate([v0, c1[ix]]), np.concatenate([self.kD, np.zeros(len(ix), int)])
        dig, cnt = [gpu(np.array([z == s for s in range(3)]).astype(float)) for z in (dig, cnt)]
        U, p = gpu(U), gpu(p)
        prod = np.outer(self.pX[:nv], self.pX[nv:])
        out = {}
        for d in range(-dmax, dmax + 1):
            lab, X = [((), ())], p[None]
            for r in range(min(0, d), max(0, d) + m):
                if r > min(0, d):
                    X = X @ U
                for which, first, ind in ((0, 0, dig), (1, d, cnt)):
                    if first <= r < first + m:
                        X = (X[:, None] * ind[None]).reshape(-1, N)
                        lab = [(a + (s,), b) if which == 0 else (a, b + (s,)) for a, b in lab for s in range(3)]
                        keep = torch.nonzero(X.sum(1) > 0)[:, 0]
                        X, lab = X[keep], [lab[i] for i in keep.tolist()]
            J = np.zeros_like(prod)
            for (a, b), z in zip(lab, X.sum(1).tolist()):
                if a in st['iv'] and b in st['ic']:
                    J[st['iv'][a], st['ic'][b]] = z
            out[d] = J - prod
        return out


def effect(ch, E):
    """Direct and total change of the growth, from the excess law E of digit words at 0 and count words at S."""
    st, m = ch.st, ch.m
    K = min(m, 3)
    Dw = np.zeros((3 ** K, 3 ** (K + 1)))
    for b, v in enumerate(st['vs']):
        for a, c in enumerate(st['cs']):
            if m > K:
                Dw[L.widx(v[:K]), L.widx(c[:K + 1])] += E[b, a]
            else:                                                       # extend the counts by one letter (Markov)
                for a2 in np.nonzero(st['TC'][a])[0]:
                    Dw[L.widx(v), L.widx(c + st['cs'][a2][-1:])] += E[b, a] * st['TC'][a, a2]
    d, shift = O.effects(Dw, K)[:2]
    return d * 1e5, (d + shift) * 1e5


def run(ch, slips, gens, reach=3.4, wide=6.5, near=6, dmax=30, stop=None):
    nv, nc, n, nX = ch.nv, ch.nc, ch.n, ch.nX
    far = {S: int(reach * S) + 12 for S in slips}
    D = max(far.values())
    top = lambda M: min(M, int(0.2654 * M + wide * (0.2 * M) ** 0.5 + 8))
    pX = gpu(ch.pX)
    pv, pc = pX[:nv], pX[nv:]
    vv, cc, vc = torch.outer(pv, pv), torch.outer(pc, pc), torch.outer(pv, pc)
    src = {d: gpu(z) for d, z in ch.source(dmax).items()}
    none = torch.zeros((nv, nc), dtype=torch.float64, device=DEV)
    ex = {S: {} for S in slips}                                         # ex[S][d][X at run 0, Y at run d]
    hist = {S: [] for S in slips}
    a_of, b_of = ch.a_of, ch.b_of
    t0 = time.time()
    for j in range(gens + 1):
        for S in slips:
            E = src.get(S, none) + (ex[S][S][:nv, nv:] if S in ex[S] else 0)
            hist[S].append(effect(ch, E.cpu().numpy()))
        if j == gens:
            break
        acc = {S: torch.zeros((far[S] + 2, nX, n), dtype=torch.float64, device=DEV) for S in slips}
        G = torch.eye(n, dtype=torch.float64, device=DEV)[None]         # G[I, s, t] = paths over M - 1 places, I insertions
        for M in range(1, D + 1):
            if stop and M > stop:
                return hist, time.time() - t0
            if M > 1:
                h = top(M - 1) + 1
                X = torch.zeros((h, n, n), dtype=torch.float64, device=DEV)
                k = min(h, len(G))
                X[:k] += G[:k] * ~ch.insT
                k = min(h - 1, len(G))
                X[1:k + 1] += G[:k] * ch.insT
                del G
                X = (X.reshape(h * n * nc, nv) @ ch.TV).reshape(h * n, nc, nv)
                G = torch.matmul(ch.TC.T, X).reshape(h, n, n)
                del X
                if DEV == 'cuda' and torch.cuda.memory_reserved() > 12e9:         # tables of ever new sizes: give freed ones back
                    torch.cuda.empty_cache()
            fs = []
            for S in slips:
                if M > far[S]:
                    continue
                x, f = ex[S], torch.zeros((nX, nX), dtype=torch.float64, device=DEV)   # density for (word at 0, word at M)
                if M in x:
                    f[:nv, :nv] += x[M][:nv, :nv] / vv
                    f[nv:, nv:] += x[M][nv:, nv:] / cc
                if S + M in x:
                    f[:nv, nv:] += x[S + M][:nv, nv:] / vc
                i = S - M                                               # digits at run M, counts at run S = M + i
                z = src.get(i, none)
                if i > 0 and i in x:
                    z = z + x[i][:nv, nv:]
                if i < 0 and -i in x:
                    z = z + x[-i][nv:, :nv].T
                f[nv:, :nv] += (z / vc).T
                if f.any():
                    half = f[:, b_of] + f[:, nv + a_of]                 # [word at 0, state at M]
                    fs.append((S, half[b_of] + half[nv + a_of]))
            if not fs:
                continue
            for k, x, s0, s1, w in ch.groups:
                part = G[:, s1]
                for S, f in fs:
                    r = torch.einsum('pm,ipm->im', w * f[s0], part)
                    lo = M + k
                    m = min(len(r), far[S] + 1 - lo)
                    if m > 0:
                        acc[S][lo:lo + m, x] += r[:m]
        for S in slips:
            new = {}
            for d in range(near, far[S] + 1):
                e = (acc[S][d] @ ch.eD + acc[S][d - 1] @ ch.eI) / ch.g
                new[d] = e - torch.outer(e.sum(1), pX) / 2 - torch.outer(pX, e.sum(0)) / 2 + torch.outer(pX, pX) * e.sum() / 4
            ex[S] = new
    return hist, time.time() - t0


if __name__ == '__main__':
    m, gens = int(sys.argv[1]), int(sys.argv[2])
    ch = Chain(m)
    print('# change of the growth (x1e-5) after j steps of slip S from independent rows: direct / total; chains of order %d' % m)
    print('# %d states, growth of the limit state %.10f, share of dropped words %.1e' % (ch.n, ch.g, ch.lost), flush=True)
    hist, seconds = run(ch, list(map(int, sys.argv[3:])), gens)
    for S, h in hist.items():
        print('S=%3d  ' % S + '  '.join('j=%d %+.3f/%+.3f' % (j, a, b) for j, (a, b) in enumerate(h)))
    print('later generations alone: ' + '  '.join('%d: %+.3f' % (S, h[-1][1] - h[1][1]) for S, h in hist.items()))
    print('%.0f seconds' % seconds, file=sys.stderr)
