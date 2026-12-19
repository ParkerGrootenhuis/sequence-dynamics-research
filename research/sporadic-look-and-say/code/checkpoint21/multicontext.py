"""Countermodel: explicit multiple compatible contexts with full quadratic rank.
All contexts are original first-collision frames, not selected by target order.
"""
from pathlib import Path
from itertools import combinations
from collections import Counter
import sys,json
import numpy as np
R=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(R/'checkpoint20'),str(R/'checkpoint19'),str(R/'checkpoint21')]
from geometry_collisions import native,catalog,independent_w
from all_contexts import spans,hyperbolic
from linear_context import projectors,full_rank
from compound import pivots
from join_order import check_four
arr,labels,G,J,den,m,label,det=native(4,3,5)
cls,_=catalog(arr,labels,J);Q=projectors(arr)
P={w:projectors(np.array(sorted(F),np.int64)).sum(axis=0) for w,F in cls.items()}
records=[]
for w,F in sorted(cls.items()):
    F=np.array(sorted(F),np.int64)
    half={label((a+sg*b)//2) for a,b in combinations(F,2) for sg in (-1,1)}
    B=independent_w(w,half);V=set(spans(B))
    I=np.flatnonzero([int(x) in V for x in labels]);keys=sorted(V&cls.keys())
    M=np.vstack([Q[I],np.array([P[x] for x in keys])])
    assert len(M)==63
    records.append((w,B,V,M))
w,B,V,M=records[0];rank=len(pivots(M));hist=Counter()
chosen=[0]
print('first context',hex(w),'rank',full_rank(M),flush=True)
while rank<78:
    best=None;top=rank;hist.clear()
    for j,(w1,B1,V1,M1) in enumerate(records):
        if j in chosen:continue
        A=np.vstack([M,M1]);r=len(pivots(A));hist[r]+=1
        if r>top:top=r;best=j
    print('rank histogram on adding an original context',dict(sorted(hist.items())),flush=True)
    assert best is not None
    w1,B1,V1,M1=records[best]
    M=np.vstack([M,M1]);rank=full_rank(M);assert rank==top
    chosen.append(best)
    print('best new context',hex(w1),'cumulative rank',rank,flush=True)
X,Y,co,inv=hyperbolic(G);h=len(X)
for i,j in combinations(chosen,2):
    w,B,V,M=records[i];w1,B1,V1,M1=records[j]
    a,b=sorted(V-{0}),sorted(V1-{0})
    A=(np.array(a,np.int64)[:,None]>>np.arange(12))&1
    C=(np.array(b,np.int64)[:,None]>>np.arange(12))&1
    clashes=(A@G@C.T)%2
    u,v=np.argwhere(clashes)[0]
    assert check_four(int(co[a[u]]),int(co[b[v]]),h)==1
    print('contexts',hex(w),hex(w1),'intersection labels',len(V&V1),'noncommuting ordered cross-pairs',int(clashes.sum()),'explicit fourth-order mismatch',hex(a[u]),hex(b[v]),flush=True)
cert=[dict(w=hex(records[i][0]),basis=[hex(x) for x in records[i][1]]) for i in chosen]
(Path(__file__).parent/'multicontext.json').write_text(json.dumps(cert,indent=2)+'\n')
