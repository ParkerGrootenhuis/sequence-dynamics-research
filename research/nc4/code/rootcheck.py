"""
Rule out a degree-1 factor of the stripped polynomial H.
Every root of H is an eigenvalue of the dominant-component matrix A (H divides the minimal
recurrence of a scalar sequence of A), so by Perron-Frobenius its absolute value is at most the
growth constant rho < 2. An integer root would therefore be -1, 0 or 1; check H(r) mod each prime.
Usage: python3 rootcheck.py tag   (reads ddf_<tag>_<p>.in written by strip.py)
"""
import sys, glob
tag = sys.argv[1]
for fn in sorted(glob.glob(f'ddf_{tag}_*.in')):
    v = list(map(int, open(fn).read().split())); p, D, H = v[0], v[1], v[2:]
    vals = {}
    for r in (-1, 0, 1):
        acc = 0
        for c in reversed(H): acc = (acc * r + c) % p
        vals[r] = acc
    print(f"p={p}: H(-1)={vals[-1]}, H(0)={vals[0]}, H(1)={vals[1]} (mod p)", 'no integer root' if all(vals.values()) else 'POSSIBLE ROOT')
