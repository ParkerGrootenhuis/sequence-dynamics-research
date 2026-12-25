"""Find missing reciprocal label triples before a new sign sector is supplied.

Conservative completion: old character multiplicities must stay fixed.
For new labels y, require same-size y+x for every old eligible x.
"""
import sys
from pathlib import Path
from collections import Counter
from itertools import combinations
import numpy as np
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'checkpoint14'))
from square_laws import raw_lattice,build_data
from sector_forcing import crosses
sys.path.insert(0,str(ROOT/'checkpoint15'))
from companion_balance import native,cross_classes
from collision_gluing import blocked_join

def independent_w(w,half):
    from square_laws import insert
    p={};out=[]
    for x in [w]+sorted(half):
        if insert(p,x):out.append(x)
    return out

def diagnose(counts,h,verbose=True):
    # In these coordinates bit zero is the character evaluated on w.
    A=np.arange(1,1<<h,2,dtype=np.int64)
    ms=set(map(int,counts[A]))
    if len(ms)!=1 or 0 in ms:
        return (tuple(sorted(ms)), 'no positive uniform eligible multiplicity')
    m=next(iter(ms));B=np.where(counts==m,1,0).astype(np.int64)
    B[0]=0 # exclude zero label from reciprocal triple
    J=blocked_join(B,B)
    overlap=Counter(map(int,J[A]))
    failures=int(np.count_nonzero(J[A]==0))
    if not failures:
        return (m, tuple(sorted(overlap.items())), 'old layer can already supply a triple for each eligible label')
    # All A spans the old label space: A+A contains the entire even hyperplane,
    # and A itself the whole odd coset. Start a single new binary basis label.
    N=1<<h;new={N};sizes=[len(new)]
    for _ in range(3):
        # XOR join of the indicator of the generated new coset with A.
        old=np.zeros(N,np.int64);old[[x^N for x in new]]=1
        av=np.zeros(N,np.int64);av[A]=1
        nxt=set(map(int,np.flatnonzero(blocked_join(old,av)>0)^N))
        newer=new|nxt
        if newer==new:break
        new=newer;sizes.append(len(new))
    assert len(new)==N and all(x&N for x in new)
    if verbose:
        print('eligible multiplicity',m,'labels',len(A),'old same-size nonzero labels',int(B.sum()),
              'old ordered partner counts',dict(sorted(overlap.items())),'missing eligible',failures,
              'new type closure sizes',sizes,'new dimensions',N*m,flush=True)
    return (m,tuple(sorted(overlap.items())),tuple(sizes),N*m)

def leech(greedy):
    C,V,*_=build_data(greedy)
    H,G,arr,labels,label=raw_lattice(C,V);n=len(G)
    bits=(labels[:,None]>>np.arange(n,dtype=np.int64))%2
    seen=set()
    for w,F in crosses(arr,label):
        B=np.array([[(f>>i)&1 for i in range(n)] for f in F],np.int64).T
        chars=((bits@G@B)%2)@(1<<np.arange(len(F),dtype=np.int64))
        counts=np.bincount(chars,minlength=1<<len(F))
        # Add quadratic sector at zero, but nonzero old labels only used.
        counts[0]+=n*(n+1)//2
        d=diagnose(counts,len(F))
        assert d==(24,((0,2048),),(1,2049,4096),98304)
        seen.add(w)
    assert len(seen)==5
    print('five frames: no old triples, minimum one extra binary label direction, same closure',flush=True)

def companion():
    for args in [(2,3,7),(3,3,4),(3,5,11),(4,3,5)]:
        arr,labels,G,J,den,mn,label,det=native(*args);n=len(G)
        classes=cross_classes(arr,J,label)
        L=(labels[:,None]>>np.arange(n,dtype=np.int64))%2
        hist=Counter()
        for w,Fr in sorted(classes.items()):
            F=np.array(sorted(Fr),np.int64)
            half={label((a+sg*b)//2) for a,b in combinations(F,2) for sg in (-1,1)}
            basis=independent_w(w,half)
            B=np.array([[(v>>i)&1 for i in range(n)] for v in basis],np.int64).T
            chars=((L@G@B)%2)@(1<<np.arange(len(basis),dtype=np.int64))
            counts=np.bincount(chars,minlength=1<<len(basis))
            hist[(len(F),len(basis),diagnose(counts,len(basis),False))]+=1
        print('companion',args,'real rank',n,'full frame triple diagnostics',flush=True)
        for k,v in hist.items():print(k,':',v,flush=True)
if __name__=='__main__':
    if '--companions' in sys.argv:companion()
    else:leech('--greedy' in sys.argv)
