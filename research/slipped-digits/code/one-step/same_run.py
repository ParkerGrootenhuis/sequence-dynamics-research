"""(1) Dependence of count and digit of ONE run in the limit rule's steady state X*.
(2) Aperiodicity of the 'block chain' used for the first steps from a Markov product start."""
import itertools, math
import numpy as np
import lawtools as L
C, V, g = L.steady(6, 150)
C2, V2 = C.copy(), V.copy()
for k in range(6, 2, -1):
    C2 = C2.reshape(-1, 3).sum(1); V2 = V2.reshape(-1, 3).sum(1)
# joint law of (k', v') of one new run, from independent 2-windows (counts c0 c1, digits v0 v1)
J = np.zeros((3, 3))
for c in itertools.product(range(3), repeat=2):
    for v in itertools.product(range(3), repeat=2):
        if v[0] == v[1]: continue
        w = C2[L.widx(c)] * V2[L.widx(v)]
        for s in (0, 1):
            r = L.new_runs(c, v, s, 1)
            if r is None: continue
            J[r[0][0] - 1, r[1][0]] += w
J /= J.sum()
P = np.outer(J.sum(1), J.sum(0))
print('one run of the limit state: P(count, digit) =\n', np.round(J, 4))
print('l1 distance from independence %.4f, Phi2 %.4f, growth %.10f' % (abs(J - P).sum(), ((J - P) ** 2 / P).sum(), g))
print('mean count %.6f, 2/growth %.6f' % ((J.sum(1) * np.array([1, 2, 3])).sum(), 2 / g))

# (2) block chain for i.i.d. uniform counts and digits that change to a uniform other symbol
states = [(c, v) for c in range(3) for v in range(3)]          # aligned pair a = (c, v)
def p_a(a, b):                                                   # transition a -> b
    return (1 / 3) * (0.5 if b[1] != a[1] else 0.0)
Z = [(a, b) for a in states for b in states if p_a(a, b) > 0]  # Z_x = (a_x, a_{x+1})
def blen(z):
    (c0, v0), (c1, v1) = z
    return 2 if (c1 != v0 and c1 != v1) else 1
W = [(z, i) for z in Z for i in range(blen(z))]
idx = {w: n for n, w in enumerate(W)}
succ = {w: [] for w in W}
for (z, i) in W:
    if i + 1 < blen(z): succ[(z, i)].append((z, i + 1))
    else:
        for z2 in Z:
            if z2[0] == z[1]: succ[(z, i)].append((z2, 0))
# period = gcd over edges of (level(u) + 1 - level(v)) from a BFS tree
start = W[0]; level = {start: 0}; queue = [start]
for u in queue:
    for v in succ[u]:
        if v not in level: level[v] = level[u] + 1; queue.append(v)
per = 0
for u in W:
    for v in succ[u]:
        per = math.gcd(per, level[u] + 1 - level[v])
print('block chain: %d states, all reached: %s, period %d' % (len(W), len(level) == len(W), per))
