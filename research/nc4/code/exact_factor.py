"""Exact division of the integer recurrence polynomial P by its cyclotomic part.
Usage: python3 exact_factor.py P.json cyclotomic.json H_out.json
P.json lists coefficients leading first (x^d + c1 x^(d-1) + ...), as bm.cpp prints them.
Requires the division to be exact over Z and H monic. Written for this repository."""
import json, sys
from sympy import cyclotomic_poly, Poly, symbols
P = json.load(open(sys.argv[1])); cyc = json.load(open(sys.argv[2]))
x = symbols("x")
orders = cyc["cyclotomic_exponents"]
C = [1]
for n, mult in (orders.items() if isinstance(orders, dict) else [(o, 1) for o in orders]):
    phi = [int(c) for c in Poly(cyclotomic_poly(int(n), x), x).all_coeffs()]
    for _ in range(int(mult)):
        C = [sum(C[i] * phi[k - i] for i in range(max(0, k - len(phi) + 1), min(k, len(C) - 1) + 1)) for k in range(len(C) + len(phi) - 1)]
# long division, leading-first lists, C monic
rem = list(P); q = []
for i in range(len(P) - len(C) + 1):
    c = rem[i]; q.append(c)
    if c:
        for j in range(1, len(C)): rem[i + j] -= c * C[j]
r = rem[len(P) - len(C) + 1:]
assert all(v == 0 for v in r), "division by the cyclotomic part is not exact"
assert q[0] == 1
print(f"P (degree {len(P)-1}) = cyclotomic part (degree {len(C)-1}) x H (degree {len(q)-1}), remainder zero; H monic integer, "
      f"max coefficient {max(len(str(abs(v))) for v in q)} digits")
json.dump(q, open(sys.argv[3], "w"))
