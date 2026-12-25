"""Search for small norm-selected difference seeds; exact closure certificates."""
import random, time
from collections import Counter
import numpy as np
from lattice_rewrite import build, odd, bits
from difference_parity import select, generators
from extraspecial import construct
MASK=(1<<24)-1

def independent_octads():
    octads=sorted(generators(select(23)[0][0],23))
    selected=[]; S={0}
    for b in octads:
        if b not in S:
            selected.append(b); S|={c^b for c in S}
    assert len(selected)==12
    return selected

def close(seeds, target, cap=5000, witness=False):
    """All new vs existing pairs, until target covered, stable or cap reached.
    Both directed differences enumerated. For large runs cap is only a search cutoff.
    """
    seen={tuple(map(int,v)):0 for v in seeds}
    arr=np.asarray(list(seen),dtype=np.int16)
    if len(arr)==0:return seen,[],False
    deriv=[]; start=0; depth=0
    while start<len(arr):
        if target.issubset(seen):return seen,deriv,True
        if len(arr)>=cap:return seen,deriv,False
        depth+=1; n=len(arr); fresh={}
        for lo in range(start,n,128):
            dots=arr[lo:min(n,lo+128)]@arr.T
            ii,jj=np.where(dots==16)
            for i,j in zip(ii+lo,jj):
                if i==j:continue
                u=tuple(map(int,arr[i]));v=tuple(map(int,arr[j]))
                a=tuple(x-y for x,y in zip(u,v));b=tuple(-x for x in a)
                if a not in seen and a not in fresh:fresh[a]=(u,v)
                if b not in seen and b not in fresh:fresh[b]=(v,u)
        if not fresh:return seen,deriv,False
        for v,(u,w) in fresh.items():
            assert sum(x*x for x in v)==32
            seen[v]=1+max(seen[u],seen[w])
            if witness:deriv.append((v,u,w))
        arr=np.vstack((arr,np.asarray(list(fresh),dtype=np.int16)))
        start=n
    return seen,deriv,target.issubset(seen)

def main():
    C,V,*_=build()
    octads=independent_octads(); chosen={b:next(i for i in range(24) if not b>>i&1) for b in octads}
    target=set([odd(i,0) for i in range(24)]+[odd(i,b) for b,i in chosen.items()]+[odd(bits(octads[0])[0],octads[0])])
    pop=sorted(V); rng=random.Random(20261217)
    best=0; trials=0
    # Try exact 24-vertex seeds: one odd element for each independent codeword,
    # plus 12 additional odd zero-codeword directions, randomized distinguished positions.
    # More structured than a fully random shell subset but no full frame in the seed.
    for t in range(2000):
        # Interlocking codeword supports: initial cluster and one vector on each basis octad.
        coords=rng.sample(range(24),12)
        s=[odd(i,0) for i in coords]
        for b in octads:
            i=rng.choice(range(24)) if t%3==0 else rng.choice([i for i in coords if not b>>i&1] if t%3==1 else coords)
            s.append(odd(i,b))
        assert len(set(s))==24
        seen,_,success=close(s,target,cap=3000)
        trials+=1
        if len(seen)>best:
            best=len(seen);print('trial',t,'closure size',best,'target',len(target&seen.keys()),'depth',max(seen.values()),flush=True)
            import json
            with open('candidate_seed.json','w') as f:json.dump(s,f)
        if success or best>=3000:break
    print('trials',trials,'best closure reached',best,flush=True)
if __name__=='__main__':main()
