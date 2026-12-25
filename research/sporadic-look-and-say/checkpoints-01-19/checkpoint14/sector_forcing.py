"""Character sizes from lattice descriptions before any spin module.
Also audit the finite ingredients in the 24D multiplicity uniqueness proof.
"""
import sys
from collections import Counter
from itertools import combinations
from random import Random
from pathlib import Path
import numpy as np
from square_laws import build_data,raw_lattice,insert,rank

def canon(v):
    v=tuple(map(int,v));return max(v,tuple(-x for x in v))
def bits(xs,n=24):
    return sum(1<<i for i in xs)
def independent(xs):
    p={};out=[]
    for x in xs:
        if insert(p,x):out.append(x)
    return out

def crosses(arr,label):
    lookup={tuple(v) for v in arr}
    n=arr.shape[1]
    # First cross from a simple perpendicular pair, then four arbitrary ones.
    rng=Random(1414)
    pairs=[(np.array([4,4]+[0]*(n-2)),np.array([4,-4]+[0]*(n-2)))]
    for _ in range(4):
        v=arr[rng.randrange(len(arr))]
        inds=np.flatnonzero(arr@v==0);w=arr[inds[rng.randrange(len(inds))]]
        pairs.append((v,w))
    for v,w in pairs:
        h=v+w;assert h@h==64 and v@w==0
        dots=arr@h;inds=np.flatnonzero(np.abs(dots)==32)
        out={canon(h)}
        for i in inds:
            p=arr[i] if dots[i]>0 else -arr[i];q=h-p
            assert canon(q) in lookup
            out.add(canon(p-q))
        F=np.array(sorted(out),dtype=np.int64)
        assert len(inds)==46 and np.array_equal(F@F.T,64*np.eye(n,dtype=np.int64))
        w=label(h);assert all(label(f)==w for f in F)
        half=sorted({label((a+sg*b)//2) for a,b in combinations(F,2) for sg in [-1,1]})
        assert len(half)==n*(n-1)
        basis=independent([w]+half)
        assert len(basis)==n//2 and basis[0]==w
        yield w,basis

def character_counts(C,V):
    H,G,arr,labels,label=raw_lattice(C,V);n=len(G)
    # Quadratic descriptor moment: the frame half sums and differences
    # span all symmetric matrices (proof in report).
    expect=len(arr)*32//n
    assert np.array_equal(arr.T@arr,expect*np.eye(n,dtype=np.int64))
    print('sum of raw outer products',expect,'times identity; symmetric description dimension',n*(n+1)//2,flush=True)
    L=(labels[:,None]>>np.arange(n,dtype=np.int64))%2
    seen=set()
    for w,F in crosses(arr,label):
        B=np.array([[(f>>i)&1 for i in range(n)] for f in F],dtype=np.int64).T
        assert not np.any((B.T@G@B)%2)
        # Label each line by its signs against the actual frame, not from spin.
        values=((L@G@B)%2)@(1<<np.arange(len(F),dtype=np.int64))
        counts=np.bincount(values,minlength=1<<len(F))
        levels=Counter(map(int,counts[::2]));odd=Counter(map(int,counts[1::2]))
        assert levels=={552:1,64:759,0:1288} and odd=={24:2048}
        assert counts[0]==552
        m=int(counts[1]);assert m==24
        # If square map is zero and all gauge changes covariant, each K
        # negative character has 2^(n-r) possible extensions, each equal
        # multiplicity. Balance with shell channels fails integrally.
        gauge_orbit=1<<(n-len(F));assert m%gauge_orbit
        print('cross',hex(w),'even character multiplicities',dict(sorted(levels.items())),
              'odd relative-to-frame multiplicities',dict(odd),'balance m',m,
              'commuting extension minimum per negative character',gauge_orbit,flush=True)
        seen.add(w)
    assert len(seen)==5
    d=n//2
    print('forced spin multiplicity',m,'irreducible size',1<<d,'negative sector',m*(1<<d),
          'total rank',n*(n+1)//2+len(arr)+m*(1<<d),flush=True)

def sextet_audit(C):
    # Odd characters of sign-code D are C-cosets represented by singleton
    # or triple supports. Distinctness uses minimum code weight 8.
    p=independent(sorted(C));n=24
    odd_reps=[bits(s) for l in [1,3] for s in combinations(range(n),l)]
    def sig(x,bb=p):return sum(((x&b).bit_count()%2)<<j for j,b in enumerate(bb))
    assert len({sig(x) for x in odd_reps})==2**11
    even2={sig(bits(s)) for s in combinations(range(n),2)}
    even4={sig(bits(s)) for s in combinations(range(n),4)}
    assert len(even2)==276 and len(even4)==1771 and not even2&even4 and 0 not in even2|even4
    assert len(even2|even4|{0})==2**11
    print('even sign-code character classes: zero 1, pair 276, tetrad 1771',flush=True)
    from lattice_rewrite import sextet
    tetrads=sextet(C);tmask=[bits(t) for t in tetrads]
    even=[c for c in C if not ((c&tmask[0]).bit_count()%2)]
    assert len(even)==2048 and all(not ((c&t).bit_count()%2) for c in even for t in tmask)
    E=independent(even)
    assert len({sig(1<<j,E) for j in range(n)})==n
    # Twice the sextet involution. Each block is J-2I; one block negated.
    T=np.zeros((n,n),dtype=np.int64)
    for j,t in enumerate(tetrads):T[np.ix_(t,t)]=(-1 if j==0 else 1)*(np.ones((4,4),np.int64)-2*np.eye(4,dtype=np.int64))
    assert np.array_equal(T@T,4*np.eye(n,dtype=np.int64))
    def permute(c,p):return sum(1<<int(p[i]) for i in range(n) if c>>i&1)
    for c in even:
        sg=np.array([(-1 if c>>i&1 else 1) for i in range(n)],np.int64)
        U=(T*sg[None,:])@T
        assert np.all(np.count_nonzero(U,axis=0)==1) and np.all(np.count_nonzero(U,axis=1)==1)
        perm=np.argmax(np.abs(U),axis=0);assert np.all(np.abs(U[perm,np.arange(n)])==4)
        mask=bits(i for i in range(n) if U[i].sum()<0)
        assert mask in C and all(permute(c0,perm) in C for c0 in p)
    print('odd sign-code characters: singleton 24, triple 2024; all distinct',flush=True)
    print('even tetrad signs',len(even),'conjugates all verified monomial in code stabilizer; 24 restricted coordinate characters distinct',flush=True)

if __name__=='__main__':
    C,V,*_=build_data('--greedy' in sys.argv)
    character_counts(C,V);sextet_audit(C)
