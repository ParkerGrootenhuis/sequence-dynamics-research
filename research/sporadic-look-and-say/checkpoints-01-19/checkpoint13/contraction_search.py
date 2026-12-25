"""Exhaustive scalar contractions of <=4 local cubics with metric and H.

At each vertex color triples must sum to zero in the local Klein grading.
Unpaired zero-color legs may be contracted with H, the projected unit times 4.
All pairings, including loops, are allowed. Symmetric cubic allows sorted
vertex types and stubs. Exact integer-scaled contractions via numpy.einsum.
"""
from pathlib import Path
import sys
from itertools import product, combinations_with_replacement, permutations
from functools import lru_cache
from collections import Counter
from math import lcm
import numpy as np
from sympy import Rational
from moment_reciprocity import Patch, PARAM, Algebra, frame_adapt, ROOT
TYPES=((0,0,0),(0,1,1),(0,2,2),(0,3,3),(1,2,3))
PERMS=tuple((0,*p) for p in permutations((1,2,3)))
@lru_cache(None)
def match(stubs,leaves):
    if not stubs:return frozenset({((),())})
    u=stubs[0];tail=stubs[1:];out=set()
    if leaves:
        for e,l in match(tail,leaves):out.add((e,tuple(sorted((u,*l)))))
    for v in set(tail):
        rem=list(tail);rem.remove(v)
        for e,l in match(tuple(rem),leaves):
            out.add((tuple(sorted(((u,v),*e))),l))
    return frozenset(out)
def patterns(n):
    for ty in combinations_with_replacement(TYPES,n):
        st=[tuple(v for v,t in enumerate(ty) for d in t if d==c) for c in range(4)]
        opts=[match(st[c],c==0) for c in range(4)]
        for m in product(*opts):
            edges=tuple((c,u,v) for c,(ee,ll) in enumerate(m) for u,v in ee)
            leaves=m[0][1]
            assert len(edges)*2+len(leaves)==3*n
            yield edges,leaves
class Eval:
    def __init__(self,P,params):
        self.T={};self.W=[np.array([2//w for w in z],dtype=np.int64) for z in P.w]
        self.H=np.array([1,1,0,0,0],dtype=np.int64)
        sub=dict(zip(PARAM,params));vals={}
        for typ in {t for x in TYPES for t in permutations(x)}:
            G=[P.groups[c] for c in typ]
            vs=[P.C(u,v,w).subs(sub) for u,v,w in product(*G)]
            vals[typ]=(tuple(len(g) for g in G),vs)
        self.scale=lcm(*(int(x.q) for _,v in vals.values() for x in v))
        for typ,(sh,v) in vals.items():
            self.T[typ]=np.array([int(x*self.scale) for x in v],np.int64).reshape(sh)
        mx=max(int(np.max(np.abs(z))) for z in self.T.values())
        assert mx**4*10**6<2**63, (mx,self.scale)
    def value(self,p,pi,n):
        edges,leaves=p;leg=[[] for _ in range(n)];args=[]
        for q,(c,u,v) in enumerate(edges):
            z=pi[c];leg[u].append((z,q,True));leg[v].append((z,q,False))
        counts=Counter(leaves)
        for v in range(n):
            nleaf=counts[v]
            colors=tuple(c for c,q,w in leg[v])+(0,)*nleaf
            inds=[q for c,q,w in leg[v]]
            assert len(inds)+nleaf==3
            arr=self.T[colors]
            for _ in range(nleaf):arr=arr[...,:2].sum(axis=-1)
            for ax,(c,q,w) in enumerate(leg[v]):
                if w:
                    sh=[1]*arr.ndim;sh[ax]=len(self.W[c])
                    arr=arr*self.W[c].reshape(sh)
            args.extend((arr,inds))
        return int(np.einsum(*args,[],optimize=True))
    def first_failure(self,p,n):
        base=self.value(p,PERMS[0],n)
        for pi in PERMS[1:]:
            v=self.value(p,pi,n)
            if v!=base:return (pi,base,v)
        return None
def test(B):
    P=Patch(B)
    good=(1,1,Rational(1,8),Rational(-1,4),1,1)
    alt=(1,1,Rational(1,8),Rational(-1,4),-1,1)
    g=Eval(P,good);b=Eval(P,alt)
    print('exact scaling denominators',g.scale,b.scale,flush=True)
    for n in range(1,5):
        ntest=0;bad=0;first=None
        for p in patterns(n):
            ntest+=1
            err=g.first_failure(p,n)
            assert err is None,(n,p,err)
            err=b.first_failure(p,n)
            if err is not None:
                bad+=1
                if first is None:first=(p,err)
        print('degree',n,'pairings',ntest,'Griess all invariant','wrong triangle sign failures',bad,flush=True)
        if first:
            (edges,leaves),(pi,x,y)=first
            e=len(edges);scale=(g.scale**n)*(2**e)
            print('first degree',n,'counterexample edges (color,i,j)',edges,'unit leaves',leaves,
                  'permutation',pi,'exact values',Rational(x,scale),Rational(y,scale),flush=True)
        if n<4:assert bad==0
        else:assert bad>0
if __name__=='__main__':
    if '--greedy' in sys.argv:
        sys.path.insert(0,str(ROOT/'checkpoint10'))
        from greedy_bridge import discover,shell,algebra
        N,C=discover();data=shell(N,C);algebra.build=lambda:data
    B=Algebra();frame_adapt(B);test(B)
