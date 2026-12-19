"""Composition collisions at equal count; exact integer certificates."""
from pathlib import Path
from itertools import combinations
from math import lcm,gcd
from functools import reduce
from collections import defaultdict,Counter
import sys,json
import numpy as np
from sympy import Matrix
R=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(R/'checkpoint20'),str(R/'checkpoint19')]
from geometry_collisions import native,catalog,independent_w,canon
from all_contexts import spans
from linear_context import projectors,rank_mod,full_rank

def pivots(A,p=101):
    A=A.copy()%p;inds=[];ids=np.arange(len(A))
    k=0
    for j in range(A.shape[1]):
        u=np.flatnonzero(A[k:,j])
        if not len(u):continue
        l=k+int(u[0]);A[[k,l]]=A[[l,k]];ids[[k,l]]=ids[[l,k]]
        A[k]=(A[k]*pow(int(A[k,j]),-1,p))%p
        A[k+1:]=(A[k+1:]-A[k+1:,j,None]*A[k])%p
        inds.append(int(ids[k]));k+=1
        if k==len(A):break
    return inds

def integer_basis(M):
    result=[]
    for u in Matrix(M.tolist()).nullspace():
        u=[int(x*lcm(*[int(y.q) for y in u])) for x in u]
        g=reduce(gcd,u,0);result.append([x//g for x in u])
    assert result
    # LLL gives short exact kernel vectors; do not claim minimality.
    B=Matrix(result)
    C=B.lll()
    return np.array(C.tolist(),dtype=np.int64)

def certify(arr,J,probes,groups,case):
    Q=projectors(arr);n=len(arr)
    select=pivots(Q);D=Q[select]
    assert len(select)==78
    M=(arr@J@probes.T)**2
    P=np.column_stack([np.ones(n,dtype=np.int64),M])
    r=full_rank(P)
    small=P[select].T
    null=integer_basis(small)
    assert np.all(null@P[select]==0)
    # All dependencies among independent geometric tensors are genuine
    # geometric differences. Try shorter witnesses from ternary search of
    # each LLL basis pair as well.
    candidates=list(null)
    for a,b in combinations(null,2):candidates.extend((a+b,a-b))
    z=min(candidates,key=lambda a:int(np.abs(a).sum()))
    assert z.sum()==0 and np.any(z@D!=0)
    i=np.flatnonzero(z>0);j=np.flatnonzero(z<0)
    A=z.clip(0)@D;B=(-z).clip(0)@D
    delta=(z@M[select]);assert not np.any(delta)
    witness=(arr@J@arr[select].T)**2@z
    k=int(np.flatnonzero(witness)[0]);assert witness[k]!=0
    # The witness uses equal multiplicities and matches even individually
    # identified probes, so every pooled multiset also agrees.
    zpos=[(int(select[x]),int(z[x])) for x in i]
    zneg=[(int(select[x]),int(-z[x])) for x in j]
    print(case,'rank(+mass)',r,'equal multiset size',int(z.clip(0).sum()),'supports',len(i),len(j),'distinguishing p',k,'difference',int(witness[k]),flush=True)
    return dict(rank=r,positive=zpos,negative=zneg,positive_vectors=[arr[t].tolist() for t,_ in zpos],negative_vectors=[arr[t].tolist() for t,_ in zneg],witness_index=k,witness_vector=arr[k].tolist(),witness_difference=int(witness[k]),delta_tensor=(A-B).tolist(),count=int(z.clip(0).sum()),groups=groups)

def run():
    arr,labels,G,J,den,m,label,det=native(4,3,5)
    cls,_=catalog(arr,labels,J);w=min(cls);F=np.array(sorted(cls[w]),np.int64)
    half={label((a+sg*b)//2) for a,b in combinations(F,2) for sg in (-1,1)}
    B=independent_w(w,half);V=set(spans(B))
    I=np.flatnonzero([int(x) in V for x in labels])
    keys=sorted(cls.keys()&V);U=[arr[I],*[np.array(sorted(cls[x]),np.int64) for x in keys]]
    result=certify(arr,J,np.concatenate(U),[hex(w),list(map(hex,B)),len(I),len(keys)],'all individual shortest and first collision probes')
    (Path(__file__).parent/'compound_witness.json').write_text(json.dumps(result,indent=2)+'\n')
    # All generated pair sums/differences, not just the lowest lengths.
    # Retain only compatible reversible labels; every label in maximal
    # totally singular context is reversible, and all others are excluded.
    C=defaultdict(set)
    for x,l in zip(arr,labels):
        if int(l) in V:C[(int(x@J@x),int(l))].add(canon(x))
    for i,p in enumerate(arr):
        js=np.flatnonzero([int(labels[i]^l) in V for l in labels[i:]])+i
        for sg in (-1,1):
            for j in js:
                x=p+sg*arr[j];norm=int(x@J@x)
                if norm:
                    l=int(labels[i]^labels[j])
                    assert l==label(x);C[(norm,l)].add(canon(x))
    print('native raw minimum',m,'denominator',den,'compatible pair sum groups (norm, residues, lines)',[(s,len([k for k in C if k[0]==s]),sum(len(v) for k,v in C.items() if k[0]==s)) for s in sorted({k[0] for k in C})],flush=True)
    pools=[];individual=[];one_label=defaultdict(lambda:np.zeros(78,dtype=np.int64))
    for s in sorted({k[0] for k in C}):
        for (_,l),F in sorted(C.items()):
            if _!=s:continue
            Q=projectors(np.array(sorted(F),np.int64));a=Q.sum(axis=0)
            pools.append(a);one_label[l]+=a;individual.extend(Q)
        print('through raw norm',s,'rank individual',full_rank(np.array(individual)),'pooled by norm and residue',full_rank(np.array(pools)),'pooled by residue only',full_rank(np.array(list(one_label.values()))),flush=True)
    # Repeat pair addition once more, using only those probes already in
    # the compatible context: sums of compatible labels stay compatible.
    base=np.unique(np.array([x for F in C.values() for x in F],np.int64),axis=0)
    print('base pair probe count',len(base),flush=True)
    # All sums of probes remain inside the lattice and reversible labels.
    # Compute a small incremental full-rank witness using new sums only.
    old=[x for x in individual];r0=len(pivots(np.array(old)))
    # A fixed ordering is used; every positive rank increase certified.
    new=[];r=r0
    for i,p in enumerate(base):
        A=base[i+1:]+p
        if not len(A):continue
        Q=projectors(A)
        src=np.array(old+new,dtype=np.int64)
        ids=pivots(np.concatenate([src,Q]))
        if len(ids)>r:
            for j in ids:
                if j>=len(src):
                    new.append(Q[j-len(src)])
                    print('extra compatible sum increases rank:',r+1,'norm',int(A[j-len(src)]@J@A[j-len(src)]),'label',hex(label(A[j-len(src)])),flush=True);r+=1
        if r==78:break
    print('rank after another compatible generation',r,flush=True)
if __name__=='__main__':run()
