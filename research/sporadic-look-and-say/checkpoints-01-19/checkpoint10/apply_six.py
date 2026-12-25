"""Sparse rational actions of six generated descriptors, in frame-adapted A,E,R basis."""
import json,sys,math
from pathlib import Path
from collections import defaultdict,Counter
from fractions import Fraction as Q
from random import Random
import numpy as np
from direct_triality import Triality,Algebra,frame_adapt,A,L,T,MASK
from lifts import lift,onvec,xor_map
from algebra import parity
from mixing import scaled_prod,weight

def clean(v):return {k:c for k,c in v.items() if c}

class Six:
    def __init__(self,B=None,descriptor="six_generators.json"):
        if B is None:
            B=Algebra();frame_adapt(B)
        self.B=B
        self.D=json.loads(Path(__file__).with_name(descriptor).read_text())
        self.S=Triality(self.B)
        self.v=[];self.norm=[]
        for d in self.D['lifts']:
            v=np.zeros(4096,dtype=np.int64)
            for i,c in d['ground_support']:v[i]=c
            self.v.append(v);s=math.isqrt(d['ground_norm']);assert s*s==d['ground_norm'];self.norm.append(s)
    def image(self,g,k):
        if g==5:return {u:Q(c,8) for u,c in self.S.sparse(k).items()}
        if g==4:
            p=self.D['pauli_seed'];a,b=p&MASK,p>>12
            if k[0]==0:return {k:Q(1)}
            if k[0]==1:
                u=k[1];return {k:Q(-1 if parity(((u&MASK)&b) ^ ((u>>12)&a)) else 1)}
            j,x=k[1:];return {T(j,x^a):Q(-1 if parity(b&x) else 1)}
        d=self.D['lifts'][g];M=d['twice_matrix_columns'];P=d['pauli_images']
        if k[0]==0:
            i,j=k[1:];u=M[i];v=M[j];out={}
            for a in range(24):
                for b in range(a,24):
                    c=u[a]*v[b]+v[a]*u[b];den=8 if a==b else 4
                    if c:out[A(a,b)]=Q(c,den)
            return out
        if k[0]==1:
            p=k[1];s,a,b=lift(P,(0,p&MASK,p>>12));return {L(a|(b<<12)):Q(-1 if s else 1)}
        j,x=k[1:];spin=onvec(lift(P,(0,x,0)),self.v[g]);out={}
        for i,c in enumerate(M[j]):
            if c:
                for y in np.flatnonzero(spin):out[T(i,int(y))]=Q(c*int(spin[y]),2*self.norm[g])
        return out
    def apply(self,g,v):
        R=defaultdict(Q)
        for k,c in v.items():
            for u,b in self.image(g,k).items():R[u]+=c*b
        return clean(R)
    def prod(self,a,b):
        r=defaultdict(Q)
        for k,c in a.items():
            for l,d in b.items():
                for u,e in scaled_prod(self.B,k,l).items():r[u]+=c*d*e
        return clean(r)
    def inner(self,a,b):return sum(c*b.get(k,0)*weight(self.B,k) for k,c in a.items())

def audit(S=None):
    if S is None:S=Six()
    B=S.B;R=Random(2026)
    pools=[[k for k in B.keys if k[0]==i] for i in range(3)]
    for g in range(6):
        U={A(i,i):1 for i in range(24)}
        assert S.apply(g,U)==U
        hist=Counter()
        for a in range(3):
            for b in range(a,3):
                # Sample basis pairs, including exact nonzero products.
                for _ in range(20):
                    k=R.choice(pools[a]);l=R.choice(pools[b])
                    # Target nonzero shell-shell examples using minimum inner product 2.
                    if a==b==1 and _<10:
                        v=B.shell[k[1]]
                        for try_ in range(5000):
                            l=R.choice(pools[b])
                            if abs(sum(i*j for i,j in zip(v,B.shell[l[1]])))==16:break
                    x={k:Q(1)};y={l:Q(1)};u=S.apply(g,x);v=S.apply(g,y)
                    assert S.inner(x,x)==S.inner(u,u)
                    assert S.inner(x,y)==S.inner(u,v)
                    p=S.prod(x,y)
                    assert S.apply(g,p)==S.prod(u,v),(g,k,l)
                    hist[(a,b,bool(p))]+=1
        print('generator',g,'unit/metric/exact product sample checks',sum(hist.values()),'nonzero',sum(v for k,v in hist.items() if k[-1]),flush=True)
    print('all sparse generator actions verified on tested products (sample, not full proof)',flush=True)
if __name__=='__main__':audit()
