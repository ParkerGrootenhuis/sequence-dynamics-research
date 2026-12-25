"""Can two ancestors meet near the steady state?  See FIXED_STEPS.md.  [Numerical]

They can only if  d_1/x + d_2/x^2 + ... + d_n/x^n = 0  for x = 1.26541030380713 and some d in {-1, 0, 1}, not all zero.
All such sums are searched, by cutting them in two halves. d_1 = 1 is enough: a sign and leading zeros only rescale the sum.

  python3 ancestor_equations.py        2 seconds
"""
import numpy as np

X = 1.26541030380713
PROVED, NUMERICAL = 6e-7, 1e-14                             # error of X: PROVEN_DIGITS.md; as computed, not proved


def sums(x, a, b):
    """All sums of d_s / x^s for s = a, ..., b."""
    out = np.zeros(1)
    for s in range(a, b + 1):
        w = x ** -float(s)
        out = np.concatenate([out, out + w, out - w])
    return out


def closest(x, n):
    """Smallest absolute value of a sum with n terms and d_1 = 1."""
    h = n // 2
    A, B = np.sort(1 / x + sums(x, 2, h)), np.sort(-sums(x, h + 1, n))
    i = np.searchsorted(A, B)
    return min(abs(A[np.clip(j, 0, len(A) - 1)] - B).min() for j in (i - 1, i))


golden, plastic = (1 + 5 ** 0.5) / 2, 1.324717957244746     # x^2 = x + 1 and x^3 = x + 1: the search must find these
assert closest(golden, 2) > 1e-3 > 1e-14 > closest(golden, 3)
assert closest(plastic, 3) > 1e-3 > 1e-14 > closest(plastic, 4)
print("the search finds the equations of the golden ratio and of the plastic number")
proved = numerical = 0
for n in range(2, 27):
    moves = sum(s * (X - PROVED) ** (-s - 1) for s in range(1, n + 1))      # change of the sum for a change of x
    c, rounding = closest(X, n), 3e-15
    if c > moves * PROVED + rounding and proved in (0, n - 1):
        proved = n
    if c > moves * NUMERICAL + rounding and numerical in (0, n - 1):
        numerical = n
    print("%2d terms: closest %.2e, error with the proved digits %.1e, with the computed digits %.1e" % (n, c, moves * PROVED + rounding, moves * NUMERICAL + rounding))
print("no equation with up to %d terms (proved digits)" % proved)
print("no equation with up to %d terms (computed digits), %.1e equations in all" % (numerical, (3.0 ** numerical - 1) / 2))
