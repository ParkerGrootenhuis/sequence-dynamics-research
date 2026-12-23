#!/usr/bin/env python3
"""Prove the exact algebraic degree of the growth constants of NC Range (73) and NC Consensus (127).

Usage: python3 nc_exact.py range|consensus GRAPH   (GRAPH is written by nc_verify; standard library only)

H is data/Range.csv or data/Consensus.csv, and P is recurrence.json in data/range or data/consensus.
All arithmetic is exact.

 1. The graph's dominant part is a strongly connected set of states. rho is its growth constant. A
    positive integer vector v gives min (Mv)_i/v_i <= rho <= max (Mv)_i/v_i (Collatz-Wielandt),
    which encloses rho in a short rational interval. Every other strongly connected set is shown,
    in the same way, to grow more slowly.
 2. P annihilates the lengths s_t descending from one state of that set, for every t: with
    y = P(M)*lengths, the entry of M^t y at that state is 0 for t = 0..n-1, hence for all t by
    Cayley-Hamilton. Since s_t grows like a positive multiple of rho^t (possibly times a periodic
    factor), P(rho) = 0.
 3. H divides P exactly, and the cofactor has no root in the interval. So H(rho) = 0.
 4. H is irreducible: the degrees of its factors modulo several primes leave no degree for a proper
    factor.
Written for this repository."""
import csv, json, os, sys
from fractions import Fraction
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
RULES = {"range": ("NC Range", "Range.csv", 73), "consensus": ("NC Consensus", "Consensus.csv", 127)}
PRIMES = [65537, 786433, 5767169, 23068673, 167772161]


def components(n, out):
    """strongly connected components (Tarjan, iterative)"""
    num, low, on, stack, comps, count = [0] * n, [0] * n, [False] * n, [], [], 0
    for root in range(n):
        if num[root]:
            continue
        work = [(root, iter(out[root]))]; count += 1; num[root] = low[root] = count; stack.append(root); on[root] = True
        while work:
            v, it = work[-1]
            for w in it:
                if not num[w]:
                    count += 1; num[w] = low[w] = count; stack.append(w); on[w] = True
                    work.append((w, iter(out[w]))); break
                if on[w]:
                    low[v] = min(low[v], num[w])
            else:
                work.pop()
                if work:
                    low[work[-1][0]] = min(low[work[-1][0]], low[v])
                if low[v] == num[v]:
                    c = []
                    while True:
                        w = stack.pop(); on[w] = False; c.append(w)
                        if w == v:
                            break
                    comps.append(sorted(c))
    return comps


def restrict(comp, out):
    at = {v: i for i, v in enumerate(comp)}
    return [[(at[w], c) for w, c in out[v].items() if w in at] for v in comp]


def enclose(rows, steps):
    """rational bounds for the spectral radius of an irreducible nonnegative integer matrix"""
    n = len(rows); x = [1.0] * n
    for _ in range(steps):                                    # power iteration on M + 1, only to find a good vector
        y = [x[i] + sum(c * x[j] for j, c in r) for i, r in enumerate(rows)]; m = max(y); x = [a / m for a in y]
    v = [max(1, int(a * 10 ** 15)) for a in x]
    q = [Fraction(sum(c * v[j] for j, c in r), v[i]) for i, r in enumerate(rows)]
    return min(q), max(q)


def value(p, x):
    v = 0
    for c in p:
        v = v * x + c
    return v


def divide(p, d):
    a, q = p[:], []
    for i in range(len(p) - len(d) + 1):
        c = a[i]; q.append(c)
        for j, y in enumerate(d):
            a[i + j] -= c * y
    return q, a[len(q):]


