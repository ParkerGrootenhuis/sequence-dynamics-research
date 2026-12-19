"""Normalized centralizer-invariant cubic family from CP12–15.
The shell-square scale is normalized to s=1; a,c,d,K,t remain unknown.
Metric, unit, supported product channels and tensor form are inherited.
No numerical Griess coefficient tuple is given to the solver.
"""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from sympy import Rational, symbols
from constructor import A,L,T,MASK,parity,dot
a,c,d,K,t=symbols('a c d K t')
PARAM=(a,c,d,K,t)

def weight(B,k):
    return 1 if k[0]==0 and k[1]!=k[2] else 2

def clean(v):
    return {k:c for k,c in v.items() if c}

def triangle_unit(B,u,v):
    p,q=u[1],v[1]
    if abs(dot(B.shell[p],B.shell[q]))!=16:return {}
    return {L(p^q):64*(-1 if parity((p>>12)&(q&MASK)) else 1)}

def scaled_prod(B,u,v,params=None):
    """64 times the normalized product, evaluated at partial parameter values."""
    if u[0]>v[0]:u,v=v,u
    if params is None and hasattr(B,'compiled_parameters'):
        aa,cc,dd,kk,tt,trace,cm,dm=B.compiled_parameters
    else:
        P=B.parameters if params is None else params
        aa,cc,dd,kk,tt=(P.get(p,p) for p in PARAM)
        trace=Rational(8,3)*(4-aa)
        cm=64*cc;dm=8*dd
    D=defaultdict(int);i0,j0=u[0],v[0]
    n=B.H.shape[0]
    if i0==j0==0:
        J=defaultdict(int)
        for i,j in [(u[1],u[2]),(u[2],u[1])]:
            for k,l in [(v[1],v[2]),(v[2],v[1])]:
                if i==k:J[A(j,l)]+=64
        if tt==1:return clean(J)
        # Universal spin factor with the fixed unit I/4.
        alpha=Rational(1,6) if u[1]==u[2] else 0
        beta=Rational(1,6) if v[1]==v[2] else 0
        S=defaultdict(int)
        S[v]+=64*alpha;S[u]+=64*beta
        for i in range(n):
            S[A(i,i)]+=Rational(64,12)*((weight(B,u) if u==v else 0)-6*alpha*beta)
        for k in J.keys()|S.keys():D[k]=tt*J[k]+(1-tt)*S[k]
    elif i0==0 and j0==1:
        p=B.shell[v[1]];D[v]=8*p[u[1]]*p[u[2]]
    elif i0==0 and j0==2:
        i,j=u[1:];k,x=v[1:]
        if j==k:D[T(i,x)]+=32*aa
        if i==k:D[T(j,x)]+=32*aa
        if i==j:D[v]+=trace
    elif i0==j0==1:
        p,q=u[1],v[1];x=B.shell[p]
        if p==q:
            for i,j in combinations_with_replacement(range(n),2):D[A(i,j)]=8*x[i]*x[j]*(1+(i!=j))
        else:
            for k,vv in triangle_unit(B,u,v).items():D[k]=kk*vv
    elif i0==1 and j0==2:
        p=u[1];j,x=v[1:];y=B.shell[p];sg=(-1 if parity((p>>12)&x) else 1)
        for i in range(n):D[T(i,x^(p&MASK))]=sg*(cm*int(i==j)+dm*y[i]*y[j])
    else:
        i,x=u[1:];j,y=v[1:]
        if x==y:
            if i==j:
                for k in range(n):D[A(k,k)]=trace+64*aa*int(k==i)
            else:D[A(i,j)]=64*aa
        for p in B.byshift.get(x^y,[]):
            w=B.shell[p]
            D[L(p)]=(-1 if parity((p>>12)&y) else 1)*(cm*int(i==j)+dm*w[i]*w[j])
    return clean(D)

def compile_parameters(B):
    # Use exact integers wherever available; fractions remain exact otherwise.
    vals=[Q(B.parameters[p]) for p in PARAM]
    trace=Q(8,3)*(4-vals[0])
    # Pre-scaled coefficients make all subsequent products integer for the
    # discovered instance. The symbolic family above remains the source.
    B.compiled_parameters=tuple(int(z) if z.denominator==1 else z for z in [*vals,trace,64*vals[1],8*vals[2]])

def product(B,u,v):
    out=defaultdict(Q)
    for k,a0 in u.items():
        for l,b0 in v.items():
            for m,e in scaled_prod(B,k,l).items():out[m]+=a0*b0*Q(e)
    return clean(out)

def inner(B,u,v):
    return sum(c0*v.get(k,0)*weight(B,k) for k,c0 in u.items())
