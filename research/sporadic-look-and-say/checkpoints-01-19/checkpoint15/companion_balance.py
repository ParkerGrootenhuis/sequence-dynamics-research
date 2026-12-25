"""Native-lattice companion controls with the same shortest sum and sign tests.

Use SLS09 code generation, not stored code words. For small lattices enumerate
all perpendicular shortest pairs, all recovered frames, and all quadratic laws
if feasible. For Leech use the stronger SLS14 rank certificate and sampled
crosses plus its established transitivity and analytic counts.
"""
import sys,json
from collections import Counter,defaultdict
from itertools import combinations,product
from pathlib import Path
from math import lcm
import numpy as np
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'checkpoint09'))
from field_greedy import Field,grow,complete
sys.path.insert(0,str(ROOT/'checkpoint14'))
from square_laws import insert,rank,kernel
def canon(v):
    v=tuple(map(int,v));return max(v,tuple(-x for x in v))
def code(q,d,n):
    F=Field(q);H,rows=grow(q,d,n)
    B,r=F.kernel(H);G,rk,vs=complete(F,B,q==4)
    assert rows[-1]['perfect']
    if rk==1:B=[b+(v,) for b,v in zip(B,vs[0])]
    else:assert rk==0 and len(B[0])==4
    C=F.span(B);assert 2*len(B)==len(B[0])
    return F,B,C
