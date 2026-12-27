#!/usr/bin/env python3
"""CHAINS_OF_WAITS.md, Lemma 18, for all cases.   [Finite]      python3 end_blocks.py SMAX

Lists every block of S + 1 frozen runs that can stand right before a run (place 0) which makes a wait step, and asks whether the
same block can be followed by one or two more frozen runs.  Of the wait step only this is used: a run is inserted behind place 0,
the length at place 0 stays, and the length at place 1 is 1.  So blocks are listed that may not occur, but none is left out.
"""
import sys
from itertools import product

def frozen(v,k,i,S): x,y=k[i+S],k[i+S+1]; return k[i]==1+(x==v[i])+(y==v[i]) and y in (v[i],v[i+1])
def blocks_before_wait(S):
    out=set(); n=0
    for v0,v1 in product((1,2,3),repeat=2):
        if v0==v1: continue
        for ks in product((1,2,3),repeat=S+2):          # k_0..k_{S+1}
            if ks[1]!=1 or ks[S+1] in (v0,v1) or ks[0]!=1+(ks[S]==v0): continue
            st=[({0:v0,1:v1},dict(enumerate(ks)))]
            for i in range(-1,-S-2,-1):
                nx=[]
                for v,k in st:
                    for d in (1,2,3):
                        if d==v[i+1]: continue
                        l=1+(k[i+S]==d)+(k[i+S+1]==d)
                        if k[i+S+1] in (d,v[i+1]): nx.append(({**v,i:d},{**k,i:l}))
                st=nx
            for v,k in st: n+=1; out.add(tuple((v[i],k[i]) for i in range(-S-1,0)))
    return out,n
def extend(b,S,m):
    """can the block be followed by m more runs so that all S+1+m are frozen, for some lengths further on?"""
    v={i:x[0] for i,x in enumerate(b)}; k={i:x[1] for i,x in enumerate(b)}; N=S+1+m
    def go(p,v,k): # place p gets digit (if <=N) and length; test run p-S-1
        if p-S-1>=0:
            i=p-S-1
            if i>=N: return True
        for d in ((1,2,3) if p>=S+1 else (v[p],)):
            if p>=1 and p in range(S+1,p+1) and v[p-1]==d: continue
            for l in ((1,2,3) if p>=S+1 else (k[p],)):
                v2={**v,p:d};k2={**k,p:l}; i=p-S-1
                if i>=0 and i<N and not frozen(v2,k2,i,S): continue
                if go(p+1,v2,k2): return True
        return False
    return go(S+1,v,k)
for S in range(1,int(sys.argv[1])+1):
    b,n=blocks_before_wait(S); print(f"S={S}: {n} cases, {len(b)} different blocks; can be followed by 1 more frozen run: {sum(extend(x,S,1) for x in b)}, by 2 more: {sum(extend(x,S,2) for x in b)}",flush=True)
