"""Run-level dependence at offset d, and the predicted resonance offsets.

python3 offsets.py PREFIX S [depth]

PREFIX.offs has, for each d, 3x3 tables of (k_y, v_{y+d}), (v_y, v_{y+d}), (k_y, k_{y+d}).
Phi2(d) = sum (p_ab - p_a p_b)^2 / (p_a p_b), minus its bias 4/N for independent data.
The aligned pair of slip S is (k_{x+S}, v_x): that is the kv table at d = -S.

Resonances (heuristic): dependence at run offset d after a step comes from dependence at offsets
d/lambda and d/lambda +- S one step earlier. Starting from d = 0 (count and digit of one run), the
offsets in units of S form R = {0} closed under r -> lambda r, lambda (r + 1), lambda (r - 1).
"""
import sys
import numpy as np

LAM = 1.26541


def phi2(t):
    t = np.asarray(t, float).reshape(3, 3)
    N = t.sum()
    p = t / N
    a, b = p.sum(1), p.sum(0)
    m = np.outer(a, b)
    ok = m > 0
    rows, cols = (a > 0).sum(), (b > 0).sum()
    return ((p - m)[ok] ** 2 / m[ok]).sum() - (rows - 1) * (cols - 1) / N, N


def resonances(depth, lam=LAM):
    R = {0.0: 0}
    frontier = [0.0]
    for d in range(1, depth + 1):
        new = []
        for r in frontier:
            for x in (lam * r, lam * (r + 1), lam * (r - 1)):
                key = round(x, 9)
                if key not in R:
                    R[key] = d
                    new.append(key)
        frontier = new
    return R


def load(prefix):
    rows = np.loadtxt(prefix + '.offs', dtype=np.int64)
    d = rows[:, 0]
    return d, rows[:, 1:10], rows[:, 10:19], rows[:, 19:28]


if __name__ == '__main__':
    prefix, S = sys.argv[1], int(sys.argv[2])
    depth = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    d, kv, vv, kk = load(prefix)
    P = np.array([[phi2(t)[0] for t in tab] for tab in (kv, vv, kk)])
    N = phi2(kv[0])[1]
    print('# samples per offset %.3g, noise of Phi2 about %.1e' % (N, np.sqrt(8) / N))
    R = resonances(depth)
    near = sorted((r, k) for r, k in R.items() if abs(r) * S <= abs(d).max())
    print('# resonances r (depth) within range:', ' '.join('%.3f(%d)' % (r, k) for r, k in near))
    print('%6s %8s %11s %11s %11s  %s' % ('d', 'd/S', 'Phi2 kv', 'Phi2 vv', 'Phi2 kk', 'nearest resonance'))
    for i, x in enumerate(d):
        r = min(R, key=lambda q: abs(q * S - x))
        print('%6d %8.3f %11.3e %11.3e %11.3e  %.3f(%d)%s' % (x, x / S, P[0, i], P[1, i], P[2, i], r, R[r],
              '   <- aligned pair' if x == -S else ''))
