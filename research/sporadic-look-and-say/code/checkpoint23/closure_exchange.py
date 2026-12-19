"""Recover the exchange by continuing paired products in the CP22 algebra.

No direct exchange, Ising axis, Walsh formula, odd sign formula, octad
transform, or supplied seed signs. Assumed: fixed coordinate diagonals
and an involutory interchange of the two odd sectors. The normalized invariant algebra family is inherited; its five
remaining coefficients are recovered by local comparisons. All images are represented by eight times their value.
"""
from collections import defaultdict,Counter
from functools import lru_cache
from math import lcm,gcd
from functools import reduce
from pathlib import Path
import sys
import numpy as np
from sympy import Matrix, symbols, groebner
if not (Path(__file__).parent/'constructor.py').exists():
    sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'checkpoint22'))
from constructor import Algebra,A,L,T,MASK,parity,gf_basis
from griess_family import scaled_prod, triangle_unit, compile_parameters, K
from recover_coefficients import recover_local

def clean(v):
    assert all(int(c)==c for c in v.values())
    return {k:int(c) for k,c in v.items() if c}

def divide(v,d):
    assert d and all(c%d==0 for c in v.values()),(d,v)
    return clean({k:c//d for k,c in v.items()})

def join(B,a,b,rule=scaled_prod):
    v=defaultdict(int)
    for k,c in a.items():
        for l,d in b.items():
            for m,e in rule(B,k,l).items():
                v[m]+=c*d*e
    return clean(v)

def describe(B,k,n):
    # Joint signature under the already fixed diagonal multiplication maps.
    out=[]
    for i in range(n):
        d=scaled_prod(B,A(i,i),k)
        assert set(d)<= {k}
        out.append(d.get(k,0))
    return tuple(out)

def split(v,B,n):
    out=defaultdict(dict)
    for k,c in v.items():out[describe(B,k,n)][k]=c
    return out

def plateau(B,n,labels):
    counts={x:len(B.byshift.get(x,[]))+(n*(n+1)//2 if x==0 else 0) for x in labels}
    out=[]
    for m in sorted(set(counts.values())-{0}):
        U=gf_basis(x for x,c in counts.items() if c!=m)
        for h in labels:
            if h and all(not parity(h&u) for u in U):out.append((h,m))
    assert len(out)==1 and out[0][1]==n
    return out[0]

@lru_cache(None)
def inverse_from_joins(flat,n):
    """Join powers until a closed equality yields a reciprocal operator."""
    M=np.array(flat,dtype=np.int64).reshape(n,n)
    I=np.eye(n,dtype=np.int64)
    powers=[I]
    # Python integer dot products for the recurrence (no overflow).
    P=I.astype(object);M0=M.astype(object)
    while True:
        P=P@M0
        powers.append(P)
        rel=Matrix.hstack(*(Matrix([int(x) for x in p.ravel()]) for p in powers)).nullspace()
        if not rel:continue
        assert len(rel)==1 and rel[0][0]
        c=list(rel[0]);d=lcm(*(int(x.q) for x in c))
        c=[int(x*d) for x in c]
        num=-sum(a*p for a,p in zip(c[1:],powers[:-1]));den=c[0]
        if den<0:num=-num;den=-den
        assert np.array_equal(M0@num,den*I)
        g=reduce(gcd,c);normalized=tuple(x//g for x in c)
        if normalized[-1]<0:normalized=tuple(-x for x in normalized)
        return np.array(num,dtype=np.int64),den,len(c)-1,normalized

class ClosureExchange:
    def __init__(self,B,seed_signs=(),verbose=False):
        self.B=B;self.n=n=B.H.shape[0];self.verbose=verbose
        self.labels=sorted({k[2] for k in B.keys if k[0]==2})
        self.h,self.m=plateau(B,n,self.labels)
        self.J={A(i,i):{A(i,i):8} for i in range(n)}
        self.shell_witness={};self.seed=[];self.trace=[]
        self.inverse_degrees=Counter();self.inverse_relations=Counter()
        self.signs=iter(seed_signs)
        u=next(x for x in self.labels if self.odd(x))
        B.parameters,self.local_certificate=recover_local(B,u)
        if hasattr(B,"compiled_parameters"):del B.compiled_parameters
        if verbose:print("local coefficients",self.local_certificate,flush=True)
        p,j=self.seed_pair(u)
        self.square(p)
        self.recover_triangle(u,p,j)
        compile_parameters(B)
        self.complete_seed(u,p,j)
        self.extend(u,u,p)
        done={0,u};self.stage(done)
        while len(done)<len(self.labels):
            u=next(x for x in self.labels if self.odd(x) and x not in done)
            p,j=self.seed_pair(u);self.complete_seed(u,p,j)
            for x in sorted(done):self.extend(x,u,p)
            done|={x^u for x in done}
            self.stage(done)
        assert done==set(self.labels)
        # Every remaining shell line is a product of two already mapped
        # lines. Find witnesses by the same continuation comparison.
        odd_lines=[p for x,_,_,_ in self.seed for p in B.byshift[x]]
        odd_lines+= [p for x in self.labels if self.odd(x) and x not in {s[0] for s in self.seed} for p in B.byshift[x]]
        self.search_checks=0
        self.max_search=0
        for p in sorted(B.shell):
            if L(p) in self.J:continue
            for step,q in enumerate(odd_lines,1):
                r=p^q
                if r in B.shell and abs(sum(a*b for a,b in zip(B.shell[q],B.shell[r])))==16:
                    self.shell_witness[p]=(q,r)
                    self.search_checks+=step;self.max_search=max(step,self.max_search)
                    break
            else:raise ValueError("unresolved shell description")
        assert len(self.J)+len(self.shell_witness)==len(B.keys)
        if verbose:print('closure complete',len(self.J),'explicit',len(self.shell_witness),'product witnesses',self.search_checks,'search tests',self.max_search,'longest',flush=True)
    def odd(self,x):
        return parity(x&self.h)
    def record(self,k,v):
        v=clean(v)
        if k in self.J:assert self.J[k]==v,(k,self.J[k],v)
        else:self.J[k]=v
    def swap(self,k,v):
        assert len(v)==1
        l,c=next(iter(v.items()));assert abs(c)==8
        self.record(k,v);self.record(l,{k:c})
    def compared_product(self,k,l):
        a=scaled_prod(self.B,k,l)
        b=divide(join(self.B,self.J[k],self.J[l]),8)
        return a,b
    def single(self,k,l):
        a,b=self.compared_product(k,l)
        assert len(a)==1
        m,c=next(iter(a.items()))
        v=divide(b,c);self.record(m,v)
        return m,v
    def seed_pair(self,x):
        # Choose a diagonal description, match under its complete signature.
        # Free signs are a gauge convention; no old sign formula is consulted.
        j=0;k=T(j,x)
        target=describe(self.B,k,self.n)
        matches=[L(p) for p in self.B.byshift[x] if describe(self.B,L(p),self.n)==target]
        assert len(matches)==1
        p=matches[0]
        sg=next(self.signs,1);assert sg in (-1,1)
        self.swap(k,{p:8*sg})
        self.seed.append((x,p[1],j,sg))
        return p,j
    def square(self,p):
        # Compare a square with its mapped square; split by diagonal signatures.
        a,b=self.compared_product(p,p)
        a,b=split(a,self.B,self.n),split(b,self.B,self.n)
        assert a.keys()==b.keys()
        for s,v in a.items():
            assert len(v)==1
            k,c=next(iter(v.items()))
            self.record(k,divide(b[s],c))
    def recover_triangle(self,x,p,j):
        # Same continuation by products. Compare closed descriptions of
        # the SAME coordinate endpoint, deliberately leaving triangle scale
        # unknown. Lengths 1 and 2 suffice; no target multiplier is supplied.
        relations=[];witness=[]
        u={p:1}
        def walk(indices):
            a={T(j,x):1}; b=u
            for i,l in zip(indices,indices[1:]):
                k=A(i,l)
                a=join(self.B,{k:1},a,scaled_prod)
                b=divide(join(self.B,self.J[k],b,triangle_unit),8)
            assert len(a)==1 and len(b)==1
            return a,b,K**(len(indices)-1)
        # Walk back to origin and compare with the empty continuation.
        for i in range(self.n):
            if i==j:continue
            for k in range(self.n):
                if k==i:continue
                V,W,f=walk([j,i,k])
                Q,R,g=walk([j,k] if k!=j else [j])
                assert V.keys()==Q.keys() and W.keys()==R.keys()
                c=next(iter(V.values()));d=next(iter(Q.values()))
                e=next(iter(W.values()));h=next(iter(R.values()))
                polynomial=d*e*f-c*h*g
                relations.append(polynomial)
                if len(witness)<2:witness.append(([j,i,k],str(polynomial)))
        G=groebner(relations,K)
        assert G.is_zero_dimensional
        roots=G.polys[0].all_roots()
        roots=[q for q in roots if q.is_real]
        assert len(roots)==1 and roots[0].is_Integer
        self.B.parameters[K]=int(roots[0])
        self.triangle_certificate={'comparisons':len(relations),'ideal':list(map(str,G)),'witnesses':witness,'value':self.B.parameters[K]}
        if self.verbose:print('triangle continuation',self.triangle_certificate,flush=True)
    def complete_seed(self,x,p,j):
        for i in range(self.n):
            if i==j:continue
            m,v=self.single(A(i,j),T(j,x))
            self.swap(m,v)
    def extend(self,x,u,p):
        # Known pair products provide the columns of a linear map M and
        # their mapped values. Recursively compose M until it can be inverted.
        n=self.n;y=x^u;keys=[T(j,y) for j in range(n)];pos={k:i for i,k in enumerate(keys)}
        M=np.zeros((n,n),dtype=np.int64);rows=defaultdict(lambda:np.zeros(n,dtype=np.int64))
        for j in range(n):
            a,b=self.compared_product(p,T(j,x))
            for k,c in a.items():M[pos[k],j]=c
            for k,c in b.items():rows[k][j]=c
        N,d,degree,poly=inverse_from_joins(tuple(map(int,M.ravel())),n)
        self.inverse_degrees[degree]+=1;self.inverse_relations[poly]+=1
        Y=np.array(list(rows.values()),np.int64)
        v=Y@N
        assert np.all(v%d==0);v//=d
        assert np.array_equal(v@M,Y)
        for j,k in enumerate(keys):
            out=clean({l:int(v[i,j]) for i,l in enumerate(rows) if v[i,j]})
            if self.odd(y):self.swap(k,out)
            else:self.record(k,out)
    def stage(self,done):
        d=len(self.J);self.trace.append((len(self.seed),len(done),d))
        if self.verbose:print('seed',len(self.seed),'character blocks',len(done),'explicit images',d,flush=True)
    def sparse(self,k):
        if k in self.J:return self.J[k]
        p=k[1];q,r=self.shell_witness[p]
        a,b=self.compared_product(L(q),L(r))
        assert set(a)=={k}
        return divide(b,a[k])

if __name__=='__main__':
    B=Algebra()
    J=ClosureExchange(B,verbose=True)
    print('inversion join degrees',dict(J.inverse_degrees),'seed pairs',J.seed,flush=True)
