"""Read exact graph output. No decimal comparisons in any test."""
from itertools import groupby
from fractions import Fraction
def derivative(w):
    # Rotate a circular period to a run boundary.
    i=next((i for i in range(len(w)) if w[i]!=w[i-1]),None)
    if i is None:return None
    a=[len(list(g)) for _,g in groupby(w[i:]+w[:i])]
    return None if max(a)>2 else ''.join(map(str,a))
def survival(w):
    r=0
    while (w:=derivative(w)) is not None:r+=1
    return r
def match(w):
    # Longest subword of the repeated cycle avoiding triples.
    if derivative(w) is not None:return None
    best=0
    for i in range(len(w)):
        u=(w*4)[i:]
        best=max(best,next(j for j in range(2,len(u)) if u[j]==u[j-1]==u[j-2]))
    return best
D={}
for line in open('cycles.txt'):
    d,p,q,M,H,*loops=line.split()
    D[int(d)]=Fraction(int(p),int(q)),loops
assert list(D)==list(range(1,22))
for d,(b,C) in D.items():
    h=max(map(survival,C))
    for j in range(d+1,len(D)+1):
        assert (D[j][0]==b)==(j<=d+h)
    m=max(match(w) for w in C) if h==0 else None
    print(d,b,len(C),[len(w) for w in C],h,m, 'off>='+str(Fraction(1,m+1)) if m else '')

def smooth(w):
    # Interior runs persist in each derivative. A singleton at either end
    # might be incomplete, so remove it.
    while w:
        a=[len(list(g)) for _,g in groupby(w)]
        if max(a)>2:return False
        w=''.join(map(str,a[int(a[0]==1):len(a)-int(a[-1]==1)]))
    return True

def span(w):
    # Even alternating critical cycles cannot persist for five symbols.
    best=''
    for i in range(len(w)):
        u=(w*5)[i:]
        j=1
        while smooth(u[:j]):
            if j>len(best):best=u[:j]
            j+=1
            assert j<=len(u)
    return best
print('depth,word,span,minimum_off_cycle_fraction')
for d,(b,C) in D.items():
    v=max(map(span,C),key=len)
    print(d,v,len(v),Fraction(1,len(v)+1),sep=',')
print('largest two-level excess ratio',max(((D[d+2][0]-Fraction(1,2))/(D[d][0]-Fraction(1,2)),d) for d in range(1,20)))
