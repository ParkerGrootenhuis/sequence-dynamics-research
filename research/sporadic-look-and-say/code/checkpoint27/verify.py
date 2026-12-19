"""Independent arithmetic and output tests. Standard library only."""
import json,math,random
from pathlib import Path
from itertools import combinations
import recipes as r
D=Path(__file__).resolve().parent
E={(0,1),(0,3),(0,5),(1,2),(3,4),(5,6)}
def reflect(x,i):
    a=list(x)
    a[i]=sum(x[j] for j in range(len(x)) if (min(i,j),max(i,j)) in E)-x[i]
    return tuple(a)
def unit(i,n):return tuple(int(i==j) for j in range(n))
def orbit(v):
    reached={v};todo=[v]
    while todo:
        x=todo.pop()
        for i in range(6):
            y=reflect(x,i)
            if y not in reached:todo.append(y);reached.add(y)
    return sorted(reached)
def det(a):
    if not a:return 1
    return sum((-1)**i*v*det([x[:i]+x[i+1:] for x in a[1:]]) for i,v in enumerate(a[0]) if v)
def pairing(x):
    return tuple(a-reflect(x,i)[i] for i,a in enumerate(x))
C=[pairing(unit(i,6)) for i in range(6)]
assert det(C)==3
roots=orbit(unit(0,6))
assert len(roots)==len({tuple(t%3 for t in x) for x in roots})==72
positive=[x for x in roots if min(x)>=0]
sums=list(map(sum,zip(*positive)))
assert len(positive)==36 and sums==[42,30,16,30,16,22]
print('positive-root sums',sums,'translation lower bound',3*min(sums))
delta=(3,2,1,2,1,2,1)
def shear(w):
    f=[]
    for j in range(7):
        e=unit(j,7);x=e
        for i in reversed(w):x=reflect(x,i)
        z=tuple(t-u for t,u in zip(x,e))
        assert z==tuple(z[-1]*d for d in delta)
        f.append(z[-1])
    return tuple(f)
def certify(w,v):
    f=shear(w)
    assert f[:6]==pairing(v) and all(t%3==0 for t in f)
    O=orbit(v)
    assert all(t%3==0 for x in O for t in pairing(x))
    # Every sampled determinant is a multiple of the index. Equality with the
    # lower bound proves it. The fixed seed only affects effort.
    rng=random.Random(27);g=0
    for _ in range(1000):
        g=math.gcd(g,det(rng.sample(O,6)))
        if g==243:break
    assert g==243
    print('length, shift, orbit size, index',len(w),f,len(O),g)
    return f
old=list(map(int,'012034056'))*10
new=list(map(int,'210534031056'))*4
certify(old,(9,7,2,5,1,3))
v=(6,5,4,4,2,3)
certify(new,v)
assert reflect(v,0)==v
for arms in [(4,4,3),(4,4,4),(5,5,5)]:
    m=arms[0]
    labels=[1,2,3,m+2,m+3,2*m+2,2*m+3]
    for fun,w in [(r.classic,old),(r.short,new)]:
        n,rel,gen=fun(arms)
        assert [labels[i] for i in w]==list(rel[-1])
        assert len(rel)==n*(n+1)//2+1 and len(gen)==n-1
    for i,w in enumerate(r.counters(arms)[1][-6:]):
        assert shear([labels.index(j) for j in w])[:6]==tuple(3*x for x in unit(i,6))
for fun in (r.classic,r.short):
    data=json.loads((D/(fun.__name__+'_direct.json')).read_text())
    assert data['rank']==11 and len(data['relators'])==67
    def reduce_word(w):
        stack=[]
        for i in w:
            if stack and stack[-1]==i:stack.pop()
            else:stack.append(i)
        return stack
    def expand(w):
        return reduce_word([x for i in w for x in ((i+1,1) if i>0 else (1,1-i))])
    for before,after in zip(fun((4,4,3))[1][12:],data['relators'],strict=True):
        assert expand(after)==reduce_word(before)
    print(fun.__name__,'direct verified',sum(map(len,data['relators'])))
assert r.grow(6) is None
n,e=r.grow(5)
assert n==26 and len(e)==52
for n,rel,gen in (r.plane(),r.bounded(6)):
    e={tuple(w[:2]) for w in rel[n:] if len(w)==6}
    rings=set()
    for w in rel[n+n*(n-1)//2:]:
        c=w[:12]
        assert len(set(c))==12 and w[12:]==c[9::-1]
        assert {p for p in e if set(p)<=set(c)}=={tuple(sorted((c[i-1],c[i]))) for i in range(12)}
        rings.add(frozenset(c))
    assert len(rings)==468 and len(gen)==36
    assert set(gen)=={(a,b) for a,b in e if a!=1 and (1,a) not in e and (1,b) not in e}
print('both graph constructions passed')
