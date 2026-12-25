"""The first six steps of slip S from uniform random rows, against the same steps of the limit rule.  [Empirical]
See FIXED_STEPS.md. Needs PyTorch and a graphics card with 24 GB; about 3 minutes.

  python fixed_steps_sim.py [S ...]
"""
import sys

import numpy as np
import torch

import lawtools as L

DEV, RUNS, CIRCLES = 'cuda', 60000000, 24


def limit_growths(steps):
    """Growths of the limit rule from uniform rows; exact word laws, in floating point."""
    J = steps + 1
    C, V, out = np.full(3 ** J, 3.0 ** -J), L.digit_ok(J) / L.digit_ok(J).sum(), []
    for j in range(steps, 0, -1):
        C, V, g = L.step_marginals(L.product(C, V), j)
        out.append(g)
    return out


def start(n):
    """Uniform counts and digits, stored as 0, 1, 2, on a circle."""
    c = torch.randint(0, 3, (n,), device=DEV, dtype=torch.int8)
    v = torch.cumsum(torch.randint(1, 3, (n,), device=DEV, dtype=torch.int8), 0, dtype=torch.int64).remainder_(3).to(torch.int8)
    if v[0] == v[-1]:                                       # close the circle: the last digit differs from both neighbours
        v[-1] = next(x for x in range(3) if x != int(v[-2]) and x != int(v[0]))
    return c, v


def step(c, v):
    """New counts - 1, new digits, and the number of the first run made at every place."""
    c1 = torch.roll(c, -1)
    ins = (c1 != v) & (c1 != torch.roll(v, -1))
    end = torch.cumsum(1 + ins.to(torch.int64), 0)
    first = end - 1 - ins.to(torch.int64)
    K = torch.zeros(int(end[-1]), dtype=torch.int8, device=DEV)
    V = torch.empty_like(K)
    K[first], V[first] = (c == v).to(torch.int8) + (c1 == v).to(torch.int8), v
    V[first[ins] + 1] = c1[ins]
    return K, V, first


if __name__ == '__main__':
    G = limit_growths(6)
    print('# growths of steps 1 to 6 of the limit rule from uniform rows: ' + ' '.join('%.9f' % g for g in G))
    torch.manual_seed(7)
    S = 1000000
    c, v = start(20 * S)
    firsts = []
    for t in range(4):
        K, v, first = step(c, v)
        firsts.append(first)
        c = torch.roll(K, -S)
    print('# ancestors of run 500000 after four steps of slip 1000000, in units of S: choices, found, formula')
    for e in ((0, 0, 1), (0, 1, 0), (1, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0), (1, 1, 1)):
        x = 500000
        formula, w = x / S / (G[0] * G[1] * G[2] * G[3]), 1.0
        for g, on in zip(G, e):
            w /= g
            formula += on * w
        for t in (3, 2, 1, 0):
            x = int(torch.searchsorted(firsts[t], torch.tensor([x], device=DEV), right=True)[0]) - 1 + (e[t - 1] * S if t else 0)
        print(''.join(map(str, e)), '%.4f %.4f' % (x / S, formula))
    del firsts
    print('# slip, then growth of steps 1 to 6 minus that of the limit rule, 1e-5, standard error in brackets; %d circles of %d runs' % (CIRCLES, RUNS))
    for S in map(int, sys.argv[1:] or (8, 16, 24, 32, 48, 64, 128, 1000)):
        rows = []
        for i in range(CIRCLES):
            torch.manual_seed(1000 * S + i)
            c, v = start(RUNS)
            row = []
            for t in range(6):
                n = len(c)
                K, v, _ = step(c, v)
                row.append(len(K) / n)
                c = torch.roll(K, -S)
            rows.append(row)
        X = (np.array(rows) - G) * 1e5
        print('S=%d ' % S + ' '.join('%+.1f(%.1f)' % z for z in zip(X.mean(0), X.std(0, ddof=1) / CIRCLES ** .5)), flush=True)
