"""Discover first ambiguous mod-two descriptions, then ask their probes to separate the shell.
No target cross size or dimension in either selection test.
"""
import sys,json
from pathlib import Path
from collections import Counter,defaultdict
from itertools import combinations
from random import Random
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'checkpoint17'))
from symmetry import scan,measure,build_data,raw_lattice,native,independent_w
from companion_balance import canon,cross_classes

def catalog(arr,labels,J):
    # Exact small-model catalog of shortest vectors and their two-term sums.
    # Group by residue, tracking distinct *lines* and actual lengths <=2m.
    m=int(arr[0]@J@arr[0]);groups=defaultdict(set)
    for p,l in zip(arr,labels):groups[(m,int(l))].add(tuple(p))
    for i,p in enumerate(arr):
        for sg in (-1,1):
            r=arr[i+1:]+sg*p
            ns=np.einsum('ij,ij->i',r@J,r)
            for j in np.flatnonzero(ns<=2*m):
                if ns[j]==0:continue
                gr=(int(ns[j]),int(labels[i]^labels[i+1+j]))
                groups[gr].add(canon(r[j]))
    hit={key:f for key,f in groups.items() if len(f)>1}
    assert hit and min(k[0] for k in hit)==2*m and max(k[0] for k in hit)==2*m
    return {w:f for (norm,w),f in hit.items()},Counter(k[0] for k in groups)

def recover(h,arr,J,label,lookup):
    # Enumerate every shortest decomposition of the colliding sum h.
    s=int(h@J@h);m=int(arr[0]@J@arr[0]);assert s==2*m
    dots=arr@J@h
    inds=np.flatnonzero(2*np.abs(dots)==s)
    lines={canon(h)}
    for i in inds:
        p=arr[i] if dots[i]>0 else -arr[i];q=h-p
        assert canon(q) in lookup
        lines.add(canon(p-q))
    F=np.array(sorted(lines),np.int64)
    w=label(h)
    assert len(F)>=2 and np.array_equal(F@J@F.T,s*np.eye(len(F),dtype=np.int64))
    assert all(label(f)==w for f in F)
    return w,F

def signature(arr,F,J):
    k=len(F);P=arr@J@F.T
    zero=int(np.count_nonzero(np.all(P==0,axis=1)))
    if k>=3:
        # Pair-sum/difference probe projectors span Sym(S). Equality of all
        # squared overlap values is equivalent to equality of P up to sign.
        first=np.argmax(P!=0,axis=1)
        sign=np.where(P[np.arange(len(P)),first]<0,-1,1)
        S=P*sign[:,None]
    else:
        # For k=2 the two half-sum projectors need not span Sym(S).
        S=np.column_stack(((P[:,0]+P[:,1])**2,(P[:,0]-P[:,1])**2))
    _,cnt=np.unique(S,axis=0,return_counts=True)
    return len(cnt),int(sum(int(c)*(int(c)-1)//2 for c in cnt)),int(max(cnt)),zero

def inspect(arr,labels,J,G,label,w,F):
    half={canon((a+sg*b)//2) for a,b in combinations(F,2) for sg in (-1,1)}
    assert len(half)==len(F)*(len(F)-1)
    B=independent_w(w,{label(x) for x in half})
    count=measure(labels,G,B)
    sols=scan(count)
    s=signature(arr,F,J)
    # Values: number of signatures, colliding unordered pairs, largest bucket,
    # zero projection count, and eligible positive plateau.
    return (len(F),len(B),*s,tuple(sorted({m for m,v,r in sols})))

def companions():
    for args in [(2,3,7),(3,3,4),(3,5,11),(4,3,5)]:
        arr,labels,G,J,den,m,label,det=native(*args)
        groups,hist=catalog(arr,labels,J)
        old=cross_classes(arr,J,label)
        assert groups==old
        types=Counter();lookup=set(map(tuple,arr))
        for w,Fr in sorted(groups.items()):
            h=np.array(min(Fr),np.int64)
            wr,F=recover(h,arr,J,label,lookup)
            assert w==wr and set(map(tuple,F))==Fr
            types[inspect(arr,labels,J,G,label,w,F)]+=1
        print('branch',args,'lines',len(arr),'real rank',len(G),
              'norm/residue catalog',dict(sorted(hist.items())),'first collision raw norm',2*m,'/',den,flush=True)
        for k,c in sorted(types.items()):print(k,':',c,flush=True)
def leech(greedy):
    C,V,*_=build_data(greedy)
    H,G,arr,labels,label=raw_lattice(C,V);n=len(G);J=np.eye(n,dtype=np.int64)
    rng=Random(1901);found=set();lookup=set(map(tuple,arr));records=[]
    for i in rng.sample(range(len(arr)),5):
        p=arr[i];m=int(p@p)
        # Every p+q, p-q is a pair of distinct representatives with equal
        # mod-two description. Pick the pair whose larger norm is least.
        v=arr@p
        score=2*m+2*np.abs(v);score[i]=np.iinfo(np.int64).max
        j=int(np.argmin(score));h=p+arr[j]
        assert score[j]==2*m and label(h)==label(p-arr[j])
        w,F=recover(h,arr,J,label,lookup)
        assert w not in found;found.add(w)
        row=inspect(arr,labels,J,G,label,w,F)
        assert row==(24,12,98280,0,1,0,(24,))
        print('seed',i,'chosen partner',j,'first collision norm',score[j],'/8','w',hex(w),'result',row,flush=True)
        records.append(dict(seed=p.tolist(),partner=arr[j].tolist(),w=hex(w),frame=F.tolist(),signature_summary=row))
    (Path(__file__).parent/('frames_greedy.json' if greedy else 'frames.json')).write_text(json.dumps(records,indent=2)+'\n')
if __name__=='__main__':
    if '--companions' in sys.argv:companions()
    else:leech('--greedy' in sys.argv)
