"""Basis-independent scalar moment criterion for the 11D local patch.

Generate the cubic coefficients from the exact six-parameter model, no local
swap supplied. Derive six permutation-invariant comparisons and the two
possible normalized solutions. Tests use arbitrary orthogonal-basis invariants
(formulas evaluated in convenient sparse coordinates).
"""
from pathlib import Path
import sys
from itertools import product, combinations, permutations
from functools import lru_cache
from fractions import Fraction as F
from sympy import Matrix, symbols, Rational, expand, factor, solve
import numpy as np
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'checkpoint12'))
from local_reciprocity import Model, Algebra, frame_adapt, A, L, T, MASK, weight
PARAM=symbols('s a c d k t')
s,a,c,d,k,t=PARAM
h=c+2*d
class Patch:
    def __init__(self,B,i=0,j=1):
        self.M=Model(B);self.B=B
        M=self.M
        self.groups=((A(i,i),A(j,j),A(i,j),M.f(i,j,-1),M.f(i,j,1)),
                     (M.e(i),M.e(j)),(M.r(i),M.r(j)),(T(i,0),T(j,0)))
        self.w=tuple(tuple(weight(B,v) for v in G) for G in self.groups)
        assert self.w==((2,2,1,2,2),(2,2),(2,2),(2,2))
        self.metric=Matrix.diag(*self.w[0])
        self.H=Matrix([1,1,0,0,0])
        self.X=Matrix([0,0,1,0,0])
        self.Y=Matrix([0,0,0,Rational(1,2),-Rational(1,2)])
        self.BB=Matrix([0,0,0,Rational(1,2),Rational(1,2)])
        self.C0=tuple(self.groups[0])
    @lru_cache(None)
    def C(self,u,v,w):
        co=self.M.cubic(u,v,w)
        return Rational(co[0])+sum(Rational(q)*x for q,x in zip(co[1:],PARAM))
    def inner(self,u,v):return expand((u.T*self.metric*v)[0])
    def tracevec(self,i):
        return Matrix([expand(sum(self.C(u,u,v) for u in self.groups[i])/q) for v,q in zip(self.groups[0],self.w[0])])
    def op(self,i,v):
        return Matrix(2,2,lambda x,y:expand(sum(q*self.C(b,self.groups[i][x],self.groups[i][y]) for q,b in zip(v,self.groups[0]))/2))
    def triple0(self,x,y,z):
        return expand(sum(x[i]*y[j]*z[k]*self.C(p,q,r)
          for i,p in enumerate(self.C0) for j,q in enumerate(self.C0) for k,r in enumerate(self.C0)))
    def mixed(self):
        return {ix:self.C(*(self.groups[j+1][ix[j]] for j in range(3))) for ix in product(range(2),repeat=3)}
    def cross(self,i,j):
        # Raw tensor uses norm sqrt(2) basis on each of the three spaces.
        # The canonical orthonormal contraction differs by a common factor 1/8.
        V=self.mixed()
        out=0
        for e,w in enumerate(self.w[0]):
            z=Matrix([int(e==l) for l in range(5)])
            U=self.op(i,z);W=self.op(j,z)
            for ix in V:
                for r,l in product(range(2),repeat=2):
                    iy=list(ix);iy[i-1]=r;iy[j-1]=l
                    out+=V[ix]*V[tuple(iy)]*U[ix[i-1],r]*W[ix[j-1],l]/w
        return expand(out)
def audit(B,patch=None):
    P=Patch(B) if patch is None else patch
    S={i:P.tracevec(i) for i in (1,2,3)}
    Z={i:S[i]-P.inner(S[i],P.H)/P.inner(P.H,P.H)*P.H for i in S}
    proj=[P.inner(S[i],P.H) for i in S]
    nrm=[P.inner(Z[i],Z[i]) for i in S]
    assert all(expand(x-y)==0 for x,y in zip(Z[1],-3*s/2*P.X))
    assert all(expand(x-y)==0 for x,y in zip(Z[2],4*h*P.Y))
    assert all(expand(x-y)==0 for x,y in zip(Z[3],4*h*P.BB))
    flip=Matrix([[0,1],[1,0]])
    OP={(i,j):P.op(i,Z[j]) for i in S for j in S if i!=j}
    tests={(1,2):2*h*k,(1,3):2*h*k,(2,1):-3*s*a/4,(3,1):-3*s*a/4,
           (2,3):-8*h*d,(3,2):-8*h*d}
    for key,v in tests.items():assert (OP[key]-v*flip).applyfunc(expand)==Matrix.zeros(2,2)
    normop=[factor((v*v).trace()) for v in OP.values()]
    crossop=[factor((OP[i,j]*OP[i,l]).trace()) for i in S for j,l in combinations((x for x in S if x!=i),2)]
    mat=[factor(P.triple0(Z[i],Z[i],P.H)) for i in S]
    cross=[P.cross(i,j) for i,j in combinations(S,2)]
    print('trace projections',list(map(factor,proj)),flush=True)
    print('centered trace squared norms',list(map(factor,nrm)),flush=True)
    print('off-channel action norm squares',normop,flush=True)
    print('closed action cross traces',crossop,flush=True)
    print('zero-sector cubic probes',mat,flush=True)
    # Solve exact sequence, using s!=0. No target coefficients input to solve.
    a_s=solve(proj[0]-proj[1],a)[0];assert a_s==s
    hc=symbols('h0')
    h_s=solve((nrm[0]-nrm[1]).subs(c,hc-2*d),hc)
    print('h roots',h_s,'with h=c+2d',flush=True)
    out=[]
    for hv in h_s:
        sub={a:a_s,c:hv-2*d}
        # all six norm comparisons and cross trace comparisons
        eq=[expand((x-normop[2]).subs(sub)) for x in normop]
        eq += [expand((x-crossop[0]).subs(sub)) for x in crossop[1:]]
        sol=solve(eq,(d,k),dict=True)
        print('unsigned branch h',hv,'mixed solutions',sol,flush=True)
        for q in sol:
            ss={a:s,d:q[d],k:q[k],c:expand(hv-2*q[d])}
            z=expand((cross[0]-cross[2]).subs(ss))
            print('channel-cross fourth-degree residual',ss,'=>',factor(z),flush=True)
            if z!=0:continue
            tv=solve(expand((mat[0]-mat[1]).subs(ss)),t)[0]
            ss[t]=tv
            out.append(tuple(expand(x.subs(ss)) for x in PARAM))
    assert set(out)=={(s,s,s/8,-s/4,s,s),(s,s,-s/8,s/4,-s,s)}
    print('complete nonzero-shell solutions',out,flush=True)
    return P
if __name__=='__main__':
    if '--greedy' in sys.argv:
        sys.path.insert(0,str(ROOT/'checkpoint10'))
        from greedy_bridge import discover,shell,algebra
        N,C=discover();data=shell(N,C);algebra.build=lambda:data
    B=Algebra();frame_adapt(B);audit(B)
