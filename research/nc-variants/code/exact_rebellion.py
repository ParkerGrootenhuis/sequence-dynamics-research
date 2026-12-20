"""Rebellion: remove the modular assumption.

1. Rebuild the integer polynomial H (degree 28) from its reductions mod the primes (CRT).
2. Compute the exact characteristic polynomial of the 41-state dominant-component matrix
   (Faddeev-LeVerrier, exact integers) and check that H divides it.
3. Check that the growth constant rho is a root of H, and write ../data/Rebellion.csv.

Because H is then an exact integer polynomial that divides the characteristic polynomial and has
rho as a root, the modular certificate (certify.py) proves that H is the minimal polynomial of rho.
Run from the directory where build.py and strip.py wrote their files.
"""
import glob, numpy as np
from math import prod
from fractions import Fraction
from collections import Counter
from scipy.sparse.csgraph import connected_components
import scipy.sparse as sp
import build

H = {}
for fn in glob.glob('ddf_rebellion_*.in'):
    v = list(map(int, open(fn).read().split()))
    H[v[0]] = v[2:]                                   # low -> high, monic
P = list(H); Mod = prod(P); D = len(H[P[0]]) - 1
h = []
for j in range(D + 1):
    x = sum(H[p][j] * (Mod // p) * pow(Mod // p, -1, p) for p in P) % Mod
    h.append(x - Mod if x > Mod // 2 else x)
assert max(abs(c) for c in h) < 10 ** 6, 'CRT lift not small; use more primes'

r, lib, st, ed, check = build.build('rebellion')
n = len(st)
A = [[0] * n for _ in range(n)]
for i, e in enumerate(ed):
    for b, c in e.items():
        A[i][b] += c
lab = connected_components(sp.csr_matrix(np.array(A)), directed=True, connection='strong')[1]
def rho_of(L):
    ix = np.where(lab == L)[0]
    return max(abs(np.linalg.eigvals(np.array(A)[np.ix_(ix, ix)].astype(float))))
best = max((L for L, s in Counter(lab).items() if s > 1), key=rho_of)
ix = [i for i in range(n) if lab[i] == best]
B = [[A[i][j] for j in ix] for i in ix]; m = len(B)

def mul(X, Y):
    return [[sum(X[i][t] * Y[t][j] for t in range(m) if X[i][t]) for j in range(m)] for i in range(m)]
Mk = [[0] * m for _ in range(m)]; c = [Fraction(1)]
for k in range(1, m + 1):                             # Faddeev-LeVerrier
    AM = mul(B, Mk)
    Mk = [[AM[i][j] + (c[-1] if i == j else 0) for j in range(m)] for i in range(m)]
    T = mul(B, Mk)
    c.append(-Fraction(sum(T[i][i] for i in range(m)), k))
assert all(x.denominator == 1 for x in c)
cp = [int(x) for x in c][::-1]                        # low -> high

rem = cp[:]
for i in range(len(rem) - 1, D - 1, -1):              # divide by monic h
    q = rem[i]
    for j in range(D + 1):
        rem[i - D + j] -= q * h[j]
assert all(x == 0 for x in rem[:D]), 'H does not divide the characteristic polynomial'
rho = max(abs(np.linalg.eigvals(np.array(B, dtype=float))))
val = sum(cf * rho ** i for i, cf in enumerate(h))
assert abs(val) < 1e-8
with open('Rebellion.csv', 'w') as f:
    f.write('degree,coefficient\n' + ''.join(f'{i},{h[i]}\n' for i in range(D, -1, -1)))
print(f'H has degree {D}, constant term {h[0]}; divides the exact characteristic polynomial (degree {m}) of the '
      f'{m}-state dominant component; H(rho) = {val:.1e} with rho = {rho:.13f}. Wrote Rebellion.csv')