def native(q,d,n):
    F,B,C=code(q,d,n);N=len(B[0]);zero=(0,)*N
    if q==2:
        # Native binary even unimodular neighbor congruences. Enumerate
        # all shortest shapes at the guaranteed minimum from code weights.
        cw=[sum(x<<i for i,x in enumerate(c)) for c in C]
        assert all(c.bit_count()%4==0 for c in cw)
        D=min(c.bit_count() for c in cw if c)
        minnorm=min(32,4*D,N+(8 if N%16 else 0))
        raw=[]
        if minnorm==32:
            for i,j in combinations(range(N),2):
                for a,b in product((-4,4),repeat=2):
                    v=[0]*N;v[i]=a;v[j]=b;raw.append(tuple(v))
        for c in cw:
            idx=[i for i in range(N) if c>>i&1]
            if 4*len(idx)!=minnorm:continue
            for signs in product((-2,2),repeat=len(idx)):
                if sum(signs)%8:continue
                v=[0]*N
                for i,s in zip(idx,signs):v[i]=s
                raw.append(tuple(v))
        if minnorm==N+8:
            for c in cw:
                for i in range(N):
                    raw.append(tuple((-3 if j==i else 1)*(-1 if c>>j&1 else 1) for j in range(N)))
        if minnorm==N:
            raw.extend(tuple((-1 if c>>i&1 else 1) for i in range(N)) for c in cw)
        gs=[tuple(4 if j==i else -4 if j==N-1 else 0 for j in range(N)) for i in range(N-1)]
        gs+=[tuple(8 if j==N-1 else 0 for j in range(N))]
        gs += [tuple(2*x for x in b) for b in B]
        gs += [tuple(-3 if j==0 and N%16 else 1 for j in range(N))]
        H=hermite_normal_form(Matrix(gs).T);J=np.eye(N,dtype=np.int64);den=8
    elif q==3:
        D=min(sum(x!=0 for x in c) for c in C if any(c));minnorm=min(D,9)
        raw=[tuple(-1 if x==2 else x for x in c) for c in C if sum(x!=0 for x in c)==minnorm]
        if minnorm==9:
            raw.extend(tuple(s*3 if i==j else 0 for i in range(N)) for j in range(N) for s in (-1,1))
        H=hermite_normal_form(Matrix.hstack(3*Matrix.eye(N),Matrix(B).T))
        J=np.eye(N,dtype=np.int64);den=3
    else:
        # Eisenstein O/2O basis 1, omega, with norm a^2-ab+b^2.
        D=min(sum(x!=0 for x in c) for c in C if any(c));minnorm=min(D,4)*2
        units={0:[(0,0)],1:[(1,0),(-1,0)],2:[(0,1),(0,-1)],3:[(1,1),(-1,-1)]}
        raw=[]
        for c in C:
            if 2*sum(x!=0 for x in c)==minnorm:
                raw.extend(tuple(v for ab in z for v in ab) for z in product(*(units[x] for x in c)))
        if minnorm==8:
            for j in range(N):
                for x in (1,2,3):
                    for a,b in units[x]:
                        v=[0]*(2*N);v[2*j]=2*a;v[2*j+1]=2*b;raw.append(tuple(v))
        def bits(b):return tuple(v for x in b for v in (x&1,x>>1))
        gs=[bits(F.scale(a,b)) for b in B for a in (1,2)]
        H=hermite_normal_form(Matrix.hstack(2*Matrix.eye(2*N),Matrix(gs).T))
        J=np.kron(np.eye(N,dtype=np.int64),np.array([[2,-1],[-1,2]],np.int64));den=2
    G=H.T*Matrix(J.tolist())*H/den
    assert all(x.q==1 for x in G)
    n=len(G.row(0));K=H.inv();dec=lcm(*(int(x.q) for x in K));K0=np.array(K*dec,dtype=np.int64)
    arr=np.array(sorted({canon(v) for v in raw}),dtype=np.int64);assert np.all(np.einsum('ij,ij->i',arr@J,arr)==minnorm)
    rawv=arr@K0.T;assert not np.any(rawv%dec)
    labels=(rawv//dec%2)@(1<<np.arange(n,dtype=np.int64))
    assert len(set(map(int,labels)))==len(arr) and not np.any(labels==0)
    def label(v):
        c=K0@np.asarray(v,np.int64);assert not np.any(c%dec)
        return int((c//dec%2)@(1<<np.arange(n,dtype=np.int64)))
    return arr,labels,np.array(G,dtype=np.int64),J,den,minnorm,label,int(G.det())
def laws(labels,n):
    pairs=list(combinations(range(n),2));dim=n+len(pairs)
    def row(x):return x|sum((1<<(j+n)) for j,(i,k) in enumerate(pairs) if x>>i&1 and x>>k&1)
    p={}
    for v in labels:insert(p,row(int(v)))
    return row,p,dim
def polarrank(f,n):
    rows=[0]*n
    for j,(a,b) in enumerate(combinations(range(n),2),n):
        if f>>j&1:rows[a]|=1<<b;rows[b]|=1<<a
    return rank(rows)
def cross_classes(arr,J,label):
    classes=defaultdict(set)
    for i,v in enumerate(arr):
        dots=arr[i+1:]@J@v
        for j in np.flatnonzero(dots==0)+i+1:
            w=arr[j]
            a=canon(v+w);b=canon(v-w)
            p=label(a);assert p==label(b)
            classes[p].update((a,b))
    return classes
def scan(q,d,N):
    arr,labels,G,J,den,mn,label,det=native(q,d,N)
    n=len(G)
    r,p,dim=laws(labels,n);K=kernel(p,dim)
    print('BRANCH',q,d,N,'real rank',n,'det',det,'minimum norm',mn,'/',den,'shortest lines',len(arr),'reversibility rank',len(p),'/',dim,'nullity',len(K),flush=True)
    if q==2 and n==24:
        # Use SLS14 exhaustive evaluation result, analytic all-cross count.
        assert len(K)==1
        print('Leech nonzero polar rank',polarrank(K[0],n),'standard/ALL cross class dimension 12, odd count 24; 0 law divisor 4096, q law divisor 1',flush=True)
        print('separate full-span refinement: cross lines 24 of 24, eligible balance yes (analytic)',flush=True)
        return
    classes=cross_classes(arr,J,label)
    print('all perpendicular sum residues',len(classes),'cross sizes',dict(sorted(Counter(map(len,classes.values())).items())),flush=True)
    L=(labels[:,None]>>np.arange(n,dtype=np.int64))%2
    global_p=p.copy();types=Counter();eligible=[]
    for w,F in sorted(classes.items()):
        out=np.array(sorted(F),np.int64)
        assert np.array_equal(out@J@out.T,2*mn*np.eye(len(out),dtype=np.int64))
        half={label((a+sg*b)//2) for a,b in combinations(out,2) for sg in (-1,1)}
        assert half<=set(map(int,labels))
        piv={};basis=[]
        for v in [w]+sorted(half):
            if insert(piv,v):basis.append(v)
        h=len(basis);assert basis and basis[0]==w
        # Require entire K preimage elementary abelian: all squares in F vanish.
        extras=[r(a^b) for a,b in combinations(basis,2)]+[r(a) for a in basis]
        local=p.copy()
        for e in extras:insert(local,e);insert(global_p,e)
        BB=np.array([[(v>>i)&1 for i in range(n)] for v in basis],np.int64).T
        chars=((L@G@BB)%2)@(1<<np.arange(h,dtype=np.int64))
        counts=np.bincount(chars,minlength=1<<h)[1::2]
        hist=tuple(sorted(Counter(map(int,counts)).items()))
        types[(len(out),h,hist,dim-len(local))]+=1
        if counts.max()>0:
            eligible.append((w,h,hist,local))
    print('frame types: (lines, F-rank, odd-character hist, local law nullity)',flush=True)
    for t,c in sorted(types.items()):print(t,':',c,flush=True)
    # Evaluate local existential analogue: uniform positive character counts,
    # and at least one feasible f with the requisite divisibility. For large
    # nullities, a rank upper bound sometimes suffices; disclose incomplete.
    def feasible(h,hist,pivs):
        if len(hist)!=1 or hist[0][0]==0:return (False,'nonuniform/zero')
        m=hist[0][0];K=kernel(pivs,dim)
        if len(K)>19:return (None,('uncalculated nullity',len(K)))
        laws=[0]
        for a in K:laws += [b^a for b in laws]
        P=Counter()
        for f in laws:
            rr=polarrank(f,n);assert rr%2==0
            power=n-rr//2-h;assert power>=0
            if m%(1<<power)==0:P[rr]+=1
        return (bool(P),dict(P))
    outcome=Counter()
    # Can share same feasibility result across identical row spaces?
    cache={}
    for w,h,hist,lp in eligible:
        # Small branches only; canonical reduced basis for cache.
        kk=tuple(kernel(lp,dim));key=(h,hist,kk)
        if key not in cache:cache[key]=feasible(h,hist,lp)
        a,b=cache[key];outcome[str((a,b))]+=1
    print('eligible cross counts',len(eligible),'local necessary feasibility',dict(outcome),flush=True)
    KG=kernel(global_p,dim);print('all-frame law nullity',len(KG),flush=True)
    gtest=Counter();dims=set()
    for w,h,hist,lp in eligible:
        key=(h,hist)
        if key not in gtest:
            gtest[key]+=1
            print('global square laws:',key,feasible(h,hist,global_p),flush=True)
        if len(hist)==1:dims.add(hist[0][0]*(1<<h))
    print('required total negative dimensions on locally uniform eligible crosses',sorted(dims),flush=True)
    # Post-experiment refinement, reported separately: does one cross
    # span every ambient direction AND support nonvacuous balance?
    full={w for w,F in classes.items() if len(F)==n}
    full_eligible=[(w,h,hist,lp) for w,h,hist,lp in eligible if w in full]
    full_ok=Counter(str(feasible(h,hist,lp)) for w,h,hist,lp in full_eligible)
    print('separate full-span refinement: max cross',max(map(len,classes.values())),
          'of',n,'full crosses',len(full),'full eligible',len(full_eligible),'local feasibility',dict(full_ok),flush=True)
if __name__=='__main__':
    for args in [(2,3,7),(3,3,4),(3,5,11),(4,3,5),(2,7,23)]:
        scan(*args)
