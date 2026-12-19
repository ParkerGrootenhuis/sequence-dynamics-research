"""Allow compatible probe sums at multiple lengths; pool per (length,label).
All tested generations are finite and norm-truncated after the first.
"""
from pathlib import Path
from itertools import combinations
from collections import defaultdict,Counter
import sys,json
import numpy as np
R=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(R/'checkpoint20'),str(R/'checkpoint19')]
from geometry_collisions import native,catalog,independent_w,canon
from all_contexts import spans
from linear_context import projectors,rank_mod,full_rank
arr,labels,G,J,den,m,label,det=native(4,3,5)
cls,_=catalog(arr,labels,J);w=min(cls);F=np.array(sorted(cls[w]),np.int64)
half={label((a+sg*b)//2) for a,b in combinations(F,2) for sg in (-1,1)}
B=independent_w(w,half);V=set(spans(B))
# Generate the first round from full original shell then restrict.
C=defaultdict(set)
for x,l in zip(arr,labels):
    if int(l) in V:C[(int(x@J@x),int(l))].add(canon(x))
for i,p in enumerate(arr):
    js=np.flatnonzero([int(labels[i]^l) in V for l in labels[i:]])+i
    for sg in (-1,1):
        for j in js:
            x=p+sg*arr[j];norm=int(x@J@x)
            if norm:
                l=int(labels[i]^labels[j]);C[(norm,l)].add(canon(x))
witness=json.loads((Path(__file__).parent/'triple_pooled.json').read_text())
A0,B0=np.array(witness['indices'])
def summarize(C,k):
    pools=[];collision_counts=Counter();one=defaultdict(lambda:np.zeros(78,np.int64))
    for s in sorted({t[0] for t in C}):
        count=0;nc=0
        for (t,l),F in sorted(C.items()):
            if t!=s:continue
            vv=np.array(sorted(F),np.int64)
            P=projectors(vv).sum(axis=0)
            aa=((vv@J@arr[A0].T)**2).sum(axis=1);bb=((vv@J@arr[B0].T)**2).sum(axis=1)
            if aa.sum()!=bb.sum():collision_counts[s,'sum']+=1
            if not np.array_equal(np.sort(aa),np.sort(bb)):collision_counts[s,'multiset']+=1
            pools.append(P);one[l]+=P;count+=len(F);nc+=1
        print('round',k,'through norm',s,'groups at norm',nc,'vectors at norm',count,'graded rank',full_rank(np.array(pools)),'one label rank',full_rank(np.array(list(one.values()))),flush=True)
    print('triple witness differing pooled (norm,type) group counts',dict(sorted(collision_counts.items())),flush=True)
summarize(C,1)
# Only sums of already compatible vectors, up to cutoff; all canonicalized
# and pooled without exposing individual reps. The cutoff is a scope limit.
for k,cut in [(2,64),(3,48)]:
    A=np.array(sorted({x for F in C.values() for x in F}),np.int64)
    # third round can be large; do not run at all unless under cap.
    if len(A)>12000:
        print('third round skipped; base size',len(A),'exceeds computational cap',flush=True);break
    L=np.array([label(x) for x in A],np.int64)
    assert all(int(x) in V for x in L)
    for i,p in enumerate(A):
        for sg in (-1,1):
            X=p+sg*A[i:]
            norms=np.einsum('ij,ij->i',X@J,X)
            ix=np.flatnonzero((norms>0)&(norms<=cut))
            X=X[ix];nr=norms[ix];ls=L[i]^L[i+ix]
            # canonical antipodal sign
            first=X[np.arange(len(X)),np.argmax(X!=0,axis=1)]
            X=X*np.where(first<0,-1,1)[:,None]
            for x,s,l in zip(X,nr,ls):C[(int(s),int(l))].add(tuple(map(int,x)))
    print('generation',k,'cutoff',cut,'input',len(A),'total',sum(map(len,C.values())),flush=True)
    summarize(C,k)
    if k==2:break
