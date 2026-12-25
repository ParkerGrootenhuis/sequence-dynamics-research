"""Check whether geometric context completion stays inside one abelian sign context."""
import sys
from pathlib import Path
from collections import Counter
from itertools import combinations
import numpy as np
from geometry_collisions import native,canon,catalog,independent_w,build_data,raw_lattice,inspect,signature
from companion_balance import laws,polarrank
from square_laws import kernel
from symmetry import closure,measure
def analyze(arr,labels,G,J,label,w,F):
    half={canon((a+sg*b)//2) for a,b in combinations(F,2) for sg in (-1,1)}
    hs={label(v) for v in half}
    B=independent_w(w,hs);Fspan=closure(B)
    spanmask=np.array([int(x) in Fspan for x in labels])
    L=(labels[:,None]>>np.arange(len(G)))&1
    Z=(np.array(B,dtype=np.int64)[:,None]>>np.arange(len(G)))&1
    prod=(L@G@Z.T)%2
    cmask=~np.any(prod,axis=1)
    isotropic=not np.any((Z@G@Z.T)%2)
    assert hs<=Fspan
    commuting=set(map(int,labels[cmask]))
    return (len(F),len(B),isotropic,len(half),int(spanmask.sum()),int(cmask.sum()),
            sum(1 for v in half if label(v) not in commuting))
def native_check():
    for args in [(2,3,7),(3,3,4),(3,5,11),(4,3,5)]:
        arr,labels,G,J,den,m,label,det=native(*args);classes,_=catalog(arr,labels,J)
        r,p,dim=laws(labels,len(G));K=kernel(p,dim)
        if np.all(np.diag(G)%2==0):
            q=sum((int(G[i,i])//2%2)<<i for i in range(len(G)))|sum((int(G[i,j])%2)<<(len(G)+k) for k,(i,j) in enumerate(combinations(range(len(G)),2)))
            print('branch',args,'norm quadratic',hex(q),'reversible kernel dimension',len(K),'norm is unique nonzero',K==[q],flush=True)
            if args==(4,3,5):assert K==[q] and polarrank(q,len(G))==len(G)
        hist=Counter()
        for w,Fr in sorted(classes.items()):
            F=np.array(sorted(Fr),np.int64);row=analyze(arr,labels,G,J,label,w,F)
            hist[row]+=1
            if args==(4,3,5):assert row==(6,6,True,30,30,30,0)
        print(args,'(frame size, binary rank, isotropic, recovered probes, probes in span, commuting shell probes, noncommuting recovered)',hist,flush=True)
def leech(greedy):
    import json
    p=Path(__file__).parent/('frames_greedy.json' if greedy else 'frames.json')
    records=json.loads(p.read_text())
    C,V,*_=build_data(greedy);H,G,arr,labels,label=raw_lattice(C,V)
    for rec in records:
        F=np.array(rec['frame'],np.int64);w=int(rec['w'],16)
        row=analyze(arr,labels,G,np.eye(len(G),dtype=np.int64),label,w,F)
        assert row==(24,12,True,552,552,552,0)
        print('w',hex(w),row,flush=True)
if __name__=='__main__':
    if '--companions' in sys.argv:native_check()
    else:leech('--greedy' in sys.argv)
