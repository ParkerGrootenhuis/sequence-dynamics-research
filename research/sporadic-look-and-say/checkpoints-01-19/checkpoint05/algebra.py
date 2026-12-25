"""SLS03: exact basis products; coefficients returned scaled by 64.
A_ij=(E_ij+E_ji)/2; L labels packed (a,b); T_i,x unit twisted basis.
No Monster tables used. Requires numpy, sympy.
"""
from collections import Counter,defaultdict
from itertools import combinations_with_replacement
from random import Random
import numpy as np
from extraspecial import construct, dot, act
from lattice_rewrite import build
MASK=4095

def A(i,j):return (0,min(i,j),max(i,j))
def L(v):return (1,v)
def T(i,x):return (2,i,x)
def parity(x):return x.bit_count()&1
def canon(v):return max(tuple(v),tuple(-x for x in v))
def clean(d):return {k:int(v) for k,v in d.items() if v}

class Algebra:
 def __init__(self):
    C,V,*_=build(); H,_,_,coords=construct(C)
    I=H.inv(); den=__import__('math').lcm(*(int(x.q) for x in I)); self.den=den
    self.inv=np.array(I*den,dtype=np.int64); self.H=np.array(H,dtype=np.int64)
    cols=[]
    for i in range(24):
        a,b=coords(1<<i);cols.append(a|(b<<12))
    self.cols=cols; self.C=C
    arr=np.array(sorted(v for v in V if v==canon(v)),dtype=np.int64)
    vals=arr@self.inv.T; assert np.all(vals%den==0)
    binary=(vals//den)%2; labels=np.zeros(len(arr),dtype=np.int64)
    for i,c in enumerate(cols):labels^=binary[:,i]*c
    self.shell={int(k):tuple(map(int,v)) for k,v in zip(labels,arr)}
    assert len(self.shell)==98280 and 0 not in self.shell
    self.byshift=defaultdict(list)
    for v in self.shell:
        assert not parity((v&MASK)&(v>>12));self.byshift[v&MASK].append(v)
    self.keys=[A(i,j) for i,j in combinations_with_replacement(range(24),2)]+[L(v) for v in self.shell]+[T(i,x) for i in range(24) for x in range(4096)]
    assert len(self.keys)==196884
 def label(self,v):
    vals=self.inv@np.asarray(v,dtype=np.int64);assert np.all(vals%self.den==0)
    k=0
    for j,c in enumerate(self.cols):
        if (vals[j]//self.den)%2:k^=c
    return k
 @staticmethod
 def weight(k):return 2 if k[0]==1 or k[0]==0 and k[1]==k[2] else 1
 def prod(self,u,v):
    if u[0]>v[0]:u,v=v,u
    d=defaultdict(int); a,b=u[0],v[0]
    if a==b==0:
        for i,j in [(u[1],u[2]),(u[2],u[1])]:
            for k,l in [(v[1],v[2]),(v[2],v[1])]:
                if i==k:d[A(j,l)]+=64
    elif a==0 and b==1:
        x=self.shell[v[1]];d[v]=8*x[u[1]]*x[u[2]]
    elif a==0 and b==2:
        i,j=u[1:];k,x=v[1:]
        if j==k:d[T(i,x)]+=32
        if i==k:d[T(j,x)]+=32
        if i==j:d[v]+=8
    elif a==b==1:
        p,q=u[1],v[1];x,y=self.shell[p],self.shell[q]
        if p==q:
            for i,j in combinations_with_replacement(range(24),2):d[A(i,j)]=8*x[i]*x[j]*(1+(i!=j))
        elif abs(dot(x,y))==16:
            w=tuple(a+b if dot(x,y)<0 else a-b for a,b in zip(x,y))
            assert self.shell[p^q]==canon(w)
            d[L(p^q)]=64*(-1 if parity((p>>12)&(q&MASK)) else 1)
    elif a==1 and b==2:
        p=u[1];k,x=v[1:];y=self.shell[p];s=(-1 if parity((p>>12)&x) else 1)
        for i in range(24):d[T(i,x^(p&MASK))]=s*(8*(i==k)-2*y[i]*y[k])
    else:
        i,x=u[1:];j,y=v[1:]
        if x==y:
            if i==j:
                for k in range(24):d[A(k,k)]=4+32*(k==i)
            else:d[A(i,j)]=32
        for p in self.byshift[x^y]:
            w=self.shell[p];d[L(p)]=(-1 if parity((p>>12)&y) else 1)*(4*(i==j)-w[i]*w[j])
    return clean(d)
 def bilinear(self,u,v):
    return sum(a*v.get(k,0)*self.weight(k) for k,a in u.items())
 def multiply(self,u,v):
    d=defaultdict(int)
    for k,a in u.items():
        for l,b in v.items():
            for m,c in self.prod(k,l).items():d[m]+=a*b*c
    return clean(d)
 def axis128(self,p):
    x=self.shell[p];d={A(i,j):x[i]*x[j]*(1+(i!=j)) for i,j in combinations_with_replacement(range(24),2)}
    d[L(p)]=32;return clean(d)
 def q_action(self,g,k):
    s,a,b=g
    if k[0]==0:return k,1
    if k[0]==1:
        p=k[1];return k,(-1 if parity((p&MASK)&b)^parity((p>>12)&a) else 1)
    t,x=act(g,k[2]);return T(k[1],x),(-1 if t else 1)
 def q_vec(self,g,d):
    return {l:s*v for k,v in d.items() for l,s in [self.q_action(g,k)]}

def audit(B):
    rng=Random(2026); keys=B.keys
    pair_count=0;triple_count=0;equiv_count=0
    sectors=[[k for k in keys if k[0]==i] for i in range(3)]
    for a in range(3):
      for b in range(a,3):
        for _ in range(500):
            u=rng.choice(sectors[a]);v=rng.choice(sectors[b]);p=B.prod(u,v)
            assert p==B.prod(v,u);pair_count+=1
            for w,c in p.items():
                assert c*B.weight(w)==B.prod(v,w).get(u,0)*B.weight(u)
                triple_count+=1
            g=(rng.randrange(2),rng.randrange(4096),rng.randrange(4096))
            assert B.q_vec(g,p)==B.multiply(B.q_vec(g,{u:1}),B.q_vec(g,{v:1}));equiv_count+=1
    p=B.label((4,4)+(0,)*22);v=B.shell[p]
    counts=Counter(abs(dot(v,w))//8 for w in B.shell.values())
    assert counts=={0:46575,1:47104,2:4600,4:1},counts
    for q,w in B.shell.items():
        if abs(dot(v,w))==16:
            z=B.prod(L(p),L(q));assert len(z)==1
            for k,c in z.items():assert c*B.weight(k)==B.prod(L(q),k).get(L(p),0)*B.weight(L(p))
            triple_count+=1
    unit4={A(i,i):1 for i in range(24)}
    for k in keys:assert B.multiply(unit4,{k:1})=={k:256}
    print('basis dimension',len(keys),'commutativity pairs',pair_count,'Frobenius supported triples',triple_count,'Q-equivariance checks',equiv_count,'unit checks',len(keys),flush=True)
    print('shell inner product histogram',sorted(counts.items()),flush=True)
    ax=B.axis128(p);assert B.multiply(ax,ax)=={k:16384*v for k,v in ax.items()}
    assert B.bilinear(ax,ax)==128**2//4
    seen=set();dims=Counter();blocks=Counter();cache={}
    def ad(k):
        d=B.multiply(ax,{k:1});assert all(x%256==0 for x in d.values());return {j:x//256 for j,x in d.items()}
    import sympy as sp
    for k in keys:
        if k in seen:continue
        orbit={k};todo=[k];cols={}
        while todo:
            j=todo.pop();z=ad(j);cols[j]=z
            for l in z:
                if l not in orbit:orbit.add(l);todo.append(l)
        assert not orbit&seen;seen|=orbit
        oo=sorted(orbit);n=len(oo);blocks[n]+=1
        mat=tuple(tuple(cols[j].get(i,0) for j in oo) for i in oo)
        if mat not in cache:
            M=sp.Matrix(mat);ev=M.eigenvals();assert sum(ev.values())==n and all(x in (0,2,16,64) for x in ev)
            cache[mat]=ev
        for e,m in cache[mat].items():dims[int(e)]+=m
    assert len(seen)==196884 and dims=={0:96256,2:96256,16:4371,64:1},dims
    print('axis spectrum (ad32)',sorted(dims.items()),'block sizes',sorted(blocks.items()),'distinct matrices',len(cache),flush=True)
    print('Miyamoto trace',len(keys)-2*dims[2],flush=True)
    print('all algebra assertions passed',flush=True)
if __name__=='__main__':audit(Algebra())
