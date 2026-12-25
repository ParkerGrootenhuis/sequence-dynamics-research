"""Do the ladder's two programs split a step in the same way? See ../LADDER.md.   LADDER_DIR=DIR python3 ladder_test.py

ladder_links.cpp (worst words, by recursion) against ladder_feed.py (explicit matrices), length by length, and against a plain
enumeration; and the shares of all pieces must add up to 1. DIR needs state (ladder_laws.py), links_counts and links_digits for at least
9 and 8 gaps. An earlier version failed this test and led to a wrong result. Written for this repository.
"""
import inspect
import os
import sys

import numpy as np

import ladder_feed as F
import ladder_laws as LW
import slip_limit as sl

exec(inspect.getsource(F.F_sparse).replace('nc_<=base', 'nc_==base').replace('ng<=base', 'ng==base').replace('nd<=base', 'nd==base')
     .replace('def F_sparse', 'def F_exact'), F.__dict__)
C, V = {}, {}
for name in ('links_counts', 'links_digits'):
    for line in open(os.path.join(LW.DIR, name)):
        t = line.split()
        if t[0] == 'C':
            C[int(t[1]), int(t[2])] = float(t[3]), float(t[4])
        if t[0] == 'V':
            V[int(t[1]), int(t[2])] = float(t[3])


def plain(n, w):
    """Weighted number of outputs of n runs that use exactly the count word w, by enumerating the digits."""
    j, s = len(w), 0.
    v = sl.digit_words(j + 1)
    p = LW.digits(j + 1)[(v*sl.code(j + 1)).sum(1)]
    ins = np.array([(w[i] != v[:, i]) & (w[i] != v[:, i+1]) for i in range(j)])
    for a in (0, 1):
        for b in (0, 1):
            ok = np.ones(len(v), bool)
            if a:
                ok &= ins[0]
            if b:
                ok &= ins[-1]
            s += p[ok & (j - 1 + ins[1:-1].sum(0) + a + b == n)].sum()
    return s/LW.GROWTH


top = lambda M: float(np.asarray(abs(M).sum(0)).max()) if M.nnz else 0.
bad = 0
for n in (4, 5, 6, 7):
    share = 0
    for j in range(2, n + 2):
        words, dw = LW.possible(j), (sl.digit_words(j)*sl.code(j)).sum(1)
        M, _, nC, _ = F.F_exact(n, j, np.arange(3**n), words, dw)
        k = len(words)
        col = np.asarray(M[:nC, :k].sum(0)).ravel()
        share += col @ LW.counts(j)[words]
        p = np.array([plain(n, w) for w in words[:, None]//sl.code(j) % 3])
        x = [abs(col - p).max(), abs(top(M[:nC, :k]) - C.get((n, j), (0, 0))[0]), abs(top(M[nC:, :k]) - C.get((n, j), (0, 0))[1])]
        if j <= n:
            x += [abs(top(M[:nC, k:]) - V.get((n, j), 0)), abs(top(M[nC:, k:]) - V.get((n, j), 0))]
        if max(x) > 2e-8:
            bad += 1
            print('MISMATCH', n, j, x)
    print('n = %d: all pieces agree so far, shares add up to %.12f' % (n, share))
    bad += abs(share - 1) > 1e-9
print('ladder pieces agree' if not bad else '%d MISMATCHES' % bad)
sys.exit(bool(bad))
