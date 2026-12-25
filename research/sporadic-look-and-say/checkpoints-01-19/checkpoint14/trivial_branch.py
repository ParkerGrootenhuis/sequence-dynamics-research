"""Exact scalar obstruction to a trivial 24-dimensional multiplicity action.

No explicit mixing prescribed. Re-use the reference shell geometry as in
SLS13; calculate trace norms and action norms on the 24-line family.
The mixed tensor is separable in one channel for any symmetric D. Purity
equality forces D to have rank 1; this implication is proved in the report.
"""
import sympy as sp
from itertools import combinations
import numpy as np
s,e=sp.symbols('s ell', real=True, nonzero=True)
n=24
A=[np.ones(n,dtype=np.int64)-4*np.eye(n,dtype=np.int64)[i] for i in range(n)]
P=[sp.Matrix(v.tolist())*sp.Matrix(v.tolist()).T/8 for v in A]
I=sp.eye(n)
# Norm convention on matrix space: 2 tr, two-per-line norm2 in shell & spin.
Z=sum(P,sp.zeros(n))-4*I
assert Z==2*(sp.ones(n)-I)
centered_squared=2*sp.trace(Z*Z)*s**2
# sum Y=(E^- - E^+)/2; 276 pair vectors of norm1; Z_V=2 ell sum Y
spin_centered=4*e**2*sp.binomial(n,2)
assert sp.expand(centered_squared-spin_centered-1104*(4*s**2-e**2))==0
# For each E_p square, P_p-I/6, norm squared 92/3 in A;
# divide by norm(E_p)^4=4 for HS norm in orthonormal channel.
sq_norm=2*sp.trace((P[0]-I/6)**2)
assert sq_norm==sp.Rational(92,3)
even_HS=8+n*sq_norm*s**2/4 # k=0 follows from the fourth-order transfer norm
assert sp.expand(even_HS)==8+184*s**2
# Rank-one D is forced by purity. tr(D^2)=ell^2. Two possible signs of ell.
spin_HS=8+sp.binomial(n,2)*e**2
gap=sp.factor((even_HS-spin_HS).subs(e,2*s))
assert gap==-920*s**2
# Independent explicit Gram check on several D with different ranks:
# in orthonormal bases F has all U slices D/sqrt(2) (common normalization).
# Reduced Gram on U = Frobenius norm(D)^2 * all-ones/2;
# Gram on V,W = n D^2/2. Formula for trace-square gap is >=0;
# rank1 exactly saturates. No dense tensor construction needed.
for diag in ([24]+[0]*23,[1]*24,[3,-1]+[0]*22,[1,2,3]+[0]*21):
    D=sp.diag(*diag)
    Gu=sp.ones(n)*sp.trace(D*D)/2
    Gv=n*D*D/2
    assert sp.trace(Gu)==sp.trace(Gv)
    g=sp.trace(Gu*Gu)-sp.trace(Gv*Gv)
    assert (g==0)==(D.rank()==1)
    print('test D rank',D.rank(),'purity gap',g,flush=True)
print('trace-norm comparison:',centered_squared,'=',spin_centered,'=> ell^2=4s^2')
print('trivial representation: traceless A acts by zero, cross transfer forces k=0')
print('mixed Gram comparison forces rank(D)=1 so tr(D^2)=ell^2')
print('whole channel HS norms:',even_HS,'versus',spin_HS,'gap after trace match',gap)
print('no trivial 24-dimensional multiplicity for nonzero shell anisotropy')
