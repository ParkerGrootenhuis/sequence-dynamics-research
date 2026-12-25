"""Grow all closed descriptions by tensor gluing, find first finite gauge orbit.

No selected scalar probes, no input maximum degree or target coefficient line.
Use exact polynomial interpolation on integer simplex grids. Normalization
s=1 is justified in the report by subtracting the universal spin factor.
"""
import sys
from itertools import product,permutations,count
from functools import reduce
from math import lcm,comb,gcd
from pathlib import Path
from collections import Counter
import numpy as np
import sympy as sp
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'checkpoint13'))
from contraction_search import patterns,TYPES,PERMS,Patch,PARAM,Algebra,frame_adapt
s,a,c,d,k,t=PARAM
V=(a,c,d,k,t);NVAR=len(V)
def simplex(n,m=NVAR):
    if m==0:yield ();return
    for j in range(n+1):
        for u in simplex(n-j,m-1):yield (j,*u)
class Batch:
    def __init__(self,P,points):
        self.points=points
        self.W=[np.array([2//w for w in z],np.int64) for z in P.w]
        self.T={}
        allc={}
        for typ in {z for y in TYPES for z in permutations(y)}:
            groups=[P.groups[i] for i in typ]
            # affine coefficient vector after s=1
            vals=[]
            for keys in product(*groups):
                b=P.C(*keys).subs(s,1).expand()
                vals.append([b.subs(dict.fromkeys(V,0)),*[b.coeff(v) for v in V]])
            allc[typ]=(tuple(map(len,groups)),vals)
        self.scale=lcm(*(int(v.q) for _,vs in allc.values() for row in vs for v in row))
        pd=lcm(*(int(sp.Rational(v).q) for p in points for v in p))
        X=np.array([[pd,*[int(v*pd) for v in p]] for p in points],np.int64)
        self.scale*=pd
        for ty,(sh,vs) in allc.items():
            A=np.array([[int(v*(self.scale//pd)) for v in row] for row in vs],np.int64)
            self.T[ty]=(X@A.T).reshape((len(points),*sh))
    def value(self,p,pi,n):
        edges,leaves=p;leg=[[] for _ in range(n)];args=[]
        for j,(c,u,v) in enumerate(edges):
            z=pi[c];leg[u].append((z,j,True));leg[v].append((z,j,False))
        counts=Counter(leaves)
        # conservative overflow bound per contraction using exact maxima,
        # metric factors <=2, zero leaves each sums two coordinates
        mx=max(int(np.max(np.abs(x))) for x in self.T.values())
        assert ((mx**n)*(2**(len(edges)+len(leaves)))*(5**len(edges)) < 2**63)
        for i in range(n):
            nl=counts[i];colors=tuple(c for c,j,w in leg[i])+(0,)*nl
            idx=[50]+[j for c,j,w in leg[i]]
            assert len(idx)-1+nl==3
            arr=self.T[colors]
            for _ in range(nl):arr=arr[...,:2].sum(axis=-1)
            for ax,(c,j,w) in enumerate(leg[i],1):
                if w:
                    sh=[1]*arr.ndim;sh[ax]=len(self.W[c]);arr=arr*self.W[c].reshape(sh)
            args.extend((arr,idx))
        return np.einsum(*args,[50],optimize=True)
class Interpolator:
    def __init__(self,n):
        self.grid=list(simplex(n));self.index={p:i for i,p in enumerate(self.grid)}
        self.ops=[];self.basis=[]
        for z in self.grid:
            # multivariate forward difference; P=sum Delta^z P(0) binom(x,z)
            terms=[]
            for u in product(*(range(a+1) for a in z)):
                b=reduce(lambda x,y:x*y,(comb(a,v) for a,v in zip(z,u)),1)
                terms.append((self.index[u],(-1)**(sum(z)-sum(u))*b))
            self.ops.append(terms)
            f=sp.S.One
            for v,j in zip(V,z):
                for i in range(j):f*=v-i
                f/=sp.factorial(j)
            self.basis.append(sp.Poly(f,*V,domain=sp.QQ))
    def interpolate(self,y):
        z=sp.Poly(0,*V,domain=sp.QQ)
        for op,b in zip(self.ops,self.basis):
            m=sum(y[i]*k for i,k in op)
            if m:z+=m*b
        return z.as_expr()
def gauge(p):
    a,c,d,k,t=p;return (a,-c,-d,-k,t)
def finite_roots(G):
    if not G or not G.is_zero_dimensional:return None
    sol=sp.solve_poly_system(list(G),*V)
    if sol is None or not all(all(x.is_Rational for x in p) for p in sol):return None
    return sorted(set(sol))
def canonical(x):
    v=tuple(map(int,x));g=reduce(gcd,v,0)
    if not g:return None
    if next(y for y in v if y)<0:g=-g
    return tuple(y//g for y in v)
def solve(P):
    G=None;additions=[];all_roots=None
    for degree in count(1):
        I=Interpolator(degree);B=Batch(P,I.grid)
        seen=set();changed=0;tested=0;bad=0;first=None
        for graph in patterns(degree):
            tested+=1;base=B.value(graph,PERMS[0],degree)
            for pi in PERMS[1:]:
                diff=canonical(B.value(graph,pi,degree)-base)
                if diff is None:continue
                bad+=1
                if diff in seen:continue
                seen.add(diff)
                f=I.interpolate(diff)
                # Sanity-check recovered polynomial at all interpolation points
                # for every new equation that changes the ideal.
                rem=G.reduce(f)[1] if G is not None else f
                if rem==0:continue
                # interpolate exactly; substitute every point in this grid
                # (few ideal-changing steps).
                poly=sp.Poly(f,*V,domain=sp.QQ)
                assert all(poly.eval(dict(zip(V,pt)))==sp.Rational(y) for pt,y in zip(I.grid,diff))
                G=sp.groebner(([x for x in G] if G is not None else [])+[rem],*V,domain=sp.QQ)
                changed+=1
                additions.append((degree,graph,pi,str(sp.factor(f))))
                print('degree',degree,'graph',tested,'permutation',pi,'new equation',sp.factor(f),'basis',list(G),flush=True)
        roots=finite_roots(G);all_roots=roots
        print('degree',degree,'patterns',tested,'nonzero comparisons',bad,'distinct polynomial residuals',len(seen),'ideal updates',changed,'finite rational roots',roots,flush=True)
        if roots and set(roots)=={roots[0],gauge(roots[0])}:
            print('STOP: one sign-gauge orbit after degree',degree,'roots',roots,flush=True)
            break
        assert G is None or list(G)!=[1],'contradictory system'
    # Compare with inherited Griess line only AFTER stopping.
    expected={(1,sp.Rational(1,8),sp.Rational(-1,4),1,1),(1,sp.Rational(-1,8),sp.Rational(1,4),-1,1)}
    assert set(all_roots)==expected
    print('post-hoc match to known normalized Griess coefficients: exact',flush=True)
    return additions
if __name__=='__main__':
    if '--greedy' in sys.argv:
        sys.path.insert(0,str(ROOT/'checkpoint10'))
        from greedy_bridge import discover,shell,algebra
        N,C=discover();data=shell(N,C);algebra.build=lambda:data
    B=Algebra();frame_adapt(B)
    import json
    changes=solve(Patch(B))
    out=Path(__file__).parent/('recursive_equations_greedy.json' if '--greedy' in sys.argv else 'recursive_equations.json')
    out.write_text(json.dumps(changes,indent=2)+'\n')
