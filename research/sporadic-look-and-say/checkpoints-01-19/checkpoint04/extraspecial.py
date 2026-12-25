"""Build the extraspecial group from the generated lattice's mod-2 quadratic form.
Requires sympy for exact lattice HNF; remaining arithmetic integral.
"""
from itertools import combinations
from random import Random
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form
from lattice_rewrite import build, odd, norm

def dot(a,b): return sum(x*y for x,y in zip(a,b))
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def gf_basis(vs):
    piv={}
    for v in vs:
        while v:
            i=v.bit_length()-1
            if i in piv: v^=piv[i]
            else: piv[i]=v; break
    return list(piv.values())

def construct(C):
    gs=[]
    for i in range(23): gs.append(tuple(4 if j==i else -4 if j==23 else 0 for j in range(24)))
    gs.append(tuple(8 if j==23 else 0 for j in range(24)))
    gs.extend(tuple(2*((c>>i)&1) for i in range(24)) for c in gf_basis(C))
    gs.append(odd(0,0))
    H=hermite_normal_form(Matrix(gs).T); assert abs(H.det())==2**36
    basis=[tuple(map(int,H[:,i])) for i in range(24)]
    G=[[dot(a,b)//8 for b in basis] for a in basis]
    assert all(dot(a,b)%8==0 for a in basis for b in basis)
    assert all(G[i][i]%2==0 for i in range(24))
    def q(x):
        ii=[i for i in range(24) if x>>i&1]
        return (sum(G[i][i]//2 for i in ii)+sum(G[i][j] for i,j in combinations(ii,2)))%2
    def b(x,y):
        return sum(G[i][j] for i in range(24) if x>>i&1 for j in range(24) if y>>j&1)%2
    W=[1<<i for i in range(24)]; pairs=[]
    while W:
        v=next((v for k in (1,2,3) for subset in combinations(W,k) if not q(v:=__import__('functools').reduce(int.__xor__,subset))),None)
        assert v is not None
        w=next(w for w in W if b(v,w))
        if q(w): w^=v
        assert q(v)==q(w)==0 and b(v,w)==1
        pairs.append((v,w))
        W=gf_basis(x^(v if b(x,w) else 0)^(w if b(x,v) else 0) for x in W)
    assert len(pairs)==12
    for i,(v,w) in enumerate(pairs):
        for j,(vv,ww) in enumerate(pairs):
            assert b(v,vv)==b(w,ww)==0 and b(v,ww)==(i==j)
    def coords(x):
        return sum(b(x,w)<<i for i,(v,w) in enumerate(pairs)),sum(b(x,v)<<i for i,(v,w) in enumerate(pairs))
    rng=Random(24)
    for x in [1<<i for i in range(24)]+[rng.randrange(1<<24) for _ in range(2000)]:
        a,c=coords(x); assert q(x)==(a&c).bit_count()%2
    print('integral lattice basis determinant',H.det(),'hyperbolic pairs',[(hex(v),hex(w)) for v,w in pairs],flush=True)
    return H,basis,pairs,coords

def mul(g,h):
    s,a,b=g; t,c,d=h
    return (s^t^((b&c).bit_count()%2),a^c,b^d)
def act(g,x):
    s,a,b=g
    return s^((b&x).bit_count()%2),a^x

def main():
    C,V,*_=build(); H,basis,pairs,coords=construct(C)
    rng=Random(24)
    for _ in range(10000):
        g=(rng.randrange(2),rng.randrange(4096),rng.randrange(4096)); h=(rng.randrange(2),rng.randrange(4096),rng.randrange(4096)); x=rng.randrange(4096)
        s,y=act(h,x); t,z=act(g,y)
        assert act(mul(g,h),x)==(s^t,z)
    print('group order',2*4096**2,'twisted ground dimension',4096,'composition checks',10000)
    v=odd(0,0); w=next(w for w in V if dot(v,w)==-8)
    a8=(8,)+(0,)*23
    inv=H.inv()
    for label,a in [('norm4',v),('norm6',add(v,w)),('norm8',a8)]:
        aa=inv*Matrix(a); assert all(x.q==1 for x in aa)
        x=sum((int(v)%2)<<i for i,v in enumerate(aa)); assert x!=0
        h,k=coords(x); square=(h&k).bit_count()%2
        assert norm(a)//16%2==square
        trace=300+sum(1 if dot(a,v)%16==0 else -1 for v in V)//2
        assert all(dot(a,v)%8==0 for v in V)
        print('representative',label,'norm',norm(a)//8,'order',2 if square==0 else 4,'grade2 trace',trace)
    print('all assertions passed')
if __name__=='__main__':main()
