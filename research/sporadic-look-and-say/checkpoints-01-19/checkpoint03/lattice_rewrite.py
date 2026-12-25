"""SLS02: recover Leech minimal vectors from SLS01 seed, by differences.
All lattice coordinates integral, physical coordinates x/sqrt(8).
Python 3.10+ stdlib. No code/lattice tables as inputs.
"""
from difference_parity import select, generators, span
from itertools import combinations, product
from collections import Counter

def odd(i,c):
    return tuple((-3 if j==i else 1)*(-1 if c>>j&1 else 1) for j in range(24))
def diff(a,b): return tuple(x-y for x,y in zip(a,b))
def norm(v): return sum(x*x for x in v)
def bits(c): return [j for j in range(24) if c>>j&1]
def shape(v): return tuple(sorted(Counter(map(abs,v)).items()))
def in_lattice(v,C):
    m=v[0]%2
    return all(x%2==m for x in v) and sum(v)%8==4*m and sum((((x-m)//2)%2)<<j for j,x in enumerate(v)) in C

def build():
    seed=select(23)[0][0]; gs=generators(seed,23); C=span(gs)
    assert len(C)==4096 and min(c.bit_count() for c in C if c)==8
    assert all(c.bit_count()%4==0 for c in C)
    assert all((a&b).bit_count()%2==0 for a in gs for b in gs)
    O={odd(i,c) for i in range(24) for c in C}; assert len(O)==98304
    E2=set(); E8=set()
    for i,j in combinations(range(24),2):
        reps={}
        for c in C:
            reps[c&((1<<i)|(1<<j))]=c
            if len(reps)==4: break
        assert len(reps)==4
        for c in reps.values():
            v=diff(odd(i,c),odd(j,c)); E2.add(v); E2.add(tuple(-x for x in v))
    octads=[c for c in C if c.bit_count()==8]
    for b in octads:
        i=next(j for j in range(24) if not b>>j&1)
        reps={}
        for c in C:
            reps[c&b]=c
            if len(reps)==128: break
        assert len(reps)==128
        for c in reps.values(): E8.add(diff(odd(i,c),odd(i,c^b)))
    V=O|E2|E8
    assert len(E2)==1104 and len(E8)==97152 and len(V)==196560
    assert all(norm(v)==32 and in_lattice(v,C) for v in V)
    # Independent signed-shape enumeration for the even part.
    independent=set()
    for i,j in combinations(range(24),2):
        for a,b in product((-4,4),repeat=2):
            v=[0]*24; v[i]=a; v[j]=b; independent.add(tuple(v))
    for c in octads:
        ii=bits(c)
        for signs in product((-2,2),repeat=8):
            if sum(signs)%8: continue
            v=[0]*24
            for j,s in zip(ii,signs): v[j]=s
            independent.add(tuple(v))
    assert independent==E2|E8
    print('seed',bits(seed),'code words',len(C),'octads',len(octads),flush=True)
    print('odd seed family',len(O),'difference additions',len(E2),len(E8),'shell',len(V),flush=True)
    print('shell shapes',sorted(Counter(map(shape,V)).items()),flush=True)
    return C,V,O,E2,E8

def sextet(C):
    # Choose the first tetrad, and find all tetrads whose union with it is an octad.
    t=15
    T=[t]+[c^t for c in C if c.bit_count()==8 and c&t==t]
    T=sorted(T)
    assert len(T)==6 and sum(T)==(1<<24)-1 and all(not a&b for a,b in combinations(T,2))
    assert all(a|b in C for a,b in combinations(T,2))
    return [bits(t) for t in T]

def transform(v,T,flip=0,order=0):
    # Sign change on one tetrad plus a blockwise reflection H=J/2-I.
    w=list(v)
    if order==0:
        for i in T[flip]: w[i]=-w[i]
    for t in T:
        s=sum(w[i] for i in t)
        assert s%2==0
        for i in t: w[i]=s//2-w[i]
    if order==1:
        for i in T[flip]: w[i]=-w[i]
    return tuple(w)

def main():
    C,V,O,E2,E8=build(); T=sextet(C)
    print('derived sextet',T,flush=True)
    # Full exact permutation check on the shell, not merely a sample.
    cross=Counter()
    for v in V:
        w=transform(v,T)
        assert w in V and transform(w,T)==v
        cross[(shape(v),shape(w))]+=1
    print('sextet involution shape transitions',sorted(cross.items()),flush=True)
    assert any(a!=b for a,b in cross)
    print('all assertions passed',flush=True)
if __name__=='__main__':main()
