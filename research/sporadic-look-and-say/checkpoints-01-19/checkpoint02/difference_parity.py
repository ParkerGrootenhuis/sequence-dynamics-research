"""SLS01: exact cyclic difference-parity selection and XOR reproduction.
Python 3.10+, standard library only. No Golay or group data used as input.
"""
from itertools import combinations
from collections import Counter
from math import comb


def rotate(x, k, p):
    return ((x << k) | (x >> (p-k))) & ((1 << p)-1)


def describe(x,p):
    return tuple((x & rotate(x,k,p)).bit_count() for k in range(p))


def accepted(x,p):
    return x.bit_count()%2==1 and all((x & rotate(x,k,p)).bit_count()%2 for k in range(1,(p+1)//2))


def select(p):
    counts=[]
    for w in range(1,p+1,2):
        # Each nonzero difference needs at least one ordered pair.
        if w*(w-1)<p-1:
            counts.append((w,0,'pair-count bound'))
            continue
        hits=[]
        for coords in combinations(range(p),w):
            x=sum(1<<i for i in coords)
            if accepted(x,p): hits.append(x)
        counts.append((w,len(hits),f'{comb(p,w)} candidates'))
        if hits: return hits,counts
    raise AssertionError('full set must pass for odd p')


def generators(x,p):
    return {rotate(x,k,p)|(1<<p) for k in range(p)}


def span(gs):
    C={0}
    for g in gs: C |= {c^g for c in C}
    return frozenset(C)


def reproduction(gs):
    F=set(gs)|{0}
    sizes=[len(F)]
    while True:
        G=F|{x^y for x,y in combinations(F,2)}
        if G==F: return frozenset(F),sizes
        F=G; sizes.append(len(F))


def verify_steiner(C,p):
    blocks=[c for c in C if c.bit_count()==8]
    coverage=Counter()
    for b in blocks:
        coords=[i for i in range(p+1) if b>>i&1]
        coverage.update(combinations(coords,5))
    assert len(coverage)==comb(p+1,5) and set(coverage.values())=={1}
    return len(blocks),len(coverage)


def main():
    for p in (3,5,7,11,13,17,19,23):
        hits,counts=select(p)
        x=hits[0]; C=span(generators(x,p))
        print('p',p,'selection',counts,'seed',tuple(i for i in range(p) if x>>i&1), 'size',len(C),'weights',sorted(Counter(c.bit_count() for c in C).items()),flush=True)
    p=23
    x=hits[0]; print('description',describe(x,p))
    # Check all accepted minimal seeds; group them by exact generated code.
    classes=Counter(span(generators(s,p)) for s in hits)
    print('distinct codes',len(classes),'seed multiplicities',sorted(classes.values()))
    assert len(classes)==2 and sorted(classes.values())==[253,253]
    C1,C2=classes
    print('intersection size',len(C1&C2))
    assert C1&C2=={0,(1<<24)-1}
    reflect=lambda x: (x&(1<<p))|sum(((x>>i)&1)<<((-i)%p) for i in range(p))
    assert frozenset(map(reflect,C1))==C2
    expected={0:1,8:759,12:2576,16:759,24:1}
    for C in classes:
        assert Counter(c.bit_count() for c in C)==expected
        print('Steiner certificate: blocks, pentads',verify_steiner(C,p))
    gs=generators(x,p)
    assert all((a&b).bit_count()%2==0 for a in gs for b in gs)
    C,sizes=reproduction(gs)
    assert C==span(gs)
    print('XOR generations',sizes)
    assert len(C)==4096
    print('All assertions passed.')

if __name__=='__main__':main()