def factor_degrees(h, p):
    """degrees of the irreducible factors of h mod p, or None if not squarefree"""
    def trim(a):
        while a and a[0] % p == 0:
            a = a[1:]
        return a
    def rem(a, b):
        a = [c % p for c in a]; inv = pow(b[0], -1, p)
        while len(a) >= len(b):
            c = a[0] * inv % p
            if c:
                for j, y in enumerate(b):
                    a[j] = (a[j] - c * y) % p
            a = a[1:]
        return trim(a)
    def gcd(a, b):
        a, b = trim(a), trim(b)
        while b:
            a, b = b, rem(a, b)
        inv = pow(a[0], -1, p); return [c * inv % p for c in a]
    def mul(a, b, m):
        if not a or not b:
            return []
        o = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                o[i + j] += x * y
        return rem(o, m)
    f = [c % p for c in h]; n = len(f) - 1
    if len(gcd(f, [c * (n - i) % p for i, c in enumerate(f[:-1])])) > 1:
        return None
    x = [1, 0]; g, degrees, d = x, [], 0
    while 2 * (d + 1) <= len(f) - 1:
        d += 1; r, b, e = [1], g, p
        while e:
            if e & 1:
                r = mul(r, b, f)
            b = mul(b, b, f); e >>= 1
        g = r; diff = [0] * (max(len(g), 2) - len(g)) + g; diff[-2] = (diff[-2] - 1) % p
        w = gcd(f, diff) if trim(diff) else f
        if len(w) > 1:
            degrees += [d] * ((len(w) - 1) // d); q = []; a = f[:]
            for i in range(len(f) - len(w) + 1):
                c = a[i] % p; q.append(c)
                for j, y in enumerate(w):
                    a[i + j] -= c * y
            f = q; g = rem(g, f) if len(f) > 1 else []
    if len(f) > 1:
        degrees.append(len(f) - 1)
    return sorted(degrees)


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in RULES:
        sys.exit(__doc__)
    name, table, degree = RULES[sys.argv[1]]
    tok = iter(open(sys.argv[2]).read().split()); n, m = int(next(tok)), int(next(tok)); out = [{} for _ in range(n)]
    for _ in range(m):
        i, j, c = int(next(tok)), int(next(tok)), int(next(tok)); out[i][j] = c
    length = [int(next(tok)) for _ in range(n)]
    rows = {int(r[0]): int(r[1]) for r in list(csv.reader(open(os.path.join(DATA, table))))[1:]}
    H = [rows.get(i, 0) for i in range(max(rows), -1, -1)]; P = json.load(open(os.path.join(DATA, sys.argv[1], "recurrence.json")))
    ok = H[0] == P[0] == 1 and len(H) == degree + 1

    comps = [c for c in components(n, out) if len(c) > 1 or c[0] in out[c[0]]]; comps.sort(key=len, reverse=True)
    comp = comps[0]; M = restrict(comp, out); lo, hi = enclose(M, 6000)
    others = max((enclose(restrict(c, out), 3000)[1] for c in comps[1:]), default=0)
    good = hi - lo < Fraction(1, 10 ** 9) and others < lo; ok &= good
    print(f"{'PASS' if good else 'FAIL'} 1. dominant component {len(comp)} of {n} states; rho in [{float(lo):.12f}, {float(hi):.12f}]; "
          f"every other component below {float(others):.4f}")

    w = [length[i] for i in comp]; y = [0] * len(w)
    apply = lambda v: [sum(c * v[j] for j, c in r) for r in M]
    for c in P:
        y = [a + c * b for a, b in zip(apply(y), w)]
    good = True
    for t in range(len(comp)):
        if y[0]:
            good = False; break
        if not any(y):
            break
        y = apply(y)
    ok &= good; print(f"{'PASS' if good else 'FAIL'} 2. the degree-{len(P) - 1} polynomial P annihilates the lengths for every t")

    q, r = divide(P, H); mid, half = (lo + hi) / 2, (hi - lo) / 2; mid = Fraction(int(mid * 10 ** 14), 10 ** 14); half += Fraction(1, 10 ** 14)
    slope = value([abs(c) * (len(q) - 1 - i) for i, c in enumerate(q[:-1])], mid + half)   # bounds |q'| on the interval
    good = not any(r) and abs(value(q, mid)) > half * slope; ok &= good
    print(f"{'PASS' if good else 'FAIL'} 3. H (degree {len(H) - 1}) divides P, and the cofactor has no root in the interval")

    left = None
    for p in PRIMES:
        d = factor_degrees(H, p)
        if d is None:
            continue
        assert sum(d) == len(H) - 1
        s = {0}
        for k in d:
            s |= {a + k for a in s}
        left = s if left is None else left & s; print(f"     mod {p}: factor degrees {' '.join(map(str, d))}")
    good = left == {0, len(H) - 1}; ok &= good; print(f"{'PASS' if good else 'FAIL'} 4. H is irreducible")
    print(f"{name}: growth constant of degree {degree} PROVED" if ok else "NOT PROVED"); sys.exit(not ok)


if __name__ == "__main__":
    main()
