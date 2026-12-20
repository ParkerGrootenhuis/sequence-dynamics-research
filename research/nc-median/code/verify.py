"""Rebuild and certify NC Median. Python 3.10+, standard library only."""
import csv
from math import comb, gcd
from pathlib import Path
from grammar import graph, advance

def split(w):
    r = []
    for a in w:
        if r and r[-1][0] == a:
            r[-1][1] += 1
        else:
            r.append([a,1])
    return r

def transform(r, p=0, q=0):
    lengths = [p]+[k for v,k in r]+[q]
    out = []
    for i,(v,k) in enumerate(r):
        tr = lengths[i:i+3]
        out.extend((str(sum(tr)-min(tr)-max(tr)),v))
    return ''.join(out)

def check(states, edges):
    # Recheck every guard, including unrecorded intermediate phases.
    todo = {g for w,l,r in states for g in (l,r) if g}
    seen = set()
    while todo:
        g = todo.pop()
        if g in seen:
            continue
        seen.add(g)
        l,r = g
        assert l[-1]!=r[0]
        a,b = split(l),split(r)
        assert len(a)>=3 and len(b)>=3
        u,v = advance(g)
        assert u and v
        assert transform(a[2:],a[1][1],b[0][1]).endswith(u)
        assert transform(b[:-2],a[-1][1],b[-2][1]).startswith(v)
        todo.add((u,v))
    for (w,l,r),row in zip(states,edges,strict=True):
        out = transform(split(w),split(l[0])[-1][1] if l else 0,split(r[1])[0][1] if r else 0)
        k = 0
        expected = advance(l)
        for j in row:
            word, gl, gr = states[j]
            assert gl == expected and word and out.startswith(word,k)
            if k:
                assert gl and out[:k].endswith(gl[0]) and out[k:].startswith(gl[1])
            k += len(word)
            expected = gr
        assert k == len(out) and expected == advance(r)
    reached = {0}
    queue = [0]
    for i in queue:
        for j in edges[i]:
            if j not in reached:
                reached.add(j)
                queue.append(j)
    assert len(reached)==len(states)
    # Independent unsplit comparison, generation zero through 40.
    w, path = states[0][0], [0]
    for t in range(41):
        assert w == ''.join(states[i][0] for i in path)
        w = transform(split(w))
        path = [j for i in path for j in edges[i]]

def components(G):
    # Iterative Kosaraju traversal
    R = [[] for _ in G]
    for i,row in enumerate(G):
        for j in row:
            R[j].append(i)
    seen = set()
    order = []
    for i in range(len(G)):
        stack = [i]
        while stack:
            v = stack.pop()
            if v<0:
                order.append(~v)
            elif v not in seen:
                seen.add(v)
                stack.append(~v)
                stack.extend(G[v])
    seen.clear()
    for i in reversed(order):
        if i in seen:
            continue
        group = {i}
        queue = [i]
        for v in queue:
            for j in R[v]:
                if j not in seen and j not in group:
                    group.add(j)
                    queue.append(j)
        seen.update(group)
        yield group

def multiply(a,b):
    c = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j] += x*y
    return c

def recurrence(states,G,P):
    # Coefficients are in increasing degree order internally.
    Q = [0]+multiply(multiply(P,[-1,0,0,1]),[1]*7)
    assert len(Q)==160
    v = [len(w) for w,l,r in states]
    N = []
    for _ in range(len(states)+159):
        N.append(v[0])
        v = [v[row[0]] if len(row)==1 else sum(v[i] for i in row) for row in G]
    for t in range(len(states)):
        assert sum(x*N[t+i] for i,x in enumerate(Q))==0
    # Full rank of the leading 159-square Hankel matrix modulo 1009.
    H = [N[i:i+159] for i in range(159)]
    for i in range(159):
        k = next(j for j in range(i,159) if H[j][i]%1009)
        H[i],H[k] = H[k],H[i]
        inv = pow(H[i][i],-1,1009)
        for j in range(i+1,159):
            a = H[j][i]*inv%1009
            for b in range(i,159):
                H[j][b] = (H[j][b]-a*H[i][b])%1009
    print('population 0..20',N[:21])
    print('recurrence degree 159, Hankel rank 159, exact residuals',len(states))
    print('generation 100',N[100])

