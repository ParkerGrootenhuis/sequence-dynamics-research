"""Recover possible unmarked binary extensions from the old counts alone."""
from pathlib import Path
import sys
from collections import Counter
from itertools import combinations,product
import numpy as np
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'checkpoint16'))
from missing_triples import build_data,raw_lattice,crosses,native,cross_classes,independent_w
from square_laws import insert,kernel

def scan(count):
    N=len(count); h=N.bit_length()-1
    assert 1<<h==N
    out=[]
    for m in sorted(set(map(int,count[1:]))-{0}):
        p={}
        for i in np.flatnonzero(count!=m):insert(p,int(i))
        masks=kernel(p,h)
        vs=[0]
        for v in masks:vs += [v^b for b in vs]
        for v in vs[1:]:
            assert all(count[i]==m for i in range(N) if (i&v).bit_count()%2)
            out.append((m,v,len(p)))
    return tuple(out)

def measure(labels,G,F):
    n=len(G);h=len(F)
    bits=labels[:,None]>>np.arange(n)&1
    B=np.array(F,dtype=np.int64)[:,None]>>np.arange(n)&1
    vals=((bits@G@B.T)%2)@(1<<np.arange(h))
    return np.bincount(vals,minlength=1<<h)

def closure(gens):
    S={0}
    for g in gens:S|={s^g for s in S}
    return S

def verify(count,solution):
    m,v,r=solution;N=len(count);h=N.bit_length()-1
    full=np.r_[count,np.full(N,m)]
    def step(x):
        a=((x&(N-1))&v).bit_count()%2;b=x>>h
        return x^((a^b)*(N|(v&-v)))
    swap=np.array([step(i) for i in range(2*N)])
    assert np.all(full[swap]==full) and np.array_equal(swap[swap],np.arange(2*N))
    for j in range(h):
        p=np.arange(2*N);p[N:]^=1<<j
        assert np.all(full[p]==full)
    assert r==h-1
    U=closure([int(i) for i in range(N) if count[i]!=m])
    assert len(U)==N//2
    # Two permutations on the three nonzero quotient classes.
    t=v&-v; E=[t,N,N^t]
    gens=[tuple(E.index(step(i)) for i in E),tuple(E.index(i^(t if i&N else 0)) for i in E)]
    S={(0,1,2)}
    while True:
        T=S|{tuple(g[i] for i in p) for p in S for g in gens}
        if S==T:break
        S=T
    assert len(S)==6
    # translations by U on the two generators of a section of the quotient
    assert len(closure([u for u in U if u and u&(u-1)==0]))==len(U) # measured v=1
    return len(U),len(S),len(U)**2

def leech(greedy):
    C,V,*_=build_data(greedy)
    H,G,arr,labels,label=raw_lattice(C,V)
    for w,F in crosses(arr,label):
        count=measure(labels,G,F);count[0]+=len(G)*(len(G)+1)//2
        sols=scan(count)
        assert len(sols)==1
        m,v,r=sols[0];assert v==1 # only now compare to the known w
        U,s,tr=verify(count,sols[0])
        print('w',hex(w),'candidate (multiplicity,mask,exception rank)',sols,'U',U,'quotient permutations',s,'triples',tr,'new states',m*len(count))
        assert (m,U,s,tr)==(24,2048,6,4194304)
        # A one-channel perturbation. A single foreign count on opposite half blocks the exchange.
        modified=count.copy();modified[1]+=1
        assert not scan(modified)
        # A scalar trace test can admit false solutions.
        q=Counter()
        for i in range(1,len(count)):
            if i==1 or len(q)<2:
                d=2*sum(int(count[j]) for j in range(len(count)) if (i&j).bit_count()%2)
                if d%len(count)==0:q[d//len(count)]+=1
        assert 23 in q and 24 in q
        print('scalar comparison admits at least',sorted(q),'single-count perturbation rejected')
def companions():
    for args in [(2,3,7),(3,3,4),(3,5,11),(4,3,5)]:
        arr,labels,G,J,den,mn,label,det=native(*args)
        hist=Counter()
        for w,Fr in cross_classes(arr,J,label).items():
            pts=np.array(sorted(Fr),np.int64)
            half={label((a+sg*b)//2) for a,b in combinations(pts,2) for sg in [-1,1]}
            F=independent_w(w,half);count=measure(labels,G,F)
            answers=scan(count)
            hist[(len(pts),len(F),answers)]+=1
        print('companion',args,'rank',len(G),hist)
def small():
    # Independent brute enumeration of all ordered bases in dimension three.
    for counts in product(range(3),repeat=3):
        for m in (1,2,3):
            d=[7,*counts]+[m]*4
            found=False
            for a,b,c in product(range(1,8),repeat=3):
                perm=[0,a,b,a^b,c,c^a,c^b,c^a^b]
                if len(set(perm))==8 and max(a,b)>3 and [d[i] for i in perm]==d:
                    found=True;break
            assert found==any(u==m for u,v,r in scan(np.array(d[:4])))
    print('small brute table checks',81)
    # Sparse support stabilizer inside the translation group.
    T={i<<1 for i in range(32)}|{1^(i<<6) for i in range(64)}
    shifts=[a for a in range(4096) if all((a^t) in T for t in T)]
    assert shifts==[0]
    print('sparse support size',len(T),'preserving translations',shifts)
if __name__=='__main__':
    if '--small' in sys.argv:small()
    elif '--companions' in sys.argv:companions()
    else:leech('--greedy' in sys.argv)
