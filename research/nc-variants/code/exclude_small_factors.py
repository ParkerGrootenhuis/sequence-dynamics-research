"""Blind p + l: rule out the two factor degrees the modular certificate leaves (2 and 18).

Every root of H is an eigenvalue of the nonnegative dominant-component matrix, so its absolute
value is at most rho = 1.3955677757. A monic integer factor of degree d therefore has
|coefficient of x^(d-k)| <= C(d,k) rho^k (Vieta).

Degree 2: the constant term c satisfies 0 < |c| < rho^2 < 2 (c = 0 would make 0 a root, and
H(0) is nonzero mod every prime), so c = +-1 and |b| <= 2 rho < 3. None of these ten quadratics
divides H modulo any of the twelve primes.

Degree 18: mod 5767169 the factor degrees are 2, 18, 29, 122, 156, 496, 2407, 4276. The only
subset summing to 18 is {18}, so a degree-18 factor would reduce to the unique irreducible
degree-18 factor mod 5767169. Every coefficient bound is below 5767169/2, so the factor would
equal the centred lift of that modular factor. The lift breaks the bounds, so no such factor exists.
Run from the directory holding ddf_blind_sum_<p>.in (written by strip.py). About one minute.
"""
import glob
from math import comb
import numpy as np

RHO = 1.3955677757

def load(p):
    v = list(map(int, open(f'ddf_blind_sum_{p}.in').read().split()))
    return np.array(v[2:], dtype=np.int64)            # low -> high, monic

def trim(a):
    nz = np.nonzero(a)[0]
    return a[:nz[-1] + 1] if len(nz) else a[:0]

def red(a, H, p):                                     # a mod H; needs p*p*deg < 2^63
    a = a % p; n = len(H) - 1
    for i in range(len(a) - 1, n - 1, -1):
        c = a[i] % p
        if c:
            a[i - n:i + 1] -= c * H
        if (i & 63) == 0:
            a %= p
    return (a % p)[:n]

def powx(b, e, H, p):
    r = np.array([1], dtype=np.int64)
    while e:
        if e & 1:
            r = red(np.convolve(r, b), H, p)
        e >>= 1
        if e:
            b = red(np.convolve(b, b), H, p)
    return r

def pmod(a, b, p):
    a = a.copy() % p; inv = pow(int(b[-1]), -1, p); db = len(b) - 1
    for i in range(len(a) - 1, db - 1, -1):
        c = (a[i] * inv) % p
        if c:
            a[i - db:i + 1] = (a[i - db:i + 1] - c * b) % p
    return trim(a[:db] % p)

def gcd(a, b, p):
    a, b = trim(a % p), trim(b % p)
    while len(b):
        a, b = b, pmod(a, b, p)
    return (a * pow(int(a[-1]), -1, p)) % p

def pdiv(a, b, p):
    a = a.copy() % p; db = len(b) - 1; q = np.zeros(len(a) - db, dtype=np.int64)
    for i in range(len(a) - 1, db - 1, -1):
        c = a[i] % p; q[i - db] = c
        if c:
            a[i - db:i + 1] = (a[i - db:i + 1] - c * b) % p
    return q

def divides(f, p):                                    # does integer f divide H mod p (exact ints)
    h = [int(x) for x in load(p)]; f = [x % p for x in f]; d = len(f) - 1
    for i in range(len(h) - 1, d - 1, -1):
        q = h[i] % p
        if q:
            for j in range(d + 1):
                h[i - d + j] = (h[i - d + j] - q * f[j]) % p
    return all(x % p == 0 for x in h[:d])

primes = sorted(int(fn.split('_')[-1][:-3]) for fn in glob.glob('ddf_blind_sum_*.in'))
assert all(load(p)[0] % p for p in primes), 'H(0) = 0 mod some prime'
quads = [[c, b, 1] for b in range(-2, 3) for c in (-1, 1)]
hits = [(q, p) for q in quads for p in primes if divides(q, p)]
print(f'degree 2: {len(quads)} candidate quadratics, divisibility mod {len(primes)} primes found {len(hits)} times')
assert not hits

p = 5767169; H = load(p)
F = [np.array([0, 1], dtype=np.int64)]
for k in range(18):
    F.append(powx(F[-1], p, H, p))                    # x^(p^k) mod H
def g(k):
    d = np.pad(F[k].copy(), (0, max(0, 2 - len(F[k])))); d[1] -= 1
    return gcd(H, d, p)
G18, G9, G6 = g(18), g(9), g(6)
lcm = pdiv(np.convolve(G9, G6) % p, gcd(G9, G6, p), p)
F18 = pdiv(G18, gcd(G18, lcm, p), p)
assert len(F18) - 1 == 18, 'expected exactly one degree-18 factor mod 5767169'
lift = [int(x) - p if x > p // 2 else int(x) for x in F18]          # low -> high
bound = [comb(18, k) * RHO ** k for k in range(19)]
assert max(bound) < p / 2
bad = [k for k in range(19) if abs(lift[18 - k]) > bound[k]]
print(f'degree 18: centred lift of the unique degree-18 factor mod {p} breaks the coefficient bound '
      f'at {len(bad)} of 19 positions (largest allowed {max(bound):.0f})')
assert bad
print('No factor of degree 2 or 18, so H (degree 7506) is irreducible given the modular certificate.')
