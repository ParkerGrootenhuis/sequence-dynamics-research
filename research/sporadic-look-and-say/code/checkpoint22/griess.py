"""Optional exact Griess multiplication and invariant metric.
The output of product is 64 times the ordinary product (inherited normalization).
This file is construction code, not part of the generator-only path.
"""
from constructor import A,L,T,MASK,parity,dot,clean,Q,defaultdict,combinations_with_replacement

def base_weight(k):
    return 2 if k[0] == 1 or (k[0] == 0 and k[1] == k[2]) else 1

def basis_product(self, u, v):
    if u[0] > v[0]:
        u, v = (v, u)
    d = defaultdict(int)
    a, b = (u[0], v[0])
    if a == b == 0:
        for i, j in [(u[1], u[2]), (u[2], u[1])]:
            for k, l in [(v[1], v[2]), (v[2], v[1])]:
                if i == k:
                    d[A(j, l)] += 64
    elif a == 0 and b == 1:
        x = self.shell[v[1]]
        d[v] = 8 * x[u[1]] * x[u[2]]
    elif a == 0 and b == 2:
        i, j = u[1:]
        k, x = v[1:]
        if j == k:
            d[T(i, x)] += 32
        if i == k:
            d[T(j, x)] += 32
        if i == j:
            d[v] += 8
    elif a == b == 1:
        p, q = (u[1], v[1])
        x, y = (self.shell[p], self.shell[q])
        if p == q:
            for i, j in combinations_with_replacement(range(24), 2):
                d[A(i, j)] = 8 * x[i] * x[j] * (1 + (i != j))
        elif abs(dot(x, y)) == 16:
            d[L(p ^ q)] = 64 * (-1 if parity(p >> 12 & (q & MASK)) else 1)
    elif a == 1 and b == 2:
        p = u[1]
        k, x = v[1:]
        y = self.shell[p]
        s = -1 if parity(p >> 12 & x) else 1
        for i in range(24):
            d[T(i, x ^ p & MASK)] = s * (8 * (i == k) - 2 * y[i] * y[k])
    else:
        i, x = u[1:]
        j, y = v[1:]
        if x == y:
            if i == j:
                for k in range(24):
                    d[A(k, k)] = 4 + 32 * (k == i)
            else:
                d[A(i, j)] = 32
        for p in self.byshift[x ^ y]:
            w = self.shell[p]
            d[L(p)] = (-1 if parity(p >> 12 & y) else 1) * (4 * (i == j) - w[i] * w[j])
    return clean(d)

def scaled_prod(B,k,l):
    """64 times product in basis A,E,R= sqrt(2)T; T key now denotes R."""
    d=basis_product(B,k,l)
    if k[0]==l[0]==2:return {p:2*v for p,v in d.items()}
    return d

def weight(B,k):return 2 if k[0]==2 else base_weight(k)

def product(B,a,b):
    r=defaultdict(Q)
    for k,c in a.items():
        for l,d in b.items():
            for u,e in scaled_prod(B,k,l).items():r[u]+=c*d*e
    return clean(r)

def inner(B,a,b):return sum(c*b.get(k,0)*weight(B,k) for k,c in a.items())
