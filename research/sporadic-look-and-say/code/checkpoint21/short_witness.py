"""Exhaustive triples using homomorphic modular hash as candidate filter.
No false negative: identical response necessarily hashes identically.
Check all candidate equalities exactly; no randomness in conclusions.
"""
from pathlib import Path
import sys,json,math
import numpy as np
from itertools import combinations
R=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(R/'checkpoint20'),str(R/'checkpoint19')]
from geometry_collisions import native,catalog,independent_w
from linear_context import projectors
from all_contexts import spans
arr,labels,G,J,den,m,label,det=native(4,3,5)
cls,_=catalog(arr,labels,J);w=min(cls);F=np.array(sorted(cls[w]),np.int64)
half={label((a+sg*b)//2) for a,b in combinations(F,2) for sg in (-1,1)}
B=independent_w(w,half);V=set(spans(B))
I=np.flatnonzero([int(x) in V for x in labels])
keys=sorted(cls.keys()&V)
parts=[(arr@J@arr[I].T)**2,*[(arr@J@np.array(sorted(cls[x]),np.int64).T)**2 for x in keys]]
N=np.concatenate(parts,axis=1)
M=np.concatenate([parts[0],*[x.sum(axis=1,keepdims=True) for x in parts[1:]]],axis=1)
Q=projectors(arr);n=len(arr);count=math.comb(n+2,3)

def run(A,tag):
    t=np.random.default_rng(2101).integers(0,2**64,size=A.shape[1],dtype=np.uint64)
    h=A.astype(np.uint64)@t
    # Encode triple by a base-n integer of 3 sorted indices.
    vals=np.empty(count,np.uint64);codes=np.empty(count,np.uint32);a=0
    for i in range(n):
        jj,kk=np.triu_indices(n-i)
        j=jj+i;k=kk+i;b=a+len(j)
        vals[a:b]=h[i]+h[j]+h[k]
        codes[a:b]=i*n*n+j*n+k;a=b
    assert a==count
    order=np.argsort(vals);v=vals[order]
    p=np.flatnonzero(v[1:]==v[:-1])
    print(tag,'triple count',count,'equal hash adjacent pairs',len(p),flush=True)
    same_geom=0;diff_geom=0;hash_false=0;witness=None;mult_witness=None
    for idx in p:
        # Adjacent suffices to detect distinct full tensor within a run if
        # the hash is collision-free on actual signatures in each run. If
        # a false hash collision is found, abort classification.
        cs=codes[order[idx:idx+2]].astype(np.int64)
        ids=np.stack([cs//(n*n),cs//n%n,cs%n],axis=1)
        a,b=ids
        if not np.array_equal(A[a].sum(axis=0),A[b].sum(axis=0)):
            hash_false+=1;continue
        if np.array_equal(Q[a].sum(axis=0),Q[b].sum(axis=0)):
            same_geom+=1;continue
        diff_geom+=1
        if witness is None:witness=ids.tolist()
        if mult_witness is None and all(np.array_equal(np.sort(P[a].sum(axis=0)),np.sort(P[b].sum(axis=0))) for P in parts[1:]):
            mult_witness=ids.tolist()
    assert hash_false==0
    print(tag,'adjacent equal description, same geometry',same_geom,'different geometry',diff_geom,'witness',witness,'multiset witness',mult_witness,flush=True)
    if witness:
        a,b=np.array(witness);D=(Q[a].sum(axis=0)-Q[b].sum(axis=0))
        delta=((arr@J@arr[a].T)**2).sum(axis=1)-((arr@J@arr[b].T)**2).sum(axis=1)
        p=int(np.flatnonzero(delta)[0]);print('witness continuation',p,'raw difference',int(delta[p]),flush=True)
        assert np.any(D)
        (Path(__file__).parent/('triple_'+tag+'.json')).write_text(json.dumps(dict(indices=witness,vectors=[[arr[i].tolist() for i in x] for x in witness],continuation=p,continuation_vector=arr[p].tolist(),difference=int(delta[p]),multiset_witness=mult_witness),indent=2)+'\n')
run(M,'pooled')
run(N,'unpooled')
