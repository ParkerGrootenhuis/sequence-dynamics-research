"""Seed-averaged statistics for batch runs  runs/c_S{S}_s{seed}.joint0.

For each slip S:
  growth    instantaneous growth g(mu) at the last generation, mean over seeds
  direct    g(mu) - g(Pi mu): the part of the growth caused directly by dependence (mean, standard error)
  gX        g(Pi mu) - lambda*: the part caused by the marginals having moved
  E_j       || mean over seeds of [Pi N L(mu) - Pi N L(Pi mu)] ||_1 on new j-windows (counts + digits):
            the one-step defect, the statement W; 'floor' = what pure noise would give (from the standard errors)
  MI3       mutual information of 3 counts and 3 digits, bias removed, mean over seeds
"""
import glob
import re
import sys
import numpy as np
import lawtools as L
from analyze import reduce_to, LAMBDA, load


def vectors(raw):
    n = raw.sum()
    mu5 = raw / n
    out = {}
    for j in (1, 2, 3, 4):
        mu = reduce_to(mu5, j + 1)
        C, V = L.marginals(mu, j + 1)
        a = L.step_marginals(mu, j)
        b = L.step_marginals(L.product(C, V), j)
        out[j] = np.concatenate([a[0] - b[0], a[1] - b[1]])
    g = L.growth_of(mu5, 5)
    C5, V5 = L.marginals(mu5, 5)
    gp = L.gprod(C5, V5, 5)
    out['g'], out['direct'], out['gX'] = g, g - gp, gp - LAMBDA
    out['MI3'] = L.mutual_information(reduce_to(mu5, 3), 3, n)
    out['n'] = n
    return out


def summarize(pattern, label_re):
    files = sorted(glob.glob(pattern))
    groups = {}
    for f in files:
        m = re.search(label_re, f)
        groups.setdefault(int(m.group(1)), []).append(f[:-len('.joint0')])
    rows = []
    for S in sorted(groups, key=lambda s: (s < 0, s)):
        vs = [vectors(load(p)) for p in groups[S]]
        k = len(vs)
        row = {'S': S, 'k': k, 'n': np.mean([v['n'] for v in vs])}
        for key in ('g', 'direct', 'gX', 'MI3'):
            x = np.array([v[key] for v in vs])
            row[key] = x.mean(); row[key + '_se'] = x.std(ddof=1) / np.sqrt(k) if k > 1 else np.nan
        for j in (1, 2, 3, 4):
            X = np.array([v[j] for v in vs])
            m, se = X.mean(0), X.std(0, ddof=1) / np.sqrt(k)
            row['E%d' % j] = abs(m).sum()
            row['F%d' % j] = 0.798 * se.sum()        # expected l1 norm of pure noise with these errors
            row['E%d_l2' % j] = max(0.0, (m ** 2).sum() - (se ** 2).sum()) ** 0.5   # debiased l2
        rows.append(row)
    return rows


if __name__ == '__main__':
    pattern = sys.argv[1] if len(sys.argv) > 1 else 'runs/c_S*_s*.joint0'
    rows = summarize(pattern, r'_S(-?\d+)_s')
    print('%5s %2s %9s %10s %18s %18s %9s %9s %9s %9s %9s %9s %9s %9s %9s' % (
        'S', 'k', 'runs', 'growth', 'direct (se)', 'gX (se)', 'E1', 'floor1', 'E2', 'floor2', 'E3', 'floor3',
        'E4', 'floor4', 'MI3'))
    for r in rows:
        print('%5d %2d %9.2e %10.6f %9.2e (%6.1e) %9.2e (%6.1e) %9.2e %9.2e %9.2e %9.2e %9.2e %9.2e %9.2e %9.2e %9.2e' % (
            r['S'], r['k'], r['n'], r['g'], r['direct'], r['direct_se'], r['gX'], r['gX_se'],
            r['E1'], r['F1'], r['E2'], r['F2'], r['E3'], r['F3'], r['E4'], r['F4'], r['MI3']))
