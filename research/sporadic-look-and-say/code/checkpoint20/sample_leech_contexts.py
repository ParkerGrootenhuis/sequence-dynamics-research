"""Bounded uniform sampling of maximal totally singular contexts in Leech.
Positive frame contexts are known separately; random sampling is a negative control.
"""
import math,sys,json
from pathlib import Path
from random import Random
from collections import Counter
from itertools import combinations
import numpy as np
from all_contexts import plateau
from join_order import hp_basis
from geometry_collisions import build_data,raw_lattice
from square_laws import insert

def gaussian(h,d):
    a=b=1
    for i in range(d):a*=2**(h-i)-1;b*=2**(d-i)-1
    assert a%b==0
    return a//b

def draw_context(h,rng):
    counts=[gaussian(h,d)*2**(d*(d-1)//2) for d in range(h+1)]
    j=rng.randrange(sum(counts));d=0
    while j>=counts[d]:j-=counts[d];d+=1
    p={}
    while len(p)<d:insert(p,rng.randrange(1,1<<h))
    piv=sorted(p);rows=[]
    for i in piv:
        r=p[i]
        for j in reversed(piv):
            if j!=i and r>>j&1:r^=p[j]
        rows.append(r)
    assert all((r>>piv[j])&1==(i==j) for i,r in enumerate(rows) for j in range(d))
    ann=[(1<<j)^sum((r>>j&1)<<i for r,i in zip(rows,piv)) for j in range(h) if j not in piv]
    x=[0]*d
    for i,j in combinations(range(d),2):
        if rng.randrange(2):x[i]|=1<<piv[j];x[j]|=1<<piv[i]
    B=tuple(ann+[a|(b<<h) for a,b in zip(x,rows)])
    mask=(1<<h)-1
    assert all(((a&mask)&(a>>h)).bit_count()%2==0 for a in B)
    assert all((((a&mask)&(b>>h)).bit_count()+((b&mask)&(a>>h)).bit_count())%2==0 for a,b in combinations(B,2))
    return d,B,sum(counts)
def run(greedy):
    C,V,*_=build_data(greedy);H,G,arr,labels,label=raw_lattice(C,V)
    X,Y,co=hp_basis(G);h=len(X);mask=(1<<h)-1
    L=co(labels);dual=(L>>h)|((L&mask)<<h)
    par=np.array([i.bit_count()%2 for i in range(1<<h)],np.int64)
    rng=Random(2002+greedy);rows=[];hist=Counter()
    for k in range(24):
        d,B,tot=draw_context(h,rng)
        chars=np.zeros(len(arr),np.int64)
        for j,b in enumerate(B):
            v=dual&b;chars|=(par[v&mask]^par[v>>h])<<j
        cnt=np.bincount(chars,minlength=1<<h);pp=plateau(cnt)
        P=arr[np.flatnonzero(chars==0)]
        S=(arr@P.T)**2
        if len(P):
            order=np.lexsort(S.T)
            starts=np.r_[0,np.flatnonzero(np.any(S[order[1:]]!=S[order[:-1]],axis=1))+1,len(S)]
            c=np.diff(starts);sep=len(c);coll=int(c@(c-1)//2)
        else:sep=1;coll=len(arr)*(len(arr)-1)//2
        rec=dict(d=d,basis=[hex(x) for x in B],probes=len(P),plateau=pp,signatures=sep,collisions=coll)
        rows.append(rec);hist[(bool(pp),sep==len(arr))]+=1
        print('sample',k,'projection rank',d,'probes',len(P),'plateau',pp,'signatures',sep,'collisions',coll,flush=True)
    print('uniform sample of',len(rows),'from',tot,'contexts; (plateau,complete separation)',hist,flush=True)
    print('expected total',2*math.prod(1+2**i for i in range(1,h)),flush=True)
    assert tot==2*math.prod(1+2**i for i in range(1,h))
    (Path(__file__).parent/('sample_leech_greedy.json' if greedy else 'sample_leech.json')).write_text(json.dumps(dict(X=X,Y=Y,total=tot,samples=rows),indent=2)+'\n')
if __name__=='__main__':run('--greedy' in sys.argv)
