"""Python 3.10+, standard library. Words below act from right to left."""
import json
from pathlib import Path
from itertools import combinations
D=Path(__file__).resolve().parent
data=json.loads((D/'presentation.json').read_text())
V=set(range(data['vertices']))
def edge(u,v):return tuple(sorted((u,v)))
E=set(map(tuple,data['edges']))
N={v:{u for u in V if edge(u,v) in E} for v in V}
def rings(r):
    def walk(t):
        if len(t)==12:
            if t[-1] in N[r] and t[1]<t[-1]: yield t
            return
        for u in sorted(N[t[-1]]-set(t)):
            if N[u].intersection(t[:-1])==({r} if len(t)==11 else set()):
                yield from walk(t+[u])
    yield from walk([r])
def perm(word):
    z=list(range(12))
    for x in word:
        y=(x+1)%12
        z[x],z[y]=z[y],z[x]
    return z
def inverse(w):return w[::-1]
def move(w,j=0):
    z=perm(w)
    return edge(z[j],z[(j+1)%12])
def history(w):
    return [move(w[k:]) for k in range(len(w),-1,-1)]
# Discover a pair by moving one end of the initial swap halfway around
# the circle, then finding another moving history to the same state.
def paths(w):
    if len(w)==6:
        yield w
        return
    for i in range(12):
        t=[i]+w
        if move(t) not in history(w):yield from paths(t)
P=list(range(6,0,-1))
Q=next(w for w in paths([]) if move(w)==move(P) and perm(w)!=perm(P))
G=inverse(Q)+P
print(P,Q,perm(G))
assert move(G)==(0,1) and perm(G)!=perm([])
assert len(set(history(P)))==len(set(history(Q)))==7
shifts={}
for j in range(2,11):
    a,b=move(G,j)
    if b==a+1 and 2<=a<=10 and abs(a-j)==1:
        h=inverse(Q+[j])+P+[j]
        assert perm(G+inverse(h))==perm([a,j])
        shifts[edge(a,j)]=j
assert len(shifts)==8
def connected(S,F):
    seen={min(S)}
    while True:
        t=seen|{x for e in F if seen.intersection(e) for x in e}
        if t==seen:return t==S
        seen=t
# Match the published coordinate convention by propagating the seed.
coords=dict(enumerate([0,13,1,21,5,17,14,2,20,7,19,16,11,18,4,23]))
def incident(x,y):return (x//13!=y//13 and (x+y)%13 in (0,1,3,9))
for v in range(16,26):
    choices=[x for x in V-set(coords.values()) if all(incident(x,y)==(i in N[v]) for i,y in coords.items())]
    assert len(choices)==1
    coords[v]=choices[0]
assert all(incident(coords[i],coords[j])==(j in N[i]) for i,j in combinations(V,2))
lookup={x:i for i,x in coords.items()}
def transport(r):
    # Send the last tip of the third arm (line 10) to r.
    y=coords[r]
    k=10-y%13
    def f(x):
        side=x//13
        return lookup[13*(side^(y<13))+(x+(1-2*side)*k)%13]
    m=[f(coords[i]) for i in range(26)]
    assert m[15]==r and len(set(m))==26 and {edge(m[i],m[j]) for i,j in E}==E
    return m
out=dict(p=P,q=Q,p_states=history(P),q_states=history(Q),loop=perm(G),coordinates=coords,roots={})
for r in sorted(V):
    S=V-N[r]-{r}
    F={e for e in E if set(e)<=S}
    assert len(S)==21 and len(F)==36 and connected(S,F)
    C=list(rings(r))
    assert len(C)==216 and {frozenset(c) for c in C}=={frozenset(c) for c in data['cycles'] if r in c}
    witnesses={}
    for c in C:
        for (a,b),j in shifts.items():
            witnesses.setdefault(edge(c[a],c[b]),[c,j])
    assert set(witnesses)==F
    m=transport(r)
    T=[m[i] for i in [0,1,2,3,4,6,7,8,9,11,12,13]]
    tree=sorted(e for e in F if set(e)<=set(T))
    assert set(T)<=S and len(tree)==11 and connected(set(T),tree)
    out['roots'][r]=dict(generators=tree,tripod=T,map=m,ring_count=len(C),
        witnesses=[[list(e),*witnesses[e]] for e in sorted(F)])
print("26 roots, each with 216 rings, 36 witnessed edges, 11 selected generators")
print("Root 0",out['roots'][0]['generators'])
(D/'certificate.json').write_text(json.dumps(out,indent=1)+'\n')
