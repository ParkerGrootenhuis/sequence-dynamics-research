"""A deliberate falsification test: allow same-context first-collision vector probes.
These are not shortest lines but are directly generated from shortest pair collisions.
"""
from collections import Counter
from itertools import combinations
import numpy as np
from all_contexts import contexts,hyperbolic,spans,plateau,separation
from geometry_collisions import native,catalog,independent_w

def run():
    arr,labels,G,J,den,m,label,det=native(4,3,5)
    X,Y,coords,inv=hyperbolic(G);h=len(X)
    classes,_=catalog(arr,labels,J)
    D={int(coords[w]):np.array(sorted(F),np.int64) for w,F in classes.items()}
    L=coords[labels];mask=(1<<h)-1
    first=set()
    for w,Fr in classes.items():
        F=np.array(sorted(Fr),np.int64)
        hs={label((a+sg*b)//2) for a,b in combinations(F,2) for sg in (-1,1)}
        first.add(tuple(sorted(spans([int(coords[x]) for x in independent_w(w,hs)]))))
    # First-collision contexts: compare the original probe set and all
    # first-collision-vector probes whose residue lies in the subspace.
    hist=Counter();example=None
    for key in sorted(first):
        s=set(key);probe=arr[[int(x) in s for x in L]]
        extras=np.concatenate([D[x] for x in key if x in D],axis=0)
        assert len(probe)==30
        A=np.concatenate((probe,extras))
        M=(arr@J@A.T)**2
        U,c=np.unique(M,axis=0,return_counts=True)
        row=(len(probe),len(extras),int(len(c)),int(c@(c-1)//2));hist[row]+=1
        if len(c)==len(arr) and example is None:example=key
    print('all original K12 collision contexts, (shortest probes, longer probes, signatures, colliding pairs)',hist,flush=True)
    print('first successful context with mixed lengths',example,flush=True)
if __name__=='__main__':run()
