"""Use the full multiset of squared overlaps within each ambiguous residue.
Avoid assigning separate sign labels to its indistinguishable representatives.
"""
from collections import Counter
from itertools import combinations
import numpy as np
from all_contexts import contexts,hyperbolic,spans,plateau
from geometry_collisions import native,catalog,independent_w

def run():
    arr,labels,G,J,den,m,label,det=native(4,3,5)
    X,Y,coords,inv=hyperbolic(G);h=len(X);mask=(1<<h)-1
    classes,_=catalog(arr,labels,J)
    keys=sorted(classes)
    D={int(coords[w]):np.array(sorted(F),np.int64) for w,F in classes.items()}
    L=coords[labels]
    first=set()
    for w,Fr in classes.items():
        F=np.array(sorted(Fr),np.int64)
        hs={label((a+sg*b)//2) for a,b in combinations(F,2) for sg in (-1,1)}
        first.add(tuple(sorted(spans([int(coords[x]) for x in independent_w(w,hs)]))))
    # Every ambiguous first-collision residue, use the strongest possible
    # invariant of independent permutation of its representatives: a sorted multiset.
    mults={k:np.sort((arr@J@F.T)**2,axis=1) for k,F in D.items()}
    sums={k:v.sum(axis=1,keepdims=True) for k,v in mults.items()}
    short=(arr@J@arr.T)**2
    hist=Counter()
    for key in sorted(first):
        s=set(key);I=np.flatnonzero([int(x) in s for x in L])
        M=[short[:,I]]+[mults[x] for x in key if x in D]
        a=np.concatenate(M,axis=1)
        _,cnt=np.unique(a,axis=0,return_counts=True)
        s1=len(cnt);c1=int(cnt@(cnt-1)//2)
        b=np.concatenate([short[:,I]]+[sums[x] for x in key if x in sums],axis=1)
        _,cnt=np.unique(b,axis=0,return_counts=True)
        hist[(s1,c1,len(cnt),int(cnt@(cnt-1)//2))]+=1
    print('original collision contexts pooled test (multiset signatures, pairs, sum signatures, pairs)',hist,flush=True)
    # Test all plateau-eligible maximal contexts with a refined maximum-discrimination
    # signature, only for ambiguous pairs left by the shortest probes.
    par=np.array([i.bit_count()%2 for i in range(1<<(2*h))],np.uint8)
    dual=(L>>h)|((L&mask)<<h)
    pair=par[np.arange(1<<(2*h),dtype=np.int64)[:,None]&dual[None,:]]
    hist=Counter();examples=[]
    for d,B in contexts(h):
        chars=np.zeros(len(L),np.uint8)
        for i,b in enumerate(B):chars|=pair[b]<<i
        cnt=np.bincount(chars,minlength=1<<h)
        p=plateau(cnt)
        if not p:continue
        I=np.flatnonzero(chars==0);key=spans(B)
        # sort per-residue profiles. Only compute signatures using existing
        # shortest profiles and all available ambiguous residue summaries.
        A=np.concatenate([short[:,I]]+[mults[x] for x in key if x in D],axis=1)
        if A.shape[1]:
            j=np.lexsort(A.T)
            sep=1+int(np.count_nonzero(np.any(A[j[1:]]!=A[j[:-1]],axis=1)))
        else:sep=1
        hist[(len(I),len([x for x in key if x in D]),sep)]+=1
        if sep==len(arr) and len(examples)<5:examples.append((p,B))
    print('all plateau-eligible contexts (shortest probes, longer residue count, pooled signatures)',hist,flush=True)
    print('fully separating positive plateau pooled examples',examples,flush=True)
if __name__=='__main__':run()