def trim(a,p):
    a = [x%p for x in a]
    while a and a[-1]==0:
        a.pop()
    return a

def rem(a,b,p):
    a = trim(a,p)
    inv = pow(b[-1],-1,p)
    while len(a)>=len(b):
        k = len(a)-len(b)
        scale = inv*a[-1]%p
        for j,v in enumerate(b):
            a[j+k] = (a[j+k]-scale*v)%p
        while a and not a[-1]:
            a.pop()
    return a

def gcd_degree(a,b,p):
    while b:
        a,b = b,rem(a,b,p)
    return len(a)-1

def powers(f,p,limit):
    z = [0,1]
    for k in range(1,limit+1):
        a,b,t = [1],z,p
        while t:
            if t%2:
                a = rem(multiply(a,b),f,p)
            t //= 2
            if t:
                b = rem(multiply(b,b),f,p)
        z = a
        h = z+[0,0]
        h[1] -= 1
        yield gcd_degree(f,trim(h,p),p)

def irreducible(P):
    # P mod 2 contains a degree-142 irreducible factor.
    f = trim(P,2)
    for factor in [[0,1]]*2+[[1,1]]*3+[[1,1,1]]:
        assert not rem(f,factor,2)
        q = [0]*(len(f)-len(factor)+1)
        for i in reversed(range(len(q))):
            q[i] = f[i+len(factor)-1]
            for j,c in enumerate(factor):
                f[i+j] ^= q[i]*c
        assert not any(f)
        f = q
    assert len(f)==143 and not any(powers(f,2,71))
    assert not any(powers(trim(P,71),71,7))
    print('irreducibility certified modulo 2 and 71 together')

def root(P):
    shifted = [sum(comb(i,k)*P[i] for i in range(k,len(P))) for k in range(len(P))]
    signs = [v>0 for v in shifted if v]
    assert sum(a!=b for a,b in zip(signs,signs[1:]))==1
    d = 10**20
    m = 120403403097256688257
    def value(n):
        return sum(x*n**i*d**(149-i) for i,x in enumerate(P))
    assert value(m)<0<value(m+1)
    print('unique root >1:',m,'to',m+1,'divided by',d)

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    with (Path(__file__).resolve().parents[1]/'data'/'NC_Median.csv').open() as file:
        rows = list(csv.DictReader(file))
    assert [int(r['degree']) for r in rows]==list(range(149,-1,-1))
    P = [int(r['coefficient']) for r in reversed(rows)]
    assert P[-1]==1
    irreducible(P)
    root(P)
    for seed in ['1','2','3','4','21','12']:
        states,G = graph(seed)
        check(states,G)
        parts = sorted(components(G),key=len,reverse=True)
        print('seed',seed,'states',len(G),'largest SCC',len(parts[0]),'max fragment',max(len(w) for w,l,r in states))
        if seed=='12':
            assert transform(split(seed))=='1112'==transform(split('1112'))
            continue
        core = {states[i]:[states[j] for j in G[i] if j in parts[0]] for i in parts[0]}
        assert all(sum(j in part for j in G[i])<=1 for part in parts[1:] for i in part)
        # Period of a strongly connected graph via distances along a spanning tree.
        r = next(iter(parts[0]))
        dist, todo = {r:0}, [r]
        period = 0
        for i in todo:
            for j in G[i]:
                if j not in parts[0]:
                    continue
                if j not in dist:
                    dist[j] = dist[i]+1
                    todo.append(j)
                period = gcd(period,dist[i]+1-dist[j])
        assert len(dist)==len(parts[0]) and period==1
        if seed=='1':
            reference = core
            recurrence(states,G,P)
        else:
            assert core==reference
    print('All checks passed.')
