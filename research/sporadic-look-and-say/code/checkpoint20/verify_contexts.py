"""Independent finite and double-counting checks on the enumeration certificate."""
import json
from pathlib import Path
from itertools import combinations
from all_contexts import contexts,spans,ROOT,hyperbolic
from geometry_collisions import native
import numpy as np
def small(h):
    N=1<<(2*h);m=(1<<h)-1
    good=[x for x in range(1,N) if ((x&m)&(x>>h)).bit_count()%2==0]
    def b(x,y):return (((x&m)&(y>>h)).bit_count()+((y&m)&(x>>h)).bit_count())%2
    brute=set()
    for B in combinations(good,h):
        if any(b(x,y) for x,y in combinations(B,2)):continue
        F=frozenset(spans(B))
        if len(F)==1<<h:brute.add(F)
    gen=[frozenset(spans(B)) for _,B in contexts(h)]
    assert len(gen)==len(set(gen)) and set(gen)==brute
    print('small independent brute rank',2*h,'contexts',len(gen),flush=True)
for h in (1,2,3):small(h)
d=json.loads((Path(__file__).parent/'all_contexts.json').read_text())
rows=d['rows'];h=6
def number(h):
    n=2
    for i in range(1,h):n*=1+(1<<i)
    return n
assert sum(r['count'] for r in rows)==number(h)
arr,labels,G,J,den,m,label,det=native(4,3,5)
assert sum(r['count']*r['probes'] for r in rows)==len(arr)*number(h-1)
L=(labels[:,None]>>np.arange(12))%2;P=(L@G@L.T)%2
pairs=int(np.count_nonzero(np.triu(P==0,k=1)))
assert sum(r['count']*r['probes']*(r['probes']-1)//2 for r in rows)==pairs*number(h-2)
assert sum(r['count'] for r in rows if r['plateau'])==46170
assert max(r['signatures'] for r in rows)==357 and all(r['signatures']<len(arr) for r in rows)
print('independent line-incidence count',len(arr)*number(h-1),'commuting pair-incidence count',pairs*number(h-2),flush=True)
# Independent exact verification of one representative of each stratum: use actual Gram
# parity and directly compare full profiles (not the compressed sorting routine).
for r in rows:
    B=[int(x,16) for x in r['witness']]
    Z=(np.array(B,dtype=np.int64)[:,None]>>np.arange(12))&1
    assert not np.any((Z@G@Z.T)%2)
    assert all(int(x)%4==0 for x in np.einsum('ij,ij->i',Z@G,Z))
    vals=(L@G@Z.T)%2;P=arr[~np.any(vals,axis=1)]
    assert len(P)==r['probes']
    sig=(arr@J@P.T)**2
    u,c=np.unique(sig,axis=0,return_counts=True)
    assert len(c)==r['signatures'] and int(c@(c-1)//2)==r['collisions']
print('all stratum witnesses checked using full squared overlap profiles',flush=True)
