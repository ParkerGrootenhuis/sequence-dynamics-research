#!/usr/bin/env python3
"""Prove that each growth polynomial has the full symmetric group as its Galois group.

Usage: python3 research/algebraic-profile/code/galois.py

Input: the factor degrees of each polynomial H (degree n) modulo several primes, from
research/nc4/code/ddf.c, saved in the projects' data/factorisations/. If H mod p is squarefree of
degree n, the Galois group G contains a permutation whose cycle lengths are those degrees (Dedekind).

 1. Irreducible, so G is transitive: a proper factor's degree would be a subset sum of the cycle
    lengths at every prime, and no degree is. Two leftovers are closed separately. Blind sum leaves
    18, excluded by research/nc-variants/code/exclude_small_factors.py. NC4 own length twice leaves
    1: H is monic, so that means an integer root dividing H(0); all such divisors are tested here.
 2. Primitive: suppose G permuted blocks of size b, 1 < b < n. The longest cycle, of length l, runs
    through some number k of blocks, k | l. The cycles inside those k blocks all have length
    divisible by k, and their lengths sum to b*k. For every b, some prime allows no such k.
 3. Some permutation has a cycle of prime length q <= n-3 with q dividing no other cycle length. A
    power of it is a single q-cycle. By Jordan's theorem a primitive group containing one contains
    the alternating group A_n.
 4. Some permutation is odd (n minus the number of cycles is odd), so G is all of S_n.

Standard library only. Written for this repository."""
import glob, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from polynomials import RESEARCH, SOURCES, load

KNOWN_EXCLUSIONS = {"blind_sum": {18}}


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def is_prime(q):
    return q > 1 and all(q % d for d in range(2, int(q ** 0.5) + 1))


def cycle_types(name):
    out = {}
    for fn in glob.glob(os.path.join(RESEARCH, "*", "data", "factorisations", f"{name}_*.log")):
        if not re.fullmatch(re.escape(name) + r"_\d+\.log", os.path.basename(fn)):
            continue                                        # nc4_*.log also matches nc4_twice_*.log
        txt = open(fn).read(); m = re.search(r"FACTOR DEGREES p=(\d+):([\d ]+)", txt)
        if m and "(squarefree)" in txt:
            out[int(m[1])] = sorted(map(int, m[2].split()))
    return dict(sorted(out.items()))


def subset_sums(lengths):
    bits = 1
    for d in lengths:
        bits |= bits << d
    return bits


def block_size_possible(T, n, b):
    longest, rest = T[-1], T[:-1]
    for k in divisors(longest):
        need = b * k - longest
        if k <= n // b and need >= 0 and subset_sums(x for x in rest if x % k == 0) >> need & 1:
            return True
    return False


def has_integer_root(H):
    def value(x):
        v = 0
        for c in H:
            v = v * x + c
        return v
    return H[-1] == 0 or any(value(s * d) == 0 for d in divisors(abs(H[-1])) for s in (1, -1))


def prove(name, n):
    types = cycle_types(name)
    if not types or any(sum(T) != n for T in types.values()):
        return False, "missing or inconsistent factorisations"
    common = -1
    for T in types.values():
        common &= subset_sums(T)
    left = {d for d in range(1, n // 2 + 1) if common >> d & 1}
    note = f"; factor degree(s) {sorted(left)} excluded separately" if left else ""
    if 1 in left and not has_integer_root(load(name)):
        left.discard(1)
    if left - KNOWN_EXCLUSIONS.get(name, set()):
        return False, f"irreducibility not shown, degrees left {sorted(left)[:5]}"
    blocks = [b for b in divisors(n)[1:-1] if all(block_size_possible(T, n, b) for T in types.values())]
    if blocks:
        return False, f"block sizes not excluded: {blocks}"
    cyc = [(q, p) for p, T in types.items() for q in T
           if is_prime(q) and q <= n - 3 and sum(x % q == 0 for x in T) == 1]
    odd = [p for p, T in types.items() if (n - len(T)) % 2]
    if not cyc or not odd:
        return False, "no prime cycle" if not cyc else "no odd permutation"
    q, p = max(cyc)
    return True, f"G = S_{n}: {len(types)} primes, {q}-cycle from p={p}, odd permutation from p={odd[0]}{note}"


if __name__ == "__main__":
    bad = 0
    for name, (label, n, _, _) in SOURCES.items():
        ok, msg = prove(name, n); bad += not ok
        print(("PASS " if ok else "FAIL ") + f"{label}: {msg}")
    print("all Galois groups are full symmetric groups" if not bad else f"{bad} failure(s)")
    sys.exit(bool(bad))
