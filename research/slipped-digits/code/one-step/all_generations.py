"""How dependence between far-apart runs is carried from generation to generation at slip S (linear theory).
See ONE_STEP.md, part 5. No simulation and no fitted number.  [Numerical]

Limit state: Markov chains of order 2. The unknowns are the excess joint laws of two words of two letters, at every
distance d: digits-digits, counts-counts, digits-counts. One step of slip S reads digits at places 0..M and counts at
runs S..S+M. Two new runs d apart, made by places 0 and M, are dependent if the old words near the two places are:
   digits 0 and M          (old distance M)          counts 0 and M          (old distance M)
   digits 0 with counts M  (old distance S + M)      counts 0 with digits M  (old distance M - S)
All paths from 0 to M are summed exactly. The source is the dependence of counts and digits of nearby runs in the
limit state. Row j of the output is the state after j steps of slip S from independent rows.

  python3 all_generations.py S [S ...]        about 1 minute each for S = 60
"""
import sys

import numpy as np

import lawtools as L
import one_generation as O


class Chain:
    def __init__(self):
        st = self.st = O.setup(2)
        self.nc, self.nv = len(st['cs']), len(st['vs'])
        self.T = np.kron(st['TC'], st['TV'])                         # places: state = (count word, digit word)
        self.pi = np.outer(st['pc'], st['pv']).ravel()
        self.ins = st['ins'].ravel()
        self.kD = st['kD'].ravel()
        self.n, self.g = len(self.pi), st['g']
        cs, vs = st['cs'], st['vs']
        self.word = [(c, v) for c in cs for v in vs]
        # words of two new runs starting at the run of v0 (D) or at the inserted count c1 (I), for a pair of places
        nX = self.nX = self.nv + self.nc                                # digit words first, then count words
        self.eD, self.eI = np.zeros((self.n, nX)), np.zeros((self.n, nX))
        self.pairs = []                                                 # (s0, s1, weight, start, shift, digit X, count X)
        for i, (c, v) in enumerate(self.word):
            for j in np.nonzero(self.T[i])[0]:
                p, k1 = self.T[i, j], self.kD[j]
                if self.ins[i]:
                    dD, kDw, dI, kI = (v[0], c[1]), (self.kD[i], 0), (c[1], v[1]), (0, k1)
                else:
                    dD, kDw, dI, kI = (v[0], v[1]), (self.kD[i], k1), None, None
                a, b = st['iv'][dD], self.nv + st['ic'][tuple(kDw)]
                self.eD[i, a] += p
                self.eD[i, b] += p
                self.pairs.append((i, j, self.pi[i] * p, int(self.ins[i]), a, b))
                if dI:
                    a, b = st['iv'][dI], self.nv + st['ic'][tuple(kI)]
                    self.eI[i, a] += p
                    self.eI[i, b] += p
                    self.pairs.append((i, j, self.pi[i] * p, 0, a, b))      # start at I_0: the next D is run 1
        self.pX = (self.pi @ self.eD + self.pi @ self.eI) / self.g       # shares of the words among new runs

    def source(self, dmax):
        """Digits (runs 0, 1) with counts (runs d, d+1) in the limit state, minus the product, for |d| <= dmax."""
        ix = np.nonzero(self.ins)[0]
        N = self.n + len(ix)
        U = np.zeros((N, N))
        for i in range(self.n):
            if self.ins[i]:
                U[i, self.n + np.searchsorted(ix, i)] = 1
            else:
                U[i, :self.n] = self.T[i]
        U[self.n:, :self.n] = self.T[ix]
        p = np.concatenate([self.pi, self.pi[ix]]) / self.g
        c1 = np.array([w[0][1] for w in self.word])
        v0 = np.array([w[1][0] for w in self.word])
        dig, cnt = np.concatenate([v0, c1[ix]]), np.concatenate([self.kD, np.zeros(len(ix), int)])
        st = self.st
        Bv = np.array([U * (dig == v[0])[:, None] * (dig == v[1])[None, :] for v in st['vs']])
        Bc = np.array([U * (cnt == c[0])[:, None] * (cnt == c[1])[None, :] for c in st['cs']])
        both = np.array([[(p @ (U * (dig == v[0])[:, None] * (dig == v[1])[None] * (cnt == c[0])[:, None] * (cnt == c[1])[None])).sum()
                          for c in st['cs']] for v in st['vs']])
        prod = np.outer(self.pX[:self.nv], self.pX[self.nv:])
        out = {0: both - prod}
        fv, fc = np.einsum('i,xij->xj', p, Bv), np.einsum('i,xij->xj', p, Bc)      # state at run 1
        tv, tc = Bv.sum(2), Bc.sum(2)
        P = np.eye(N)
        for d in range(1, dmax + 1):
            out[d] = fv @ P @ tc.T - prod
            out[-d] = (fc @ P @ tv.T).T - prod
            P = P @ U
        return out


