"""
Identify the cyclotomic part of the BM recurrence polynomial exactly and strip it.
For each prime p in the BM output: f_p(x) = x^D + c1 x^(D-1) + ... + cD (mod p).
Phi_n (integer polynomials, n <= NMAX) are tested for divisibility with multiplicity mod two large
primes; the same exponents must hold for every prime (consistency check). Writes ddf inputs
"p D' coeffs(low->high)" for the stripped polynomial H mod each prime.
Usage: python3 strip.py bm_output tag
"""
import sys, json
NMAX = 120

def polymul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): r[i + j] += x * y
    return r

def polydiv_exact_int(a, b):      # a / b over Z, b monic, coefficients low->high
    a = a[:]; q = [0] * (len(a) - len(b) + 1)
    for i in range(len(a) - 1, len(b) - 2, -1):
        c = a[i]
        if c:
            q[i - len(b) + 1] = c
            for j, y in enumerate(b): a[i - len(b) + 1 + j] -= c * y
    assert all(x == 0 for x in a[:len(b) - 1]), 'not exact'
    return q

PHI = {}
for n in range(1, NMAX + 1):
    num = [-1] + [0] * (n - 1) + [1]          # x^n - 1
    for d in range(1, n):
        if n % d == 0: num = polydiv_exact_int(num, PHI[d])
    PHI[n] = num

def divmod_p(a, b, p):            # a / b mod p, b monic; returns (q, remainder_is_zero)
    a = a[:]; db = len(b) - 1; q = [0] * max(1, len(a) - db)
    for i in range(len(a) - 1, db - 1, -1):
        c = a[i] % p
        if c:
            q[i - db] = c
            for j, y in enumerate(b): a[i - db + j] = (a[i - db + j] - c * y) % p
    return q, all(x % p == 0 for x in a[:db])

def load(fn):
    out = {}
    for line in open(fn):
        v = list(map(int, line.split()))
        p, D, c = v[0], v[1], v[2:]
        out[p] = [c[D - k] % p for k in range(D + 1)]        # low -> high
    return out

def cyclo_exponents(f, p):
    exps = {}; g = f
    for n in range(1, NMAX + 1):
        b = [x % p for x in PHI[n]]
        while len(g) - 1 >= len(b) - 1:
            q, ok = divmod_p(g, b, p)
            if not ok: break
            exps[n] = exps.get(n, 0) + 1; g = q
    return exps, g

if __name__ == '__main__':
    fn, tag = sys.argv[1], sys.argv[2]
    polys = load(fn)
    big = sorted(polys)[-2:]
    E = [cyclo_exponents(polys[p], p)[0] for p in big]
    print('cyclotomic exponents mod', big[0], E[0]); print('cyclotomic exponents mod', big[1], E[1])
    assert E[0] == E[1], 'large primes disagree'
    exps = E[0]
    C = [1]
    for n, e in exps.items():
        for _ in range(e): C = polymul(C, PHI[n])
    degC = len(C) - 1
    res = {}
    for p, f in sorted(polys.items()):
        H, ok = divmod_p(f, [x % p for x in C], p)
        assert ok, f'cyclotomic part does not divide mod {p}'
        D2 = len(H) - 1
        # sanity: H has no further cyclotomic factors mod p (n <= NMAX)
        extra, _ = cyclo_exponents(H, p)
        with open(f'ddf_{tag}_{p}.in', 'w') as fo:
            fo.write(f"{p} {D2} " + " ".join(map(str, H)) + "\n")
        res[p] = (len(f) - 1, D2, extra)
        print(f"p={p}: recurrence degree {len(f)-1}, cyclotomic part degree {degC}, stripped degree {D2}, further Phi_n factors mod p: {extra or 'none'}")
    json.dump({'cyclotomic_exponents': exps, 'stripped_degree': len(polys[big[0]]) - 1 - degC}, open(f'strip_{tag}.json', 'w'))
