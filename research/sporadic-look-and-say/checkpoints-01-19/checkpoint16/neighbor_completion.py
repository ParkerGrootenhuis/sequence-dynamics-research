"""Search all one-bit reciprocal lattice repairs.

For rank24, exact count/classification prunes root-bearing neighbors via
the general full-cross/nonvacuity lemma (report). For rank8 enumerate
every singular residue and verify every root shell and cross obstruction.
No predetermined all-ones parity kernel or special neighbor vector in search.
"""
import sys
from pathlib import Path
from itertools import combinations,product
from collections import Counter
from math import lcm
import numpy as np
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'checkpoint14'))
from square_laws import insert,rank,raw_lattice
sys.path.insert(0,str(ROOT/'checkpoint15'))
from companion_balance import laws,cross_classes,canon
sys.path.insert(0,str(ROOT/'checkpoint08'))
from discover import events
sys.path.insert(0,str(ROOT/'checkpoint03'))
from difference_parity import select,generators,span
def bits(c,n):return [(c>>i)&1 for i in range(n)]
def basis(C):
    piv={};out=[]
    for c in sorted(C):
        if insert(piv,c):out.append(c)
    return out
def binary_quotient(C,n):
    B=basis(C);p={}
    for c in B:insert(p,c)
    q=[]
    for i in range(n):
        if insert(p,1<<i):q.append(1<<i)
    assert len(q)+len(B)==n
    W=[0]
    for v in q:W += [x^v for x in W]
    return B,W
