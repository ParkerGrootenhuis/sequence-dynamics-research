"""Derive commuting contexts from the zero residual of two closed projector joins.
Exact signed-monomial trace; no large spin matrices needed.
"""
import sys,json
from pathlib import Path
from itertools import combinations,product
from collections import Counter
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'checkpoint19'))
from geometry_collisions import native,build_data,raw_lattice,independent_w
from square_laws import insert
from all_contexts import hyperbolic

def hp_basis(G):
    n=len(G)
    def q(x):
        I=[i for i in range(n) if x>>i&1]
        return (sum(int(G[i,i])//2 for i in I)+sum(int(G[i,j]) for i,j in combinations(I,2)))%2
    def b(x,y):
        return sum(int(G[i,j]) for i in range(n) if x>>i&1 for j in range(n) if y>>j&1)%2
    W=[1<<i for i in range(n)];X=[];Y=[]
    from functools import reduce
    from operator import xor
    while W:
        v=next((reduce(xor,ss) for k in (1,2,3) for ss in combinations(W,k) if q(reduce(xor,ss))==0),None)
        assert v is not None
        w=next(x for x in W if b(x,v))
        if q(w):w^=v
        X.append(v);Y.append(w)
        p={};new=[]
        for x in W:
            y=x^(v if b(x,w) else 0)^(w if b(x,v) else 0)
            if insert(p,y):new.append(y)
        W=new
    h=n//2;assert len(X)==len(Y)==h
    for i in range(h):
        assert q(X[i])==q(Y[i])==0
        for j in range(h):assert b(X[i],X[j])==b(Y[i],Y[j])==0 and b(X[i],Y[j])==(i==j)
    L=np.array(X+Y,dtype=np.int64)
    def coords(labels):
        A=(np.asarray(labels,dtype=np.int64)[:,None]>>np.arange(n))&1
        B=(L[:,None]>>np.arange(n))&1
        t=(A@G@B.T)%2
        return (t[:,h:]@(1<<np.arange(h)))|((t[:,:h]@(1<<np.arange(h)))<<h)
    return X,Y,coords

def traces_num(seq,h):
    """Numerator of normalized trace of projector product; denominator 2^length.
    Multiply (1+sT_u) in the twisted group algebra T_xy=X^x Z^y.
    """
    coeff={0:1};mask=(1<<h)-1
    for u,s in seq:
        out=coeff.copy()
        for v,a in coeff.items():
            sign=(-1 if ((v>>h)&(u&mask)).bit_count()%2 else 1)
            w=v^u
            out[w]=out.get(w,0)+a*s*sign
        coeff=out
    return coeff.get(0,0)

def check_four(p,q,h):
    mask=(1<<h)-1
    assert not ((p&mask)&(p>>h)).bit_count()%2
    assert not ((q&mask)&(q>>h)).bit_count()%2
    b=(((p&mask)&(q>>h)).bit_count()+((q&mask)&(p>>h)).bit_count())%2
    for s,t in product((-1,1),repeat=2):
        a=(p,s);c=(q,t)
        ppqq=traces_num([a,a,c,c],h);pqpq=traces_num([a,c,a,c],h)
        assert ppqq-pqpq==2*b
        assert traces_num([a,c,a],h)==traces_num([a,a,c],h)
    return b

def exhaustive_k12():
    arr,labels,G,J,den,m,label,det=native(4,3,5)
    X,Y,co,inv=hyperbolic(G);h=len(X);L=list(map(int,co[labels]))
    hist=Counter(check_four(p,q,h) for p,q in combinations(L,2))
    assert sum(hist.values())==len(L)*(len(L)-1)//2
    print('K12 all unordered shortest pairs, all four signs: commuting vs noncommuting',hist,flush=True)
    # Check all order permutations on representative triples with random signs.
    from random import Random
    from itertools import permutations
    rng=Random(2001)
    for _ in range(1000):
        seq=[(v,rng.choice((-1,1))) for v in rng.sample(L,3)]
        assert len({traces_num(p,h) for p in permutations(seq)})==1
    print('1000 random triples, all six closed trace orders identical',flush=True)
    # Independent dense shift/sign matrix check for a commuting and an anticommuting pair.
    def matrix(p):
        mask=(1<<h)-1;a=p&mask;b=p>>h
        W=np.zeros((1<<h,1<<h),np.int64)
        for i in range(1<<h):W[i^a,i]=(-1 if (i&b).bit_count()%2 else 1)
        assert np.array_equal(W,W.T)
        return W
    for bit in (0,1):
        p,q=next((p,q) for p,q in combinations(L,2) if check_four(p,q,h)==bit)
        I=np.eye(1<<h,dtype=np.int64);P=I+matrix(p);Q=I+matrix(q)
        a=int(np.trace(P@P@Q@Q));b=int(np.trace(P@Q@P@Q))
        assert (a-b)==bit*2*(1<<h)
        print('dense check',bit,'raw trace numerators',a,b,'denominator',16*(1<<h),flush=True)

def frame_audit(greedy,leech):
    if leech:
        C,V,*_=build_data(greedy);H,G,arr,labels,label=raw_lattice(C,V)
        records=json.loads((ROOT/'checkpoint19'/('frames_greedy.json' if greedy else 'frames.json')).read_text())
    else:
        arr,labels,G,J,den,m,label,det=native(4,3,5)
        from geometry_collisions import catalog
        groups,_=catalog(arr,labels,J)
        records=[dict(frame=sorted(F),w=hex(w)) for w,F in sorted(groups.items())]
    X,Y,coord=hp_basis(G);h=len(X);L=coord(labels)
    n=len(G);S=(labels[:,None]>>np.arange(n))&1
    hist=Counter();checked=Counter()
    for i,r in enumerate(records):
        F=np.array(r['frame'],np.int64);w=int(r['w'],16)
        half={label((a+sg*b)//2) for a,b in combinations(F,2) for sg in (-1,1)}
        B=independent_w(w,half);assert len(B)==h
        piv={}
        for x in sorted(half):insert(piv,x)
        assert len(piv)==h # actual shortest probes span the context
        Z=(np.array(sorted(half),dtype=np.int64)[:,None]>>np.arange(n))&1
        clashes=(S@G@Z.T)%2
        row=tuple(sorted(Counter(map(int,clashes.sum(axis=1))).items()))
        hist[row]+=1
        assert row[0]==(0,len(half))
        # all pairwise tests are exactly given by commutator bit; demonstrate
        # an explicit closed-loop defect for each distinct conflict count.
        for value in sorted(set(map(int,clashes.sum(axis=1)))):
            k=int(np.flatnonzero(clashes.sum(axis=1)==value)[0])
            if value:
                j=int(np.flatnonzero(clashes[k])[0])
                a=int(L[k]);b=int(coord([sorted(half)[j]])[0])
                assert check_four(a,b,h)==1;checked[value]+=1
    print('Leech' if leech else 'K12','(conflicting shortest probes per candidate, number of candidates)',hist,'fourth trace witnesses',checked,flush=True)
if __name__=='__main__':
    if '--leech' in sys.argv:frame_audit('--greedy' in sys.argv,True)
    else:
        exhaustive_k12();frame_audit(False,False)
