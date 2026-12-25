"""Exact Clifford lifts of lattice automorphisms, no group tables.
A lift is specified by 24 images of Pauli generators and one normalized column.
"""
import numpy as np
from random import Random
from algebra import Algebra, MASK, parity, canon
from extraspecial import mul
from lattice_rewrite import sextet, transform

def xor_map(cols,x):
    y=0
    while x:
        t=x&-x; y^=cols[t.bit_length()-1];x^=t
    return y

def inverse(cols):
    p={}
    for i,v in enumerate(cols):
        w=1<<i
        while v:
            j=v.bit_length()-1
            if j not in p:p[j]=(v,w);break
            z,t=p[j];v^=z;w^=t
    assert len(p)==24
    ans=[]
    for i in range(24):
        v=1<<i;w=0
        while v:
            z,t=p[v.bit_length()-1];v^=z;w^=t
        ans.append(w)
    return ans

def lift(gens,g):
    s,a,b=g;v=(s,0,0);m=a|(b<<12)
    while m:
        bit=m&-m;v=mul(v,gens[bit.bit_length()-1]);m^=bit
    return v

# Formula output sign is evaluated at input x=output xor a.
def onvec(g,v):
    s,a,b=g
    return (signs[b]*v)[idx^a]*(-1 if s else 1)
idx=np.arange(4096,dtype=np.int64)
# 16 MB of int8 signs; integer operations only
par=np.array([1-2*parity(i) for i in range(4096)],dtype=np.int8)
signs=par[idx[:,None]&idx[None,:]]

def build_lift(B,fn,name):
    hcols=[B.label(fn(tuple(map(int,B.H[:,i])))) for i in range(24)]
    inv=inverse(B.cols);F=[xor_map(hcols,x) for x in inv]
    gens=[(0,v&MASK,v>>12) for v in F]
    for i,g in enumerate(gens):
        assert mul(g,g)==(0,0,0)
        for j,h in enumerate(gens):
            gh=mul(g,h);hg=mul(h,g)
            assert gh[1:]==hg[1:] and (gh[0]^hg[0])==(abs(i-j)==12)
    for v,w in B.shell.items():
        assert B.shell[xor_map(F,v)]==canon(fn(w))
    # Common + eigenspace of images of Z_i has dimension one.
    for x in range(4096):
        v=np.zeros(4096,dtype=np.int64);v[x]=1
        for g in gens[12:]:
            v+=onvec(g,v)
            if not np.any(v):break
        if np.any(v):break
    assert np.any(v)
    seed=x
    g=np.gcd.reduce(np.abs(v));v//=g
    norm=int(v@v)
    assert all(np.array_equal(onvec(g,v),v) for g in gens[12:])
    # U columns: U|x> = lifted X_x applied to v, divided by sqrt(norm).
    cols=np.stack([onvec(lift(gens,(0,x,0)),v) for x in range(4096)])
    assert np.all(np.sum(cols*cols,axis=1)==norm)
    # Test EVERY column for all 24 generator intertwining identities.
    for j,g in enumerate(gens):
        s,a,b=g
        for x in range(4096):
            target=cols[x^(1<<j)] if j<12 else cols[x]*(-1 if x>>(j-12)&1 else 1)
            assert np.array_equal(onvec(g,cols[x]),target)
    rng=Random(3)
    for _ in range(500):
        a=(rng.randrange(2),rng.randrange(4096),rng.randrange(4096));b=(rng.randrange(2),rng.randrange(4096),rng.randrange(4096))
        assert lift(gens,mul(a,b))==mul(lift(gens,a),lift(gens,b))
    print(name,'shell permutation checks',len(B.shell),'generator intertwining checks',24*4096,'composition checks',500,'column norm squared',norm,'nonzero entries per column',np.count_nonzero(v),'projector seed',seed,flush=True)
    print('generator images',gens,'first column support',[(int(i),int(v[i])) for i in np.flatnonzero(v)],flush=True)
    return F,gens

if __name__=='__main__':
    B=Algebra();T=sextet(B.C)
    def cyc(v):return (v[22],)+v[:22]+(v[23],)
    build_lift(B,cyc,'cyclic shift')
    build_lift(B,lambda v:transform(v,T),'sextet involution')
    print('all Clifford lift assertions passed')