def run(ch, S, gens, reach=3.4):
    st, nv, nc, n = ch.st, ch.nv, ch.nc, ch.n
    D = int(reach * S) + 12
    Ihi = lambda M: min(M, int(0.2654 * M + 6.5 * (0.2 * M) ** 0.5 + 8))
    A0, A1 = ch.T * (~ch.ins)[:, None], ch.T * ch.ins[:, None]
    G = [np.eye(n)[None]]                                              # G[M][I] = paths over M places with I insertions
    for M in range(1, D + 1):
        old, h = G[-1], Ihi(M)
        X = np.zeros((h + 1, n, n))
        k = min(h + 1, len(old))
        X[:k] += old[:k] @ A0
        k = min(h, len(old))
        X[1:k + 1] += old[:k] @ A1
        G.append(X)
    src = ch.source(30)
    a_of, b_of = np.repeat(np.arange(nc), nv), np.tile(np.arange(nv), nc)          # count word, digit word of a state
    pv, pc = ch.pX[:nv], ch.pX[nv:]
    s0, s1, w, sh, xa, xb = [np.array(z) for z in zip(*ch.pairs)]
    groups = [(k, x, np.nonzero((sh == k) & ((xa == x) | (xb == x)))[0]) for k in (0, 1) for x in range(ch.nX)]
    groups = [t for t in groups if len(t[2])]
    ex = {}                                                            # ex[d][X at run 0, Y at run d]: the excess so far
    zero = np.zeros((ch.nX, ch.nX))
    hist = []
    for j in range(gens + 1):
        E = ex.get(S, zero)[:nv, nv:] + src.get(S, np.zeros((nv, nc)))              # digits at 0, counts at S
        Dw = np.zeros((9, 27))                                         # extend the counts by one letter (Markov)
        for b, v in enumerate(st['vs']):
            for a, c in enumerate(st['cs']):
                for a2 in np.nonzero(st['TC'][a])[0]:
                    Dw[L.widx(v), L.widx(c + (st['cs'][a2][-1],))] += E[b, a] * st['TC'][a, a2]
        d, shft = O.effects(Dw, 2)[:2]
        hist.append((d * 1e5, shft * 1e5))
        if j == gens:
            break
        acc = np.zeros((D + 2, ch.nX, n))
        for M in range(1, D + 1):
            f = np.zeros((n, n))
            e = ex.get(M)
            if e is not None:
                f += (e[:nv, :nv] / np.outer(pv, pv))[b_of][:, b_of] + (e[nv:, nv:] / np.outer(pc, pc))[a_of][:, a_of]
            e = ex.get(S + M)
            if e is not None:
                f += (e[:nv, nv:] / np.outer(pv, pc))[b_of][:, a_of]
            i = S - M                                                  # digits at run M, counts at run S = M + i
            z = src.get(i, np.zeros((nv, nc))).copy()
            if i > 0 and i in ex:
                z += ex[i][:nv, nv:]
            if i < 0 and -i in ex:
                z += ex[-i][nv:, :nv].T
            f += (z.T / np.outer(pc, pv))[a_of][:, b_of]
            if not f.any():
                continue
            g = G[M - 1]
            for k, x, p in groups:
                r = np.einsum('p,pm,ipm->im', w[p], f[s0[p]], g[:, s1[p], :], optimize=True)
                lo = M + k
                m = min(len(r), D + 1 - lo)
                if m > 0:
                    acc[lo:lo + m, x] += r[:m]
        new = {}
        for d in range(6, D + 1):
            e = (acc[d] @ ch.eD + acc[d - 1] @ ch.eI) / ch.g
            new[d] = e - np.outer(e.sum(1), ch.pX) / 2 - np.outer(ch.pX, e.sum(0)) / 2 + np.outer(ch.pX, ch.pX) * e.sum() / 4
        ex = new
    return hist


if __name__ == '__main__':
    ch = Chain()
    print('# change of the growth (x1e-5) after j steps of slip S from independent rows: direct / total; chains of order 2')
    for S in map(int, sys.argv[1:]):
        h = run(ch, S, 7)
        print('S=%3d  ' % S + '  '.join('j=%d %+.2f/%+.2f' % (j, a, a + b) for j, (a, b) in enumerate(h)), flush=True)
