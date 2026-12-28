# Independent check of the graph part of lock.cpp for small m. Different graph library (scipy), rows as
# lists, and a different test for "column 1 is forced to repeat": follow the set of nodes reachable in
# exactly n steps inside a loop part; column 1 must have one value on every such set.
# Usage: check_lock.py LOCKFILE MMAX   (compares with the lines saved by lock.cpp)
import re, sys
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
def graph(c, m):
    p = len(c); E = []
    for s in range(1 << m):
        r = [s >> i & 1 for i in range(m)]
        for f in range(p):
            for inp in (0, 1):
                row = [int(c[f])] + r + [inp]
                n = [row[i] ^ (row[i+1] | row[i+2]) for i in range(m)]
                E.append((s*p+f, sum(b << i for i, b in enumerate(n))*p + (f+1) % p))
    return np.array(E), p << m
def analyse(c, m):
    E, N = graph(c, m); p = len(c)
    _, comp = connected_components(coo_matrix((np.ones(len(E)), (E[:, 0], E[:, 1])), (N, N)), connection='strong')
    inside = {}
    for a, b in E:
        if comp[a] == comp[b]: inside.setdefault(comp[a], {}).setdefault(int(a), set()).add(int(b))
    good = bad = badn = 0; unsafe = np.zeros(N, bool)
    for k, nb in inside.items():
        S = frozenset([next(iter(nb))]); seen = set(); ok = True
        while S not in seen and ok:
            seen.add(S); ok = len({(x//p) & 1 for x in S}) == 1
            S = frozenset(y for x in S for y in nb[x])
        if ok: good += 1
        else: bad += 1; badn += len(nb); unsafe[list(nb)] = True
    while True:
        new = unsafe.copy(); np.logical_or.at(new, E[:, 0], unsafe[E[:, 1]])
        if (new == unsafe).all(): break
        unsafe = new
    return good, bad, badn, '%.5f' % (1 - unsafe.mean())
n = 0
for l in open(sys.argv[1]):
    q = re.match(r'(\d+) +m= *(\d+) good loops (\d+) .*bad (\d+) with (\d+) nodes, safe ([\d.]+)', l)
    if q and int(q[2]) <= int(sys.argv[2]):
        want = (int(q[3]), int(q[4]), int(q[5]), q[6]); got = analyse(q[1], int(q[2])); n += 1
        if got != want: sys.exit('DIFFERS %s m=%s: %s, saved %s' % (q[1], q[2], got, want))
print('all', n, 'graphs agree with the saved results')
