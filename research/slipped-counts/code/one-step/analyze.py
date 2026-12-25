"""Statistics of slip-S states from saved joint 5-window tables.

python3 analyze.py PREFIX [PREFIX ...]      (reads PREFIX.joint0, PREFIX.joint1, PREFIX.joint2)

For the law mu of aligned 5-windows (c_i..c_i+4, v_i..v_i+4) at the last generation:
  growth      g(mu) = 1 + P(insertion)
  gprod       growth of the product of the marginals (counts and digits made independent)
  e_j         one-step defect: || Pi N L(mu) - Pi N L(Pi mu) ||_j, new count + new digit j-windows (sum of |.|)
              = how far the marginals are from being steady for the limit rule (for a steady mu)
  dep_J       || mu_J - Pi mu_J ||, joint J-windows against the product of marginals
  MI3         mutual information of 3 counts and 3 digits, bias removed (nats)
  dX_j        distance of the marginals from the limit rule's steady state X* on j-windows
"""
import sys
import numpy as np
import lawtools as L

LAMBDA = 1.26541030380713
XSTAR = {}


def xstar(j):
    if j not in XSTAR:
        C, V, g = L.steady(max(j, 6), 150)
        K = max(j, 6)
        for k in range(K, j, -1):
            C = C.reshape(-1, 3).sum(1)
            V = V.reshape(-1, 3).sum(1)
        XSTAR[j] = (C, V)
    return XSTAR[j]


def reduce_to(joint, J):
    x = joint.copy()
    for k in range(5, J, -1):
        x = L.shrink(x, k)
    return x


def stats(raw):
    n = raw.sum()
    mu5 = raw / n
    out = {'n': n}
    out['growth'] = L.growth_of(mu5, 5)
    C5, V5 = L.marginals(mu5, 5)
    out['gprod'] = L.gprod(C5, V5, 5)
    out['direct'] = out['growth'] - out['gprod']
    for j in (1, 2, 3, 4):
        mu = reduce_to(mu5, j + 1)
        C, V = L.marginals(mu, j + 1)
        a = L.step_marginals(mu, j)
        b = L.step_marginals(L.product(C, V), j)
        out['e%d' % j] = abs(a[0] - b[0]).sum() + abs(a[1] - b[1]).sum()
        out['e%dc' % j] = abs(a[0] - b[0]).sum()
        out['e%dv' % j] = abs(a[1] - b[1]).sum()
    for J in (1, 2, 3, 4, 5):
        mu = reduce_to(mu5, J)
        C, V = L.marginals(mu, J)
        out['dep%d' % J] = abs(mu - L.product(C, V)).sum()
    out['MI3'] = L.mutual_information(reduce_to(mu5, 3), 3, n)
    for j in (1, 2, 3, 4):
        mu = reduce_to(mu5, j)
        C, V = L.marginals(mu, j)
        Cs, Vs = xstar(j)
        out['dX%d' % j] = abs(C - Cs).sum() + abs(V - Vs).sum()
    out['gX'] = out['gprod'] - LAMBDA
    return out


def load(prefix, g=0):
    return np.fromfile('%s.joint%d' % (prefix, g), dtype=np.uint64).astype(float)


if __name__ == '__main__':
    cols = ['growth', 'direct', 'gX', 'e1', 'e2', 'e3', 'e4', 'dep1', 'dep3', 'dep5', 'MI3', 'dX1', 'dX4']
    print('%-22s %9s ' % ('run', 'runs') + ' '.join('%10s' % c for c in cols))
    for p in sys.argv[1:]:
        s = stats(load(p))
        print('%-22s %9.2e ' % (p.split('/')[-1], s['n']) + ' '.join(
            ('%10.6f' % s[c]) if c == 'growth' else ('%10.2e' % s[c]) for c in cols))