def H_A(C,n):
    B,Q=binary_quotient(C,n)
    H=hermite_normal_form(Matrix.hstack(2*Matrix.eye(n),Matrix([bits(c,n) for c in B]).T))
    assert H.det()==2**(n//2)
    G=H.T*H/2
    assert G.det()==1 and all(x.q==1 for x in G) and all(G[i,i]%2==0 for i in range(n))
    return H,Q
def norm(x):return int(x@x)
def parity_vector(a,H):
    h=np.array(H,dtype=np.int64)
    u=a@h;assert not np.any(u%2)
    return (u//2)%2
def candidate(a,H):
    h=np.array(H,dtype=np.int64);n=len(a);ch=parity_vector(a,H)
    assert norm(a)%8==0 and np.any(ch)
    i=int(np.flatnonzero(ch)[0]);t=h[:,i]
    M=h-t[:,None]*ch[None,:];M[:,i]=2*t
    assert abs(int(Matrix(M.tolist()).det()))==2*int(H.det())
    ap=a.copy()
    if norm(a)%16:
        assert norm(a)%16==8
        ap=min((a+2*t,a-2*t),key=norm)
    assert norm(ap)%16==0
    HH=hermite_normal_form(Matrix.hstack(Matrix((2*M).tolist()),Matrix(ap.tolist())))
    assert HH.det()==2**(3*n//2)
    G=HH.T*HH/8
    assert G.det()==1 and all(x.q==1 for x in G) and all(G[i,i]%2==0 for i in range(n))
    return HH,ap,G
def all_counts(C,Q,n):
    # Singularity condition of a=c+2b on N/2N:
    # q(a)=wt(c)/4 + parity(b & complement(c)).
    # Evaluate all candidates by parity joins, using split LUT.
    N=(1<<n)-1;B=np.array(Q,np.int64)
    lut=np.array([x.bit_count()%2 for x in range(1<<min(n,12))],np.int64)
    h=min(n,12);mask=(1<<h)-1
    counts=Counter();sing=[]
    for c in sorted(C):
        m=N^c;x=B&m
        par=lut[x&mask]^lut[x>>h] if n>h else lut[x&mask]
        good=B[(par+(c.bit_count()//4))%2==0]
        if c==0:good=good[good!=0]
        expected=len(Q) if c==N else len(Q)//2-int(c==0)
        assert len(good)==expected
        counts[c.bit_count()]+=len(good)
        if n==8:sing.extend((c,int(b)) for b in good)
    assert sum(counts.values())==2**(n-1)+2**(n//2-1)-1
    return counts,sing
def roots8(C):
    # All raw vectors of norm 16 at scale sqrt(8), grouped by parity.
    # Only c in C required for new neighbor cosets.
    def enum(par,i,budget):
        if i==len(par):
            if budget==0:yield ()
            return
        m=int(budget**.5)
        for j in range(-m,m+1):
            if j%2!=par[i]:continue
            for x in enum(par,i+1,budget-j*j):yield (j,*x)
    return {c:np.array([v for v in enum(bits(c,8),0,16) if v>tuple(-x for x in v)],np.int64) for c in C}
def audit8(C,H,sing):
    opts=roots8(C);lut=np.zeros(256,np.int8);lut[list(C)]=1;twos=1<<np.arange(8,dtype=np.int64)
    hist=Counter();checks=0
    for c,b in sing:
        a=np.array(bits(c,8),np.int64)+2*np.array(bits(b,8),np.int64)
        HH,ap,G=candidate(a,H)
        def in_M(y):
            return (lut[(y%2)@twos]==1)&((y@a)%4==0)
        E=opts[0];O=opts[c];roots=set(map(tuple,E[in_M(E//2)]))|set(map(tuple,O[in_M((O-ap)//2)]))
        arr=np.array(sorted(roots),np.int64);assert len(arr)==120
        inv=HH.inv();den=lcm(*(int(x.q) for x in inv))
        K=np.array(inv*den,dtype=np.int64)
        def label(v):
            y=K@np.asarray(v,np.int64);assert not np.any(y%den)
            return int((y//den%2)@twos)
        labels=np.array([label(v) for v in arr],np.int64)
        assert len(set(labels))==120 and not np.any(labels==0)
        _,p,dim=laws(labels,8);assert dim==len(p)==36
        classes=cross_classes(arr,np.eye(8,dtype=np.int64),label)
        G0=np.array(G,dtype=np.int64);L=(labels[:,None]>>np.arange(8,dtype=np.int64))%2
        for w,F in classes.items():
            assert len(F)==8
            F=np.array(sorted(F),np.int64)
            half={label((x+sg*y)//2) for x,y in combinations(F,2) for sg in [-1,1]}
            pp={};B=[]
            for x in [w]+sorted(half):
                if insert(pp,x):B.append(x)
            assert len(B)==7
            P=np.array([bits(x,8) for x in B],np.int64).T
            chars=((L@G0@P)%2)@(1<<np.arange(len(B),dtype=np.int64))
            counts=np.bincount(chars,minlength=1<<len(B))
            assert np.all(counts[1::2]==1)
            # f=0 implies even multiplicity from gauge covariance, impossible
            checks+=1
        hist[(len(arr),len(classes),len(p))]+=1
    print('all rank8 neighbors exact: (root lines,cross classes,reversibility rank)',dict(hist),'crosses checked',checks,'all fail sign balance (requires 1 vs divisor2)',flush=True)
def audit(C,mode):
    n=max(c.bit_length() for c in C);H,Q=H_A(C,n);Counts,sing=all_counts(C,Q,n)
    print(mode,'n',n,'Construction-A basis determinant',H.det(),'quotient reps',len(Q),
          'all singular nonzero classes by residue weight',dict(sorted(Counts.items())),flush=True)
    if n==8:
        audit8(C,H,sing);return
    # Rootful even lattice, n>=9, cannot give a full nonvacuous cross
    # (proof in report), so all c except all ones retain a coordinate root
    # and are excluded; no enumeration of their full shells is needed.
    remaining=[c for c in C if all(c>>i&1 for i in range(n))]
    assert len(remaining)==1
    c=remaining[0];print('excluded via retained roots',sum(Counts.values())-Counts[n],
          'remaining possible classes',Counts[n],flush=True)
    # All odd classes are conjugate by sign isometries of Construction A.
    # Check all b produce same raw residue after the indicated flips:
    for b in Q:
        a=np.array(bits(c,n),np.int64)+2*np.array(bits(b,n),np.int64)
        w=a*np.array([(-1 if b>>i&1 else 1) for i in range(n)],np.int64)
        assert np.all((w-1)%4==0)
    # Choose canonical representative solely after filtering.
    HH,ap,G=candidate(np.array(bits(c,n),np.int64),H)
    # Independent construction from SLS02/10 raw generated code coordinates.
    sys.path.insert(0,str(ROOT/'checkpoint10'))
    from greedy_bridge import shell
    _,V,*_=shell(n,C)
    H_old,*_=raw_lattice(C,V)
    assert HH==H_old
    print('only retained orbit: even neighbor representative',ap.tolist(),'basis determinant',HH.det(),'exact equality to prior generated Leech lattice; shortest shell',len(V),flush=True)
if __name__=='__main__':
    if '--cyclic' in sys.argv:
        C=set(span(generators(select(23)[0][0],23)));audit(C,'cyclic control')
    else:
        # By prior perfect-code/repair theorem there are two nontrivial
        # binary candidates. Stop after those two Type-II events, NOT a
        # rootlessness or target-dimension test.
        found=0
        for N,D,H,R,C in events():
            if R['extended_self_dual'] and R['extended_doubly_even']:
                audit(set(C),'length-free discovery')
                found+=1
                if found==2:break
