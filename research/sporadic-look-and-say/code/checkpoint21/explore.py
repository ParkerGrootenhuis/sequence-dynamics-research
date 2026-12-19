from pathlib import Path
import sys,json
import numpy as np
from itertools import combinations
from collections import Counter
R=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(R/'checkpoint20'))
sys.path.insert(0,str(R/'checkpoint19'))
from linear_context import projectors,rank_mod,full_rank
from geometry_collisions import native,catalog,independent_w
from all_contexts import spans,hyperbolic
arr,labels,G,J,den,m,label,det=native(4,3,5)
classes,_=catalog(arr,labels,J)
S=projectors(arr)
data={w:projectors(np.array(sorted(F),np.int64)) for w,F in classes.items()}
P={w:A.sum(axis=0) for w,A in data.items()}
def ctx(B):
    V=set(spans(B))
    I=np.flatnonzero([int(l) in V for l in labels])
    keys=sorted(V&classes.keys())
    short=S[I]
    pool=np.array([P[w] for w in keys],np.int64).reshape((-1,78))
    full=np.concatenate([short]+[data[w] for w in keys],axis=0)
    return I,keys,np.concatenate([short,pool],axis=0),full
records=json.loads((R/'checkpoint20/all_contexts.json').read_text())['rows']
for rec in records:
    B=[int(x,16) for x in rec['witness']]
    I,keys,pool,full=ctx(B)
    print('stratum',rec['probes'],rec['plateau'],rec['signatures'],'pool/full rank',full_rank(pool),full_rank(full),flush=True)

# First collision context
w=min(classes);F=np.array(sorted(classes[w]),np.int64)
half={label((a+sg*b)//2) for a,b in combinations(F,2) for sg in (-1,1)}
B=independent_w(w,half)
I,keys,pool,full=ctx(B)
print('first w',hex(w),'basis',list(map(hex,B)),'pool/full ranks',full_rank(pool),full_rank(full),flush=True)
# Actual linear responses of shortest projectors to each probe.
A=(arr@J@arr[I].T)**2
U=[(arr@J@np.array(sorted(classes[w]),np.int64).T)**2 for w in keys]
M=np.column_stack([A,*[u.sum(axis=1) for u in U]])
N=np.column_stack([A,*U])
print('response pool/unpool ranks',full_rank(M),full_rank(N),flush=True)
# pair of shortest lines (include repeats)
g={};h={};truecoll=0;falsecoll=0;fullmult=0;witness=None;wit2=None
for i in range(len(arr)):
    for j in range(i,len(arr)):
        key=(M[i]+M[j]).tobytes()
        s=(S[i]+S[j]).tobytes()
        if key in g:
            k,l,old=g[key]
            if s==old:truecoll+=1
            else:
                falsecoll+=1
                if witness is None:witness=(i,j,k,l)
                p=np.concatenate([A[i]+A[j],*[np.sort(u[i]+u[j]) for u in U]])
                q=np.concatenate([A[k]+A[l],*[np.sort(u[k]+u[l]) for u in U]])
                if np.array_equal(p,q):
                    fullmult+=1
                    if wit2 is None:wit2=(i,j,k,l)
        else:g[key]=(i,j,s)
print('pair count',len(arr)*(len(arr)+1)//2,'distinct pool',len(g),'same full tensor',truecoll,'different from first tensor',falsecoll,'same multiset too',fullmult,'witness',witness,'multiset witness',wit2,flush=True)
# arbitrary two compatible context search using first collision classes
for w2,F2 in sorted(classes.items()):
    if w2==w:continue
    F2=np.array(sorted(F2),np.int64)
    H2={label((a+sg*b)//2) for a,b in combinations(F2,2) for sg in (-1,1)}
    B2=independent_w(w2,H2)
    I2,keys2,pool2,full2=ctx(B2)
    r=rank_mod(np.concatenate([pool,pool2]))
    if r==78:
        print('two context full rank',hex(w),hex(w2), 'basis2',list(map(hex,B2)),flush=True);break
else:print('no pair full rank',flush=True)
