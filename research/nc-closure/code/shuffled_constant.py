#!/usr/bin/env python3
"""The growth constant of the shuffled model (block size 1) as an algebraic number. Needs sympy; a few seconds.

Unknowns: the growth L and the shares q1, q2, q3 of the counts. With p_j = q_j / (L - 1 + 2 q_j) the equations are
q1 + q2 + q3 = 1,  q1 + 2 q2 + 3 q3 = 2/L,  p1 + p2 + p3 = 1,  L q3 = p1 q1^2 + p2 q2^2 + p3 q3^2.
"""
import sympy as sp

L, q3 = sp.symbols("L q3")
q2 = 2 / L - 1 - 2 * q3
q1 = 1 - q2 - q3
q = (q1, q2, q3)
p = [x / (L - 1 + 2 * x) for x in q]
first = sp.numer(sp.together(sum(p) - 1))
second = sp.numer(sp.together(L * q3 - sum(a * x**2 for a, x in zip(p, q))))
target = sp.Float("1.26748512376", 12)
found = []
for factor, _ in sp.factor_list(sp.resultant(first, second, q3))[1]:
    f = sp.Poly(factor, L)
    if f.degree() and any(abs(sp.im(z)) < 1e-12 and abs(sp.re(z) - target) < 1e-10 for z in f.nroots(n=20, maxsteps=200)):
        found.append(f)
assert len(found) == 1
f = found[0]
assert f.is_irreducible and f.degree() == 12 and abs(f.LC()) == 18
print("irreducible polynomial of degree", f.degree(), "with leading coefficient", f.LC(), ":", f.as_expr())
print("root", [z for z in f.nroots(n=20, maxsteps=200) if abs(sp.im(z)) < 1e-12 and abs(sp.re(z) - target) < 1e-10][0])
print("PASSED")
