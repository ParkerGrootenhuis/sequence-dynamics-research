"""Exact rational check of the delayed-induction constant (rho > 11/10)."""
from fractions import Fraction as F
r=F(11,10)
assert 2*r**(-185)/(1-r**(-4)) < F(2,10**7)
assert 1-r**(-4)-2*r**(-185)>0
print('PASS for every rho >= 11/10: 2*rho^(-185)/(1-rho^(-4)) < 2e-7, hence strict contraction')
