"""Fifteen steps of slip S from uniform random rows, past the time when ancestors must overlap.  [Empirical]
See FIXED_STEPS.md. Needs PyTorch and a graphics card; about 4 minutes for all slips.

  python steps_after_overlap.py [S ...]        S = 0: a fresh random slip at every step (control)
"""
import sys

import numpy as np
import torch

import fixed_steps_sim as F
import lawtools as L

STEPS, RUNS, CIRCLES, K = 15, 8000000, 16, 8

C, V = np.full(3 ** K, 3.0 ** -K), L.digit_ok(K) / L.digit_ok(K).sum()
rule, G = L.Limit(K), []                                    # the limit rule on words of 8 letters, longer ones by the Markov rule
for t in range(STEPS):
    C, V, g = rule(C, V)
    G.append(g)
print('# growths of the limit rule, steps 1 to %d: ' % STEPS + ' '.join('%.7f' % g for g in G))
print('# largest difference from the exact word laws in steps 1 to 6: %.1e' % max(abs(a - b) for a, b in zip(G, F.limit_growths(6))))
print('# growth: minus that of the limit rule, 1e-5, standard error in brackets; %d circles that start with %d runs' % (CIRCLES, RUNS))
print('# dependence: total difference between the law of two neighbouring aligned pairs before the step and independent rows')
for S in map(int, sys.argv[1:] or (12, 16, 24, 32, 48, 64, 0)):
    X, H = np.zeros((CIRCLES, STEPS)), np.zeros((STEPS, 81))
    for i in range(CIRCLES):
        torch.manual_seed(77000000 + 1000 * S + i)
        c, v = F.start(RUNS)
        for t in range(STEPS):
            w = 27 * c.long() + 9 * torch.roll(c, -1) + 3 * v + torch.roll(v, -1)
            H[t] += torch.bincount(w, minlength=81).cpu().numpy()
            del w
            n = len(c)
            k, v, _ = F.step(c, v)
            X[i, t] = len(k) / n
            c = torch.roll(k, -(S or int(torch.randint(10000, len(k) - 10000, (1,)))))
    d, dep = (X - G) * 1e5, []
    for h in H:
        p = (h / h.sum()).reshape(9, 9)
        dep.append(abs(p - np.outer(p.sum(1), p.sum(0))).sum())
    print('S=%d growth ' % S + ' '.join('%+.1f(%.1f)' % z for z in zip(d.mean(0), d.std(0, ddof=1) / CIRCLES ** .5)))
    print('S=%d dependence ' % S + ' '.join('%.4f' % z for z in dep), flush=True)
