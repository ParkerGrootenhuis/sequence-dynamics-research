"""Shared, inspectable recipes. Labels start at zero internally.
Output = (ambient rank, relators, generators of desired subgroup or None for all).
Signed letters in exported words start at one. The benchmark counts reachable
functions plus the call, not this header, tests, or other recipes."""
from itertools import combinations
from math import gcd

def tree(arms):
    edges=set()
    i=0
    for length in arms:
        last=0
        for _ in range(length):
            i+=1
            edges.add((last,i))
            last=i
    return i+1,edges

def relations(n,edges):
    return [(i,i) for i in range(n)]+[(i,j)*(2+int((i,j) in edges)) for i,j in combinations(range(n),2)]

def export(n,rels,edges):
    def labels(w):
        return tuple(i+1 for i in w)
    return n,list(map(labels,rels)),list(map(labels,sorted(edges)))

def local(arms,block,repeat):
    a,b,c=arms
    d=[0,1,2,a+1,a+2,a+b+1,a+b+2]
    return [tuple(d[int(i)] for i in block)*repeat]

def tripod(arms,extra):
    n,e=tree(arms)
    return export(n,relations(n,e)+extra,e)

def classic(arms):
    return tripod(arms,local(arms,'012034056',10))

def short(arms):
    return tripod(arms,local(arms,'210534031056',4))

def marked(recipe):
    n,rels,gen=recipe((5,5,5))
    return n,rels,[w for w in gen if max(w)<=n-2]

def direct(recipe,arms):
    n,rels,_=recipe(arms)
    def rewrite(w):
        return tuple(i if k%2==0 else -i for k,i in enumerate(w) if i)
    return n-1,[rewrite([i-1 for i in w]) for w in rels[n:]],None

def plane():
    e={(i,j+13) for i in range(13) for j in range(13) if (i+j)%13 in (0,1,3,9)}
    return rings(26,e)

def rings(n,e):
    N=[set() for _ in range(n)]
    for i,j in e:
        N[i].add(j)
        N[j].add(i)
    def extend(p):
        for i in sorted(N[p[-1]]-set(p)):
            touch=N[i].intersection(p[:-1])
            if not touch:
                yield from extend(p+(i,))
            elif touch=={p[0]} and p[1]<i and min(p+(i,))==p[0]:
                yield p+(i,)
    cycles=[c for i in range(n) for c in extend((i,))]
    longest=max(map(len,cycles))
    extra=[c+c[-3::-1] for c in cycles if len(c)==longest]
    good=set(range(1,n))-N[0]
    return export(n,relations(n,e)+extra,{p for p in e if set(p)<=good})

def det(A):
    if not A:return 1
    return sum((-1)**i*x*det([r[:i]+r[i+1:] for r in A[1:]]) for i,x in enumerate(A[0]) if x)

def singular(n,e):
    for k in range(1,n+1):
        for t in combinations(range(n),k):
            A=[[2 if x==y else -int(tuple(sorted((x,y))) in e) for y in t] for x in t]
            if not det(A):return t,A

def counters(arms):
    t,A=singular(*tree(arms))
    m=len(t)
    I=range(m)
    H=[[(-1)**(i+j)*det([r[:j]+r[j+1:] for k,r in enumerate(A) if k!=i]) for j in I] for i in I]
    g=gcd(*(x for row in H for x in row))
    p=next(i for i in range(2,g+1) if g%i==0)
    d=[x//g for x in H[-1]]
    extra=[]
    for j in range(m-1):
        f=[p*int(i==j) for i in I]
        f[-1]=-p*d[j]
        X=[[int(a==b)+d[a]*f[b] for b in I] for a in I]
        w=[]
        while True:
            i=next((i for i in I if all(r[i]<=0 for r in X)),None)
            if i is None:break
            X=[[r[b]-r[i]*A[i][b] for b in I] for r in X]
            w.append(t[i])
        extra.append(tuple(reversed(w)))
    return tripod(arms,extra)

def embedded(recipe):
    n,rels,gen=recipe((4,4,4))
    return n,rels,[w for w in gen if max(w)<n]

def lines(N,k):
    def walk(p):
        if len(p)==k:
            if p[0]<p[-1]:yield p
        else:
            for i in sorted(N[p[-1]]-set(p)):
                if not N[i].intersection(p[:-1]):
                    yield from walk(p+[i])
    for i in range(len(N)):yield from walk([i])

def grow(m):
    n,e=tree((m,m,m))
    N=[set() for _ in range(n)]
    for i,j in e:
        N[i].add(j)
        N[j].add(i)
    def add(N,s):
        return [t|({len(N)} if i in s else set()) for i,t in enumerate(N)]+[s]
    while True:
        new=[]
        for p in lines(N,2*m+1):
            ends={p[0],p[-1]}
            if any(t.intersection(p)==ends for t in N):continue
            outside=set(range(len(N)))-set(p)
            must=ends|{i for i in outside if len(N[i].intersection(p))==1}
            opts=[must]
            for i in sorted(outside):
                if len(N[i].intersection(p))>=2:
                    opts+=[t|{i} for t in opts]
            ok=[t for t in opts if not any(t&N[i] for i in t) and not next(lines(add(N,t),2*m+2),None)]
            if not ok:return None
            s,=ok
            if s not in new:new.append(s)
        if not new:return len(N),{(i,j) for i,t in enumerate(N) for j in t if i<j}
        for s in new:N=add(N,s)

def bounded(limit):
    return rings(*next(t for m in range(limit,0,-1) if (t:=grow(m))))
