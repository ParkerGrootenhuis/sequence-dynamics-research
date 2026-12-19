"""Exact symbolic and finite tests. Run with assertions and SymPy."""
import json
from pathlib import Path
from math import gcd
from functools import reduce
from itertools import permutations
from sympy import Matrix,eye,zeros,factor
from sympy.matrices.normalforms import hermite_normal_form as hnf
from sympy.combinatorics import Permutation,PermutationGroup
import graph24 as g
D=Path(__file__).resolve().parent
A=2*eye(7)
for i,j in [(0,1),(1,2),(0,3),(3,4),(0,5),(5,6)]: A[i,j]=A[j,i]=-1
R=[eye(7)-eye(7)[:,i]*A[i,:] for i in range(7)]
def word(w):return reduce(lambda x,i:x*R[i],w,eye(7))
delta=A.nullspace()[0]
U=eye(7);U[:,6]=delta
def proj(x):return (U.inv()*x*U)[:6,:6]
def period(x,n=None):
    t=eye(x.rows)
    for k in range(1,1001):
        t=t*x
        if n:t=t%n
        if t==eye(t.rows):return k
    raise ValueError('no return within test range')
C=A[:6,:6]
assert C.det()==3 and A*delta==zeros(7,1)
# Identify all 72 finite roots, and compute the order by their permutation action.
roots={tuple(eye(6)[:,0])}
def act(x,v):return tuple(x*Matrix(v))
F=list(map(proj,R[:6]))
while True:
    more=roots|{act(x,v) for x in F for v in roots}
    if more==roots:break
    roots=more
roots=sorted(roots)
assert len(roots)==len({tuple(i%3 for i in v) for v in roots})==72
assert len({tuple(int(i)%3 for i in C*Matrix(v)) for v in roots})==72
W=PermutationGroup([Permutation([roots.index(act(x,v)) for v in roots]) for x in F])
assert W.order()==51840
theta=delta[:6,:]
assert tuple(theta) in roots and proj(R[6])==eye(6)-theta*theta.T*C
B=Matrix.hstack(*[C*Matrix(v) for v in roots])
assert hnf(B)==hnf(C)
w=[0,1,2,0,3,4,0,5,6]
M=word(w)
k=period(proj(M))
N=M**k-eye(7)
f=N[6,:]
assert N==delta*f and N*N==zeros(7) and N!=zeros(7)
v=C.inv()*f[:,:6].T
assert all(x.is_integer for x in v)
content=int(reduce(gcd,map(int,f)))
def orbit(z):
    seen={tuple(z)};todo=list(seen)
    while todo:
        a=todo.pop()
        for x in F:
            t=act(x,a)
            if t not in seen:seen.add(t);todo.append(t)
    return sorted(seen)
L=hnf(Matrix.hstack(*[Matrix(t) for t in orbit(v)]))
assert L==hnf(Matrix((content*C.inv()).tolist())) and C*L%content==zeros(6)
assert L.det()==243
orders={n:period(M,n) for n in range(2,17)}
assert all(i==k*n//gcd(n,content) for n,i in orders.items())
for a,b,c in permutations([1,3,5]):
    x=word([0,a,a+1,0,b,b+1,0,c,c+1])
    assert period(proj(x))==k and period(x,content)==k
print('finite characteristic polynomial',factor(proj(M).charpoly().as_expr()))
print('period',k,'delta',list(delta),'shift row',list(f),'translation',list(v))
print('modular periods',orders,'orbit',len(orbit(v)),'index',L.det())
# Explicit products of simple reflections can be tested in small finite quotients.
out=dict(period=k,delta=list(delta),matrix=M.tolist(),shift=list(f),translation=list(v),
    lattice=L.tolist(),orders=orders,controls={})
for m in [2,3,5]:
    b=g.independent(m)
    if m==5:assert g.read('presentation.json')['edges']==[[i,j] for i,t in enumerate(b) for j in sorted(t) if i<j]
    rings=set()
    for p in g.lines(b,2*m+1):
        z=g.closing(b,p)
        assert len(z)==1
        rings.add(frozenset(p+z))
    # Binary vectors are stored as bit masks of pairings against all nodes.
    basis=[sum(1<<j for j in t) for t in b]
    def step(u,i):return u^basis[i] if (u>>i)&1 else u
    def run(u,letters):return reduce(step,reversed(letters),u)
    bad=sum(bool(reduce(int.__xor__,(basis[i] for i in t))) for t in rings)
    letters=[0,1,2,0,m+1,m+2,0,2*m+1,2*m+2]
    t=basis[:]
    for j in range(1,101):
        t=[run(u,letters) for u in t]
        if t==basis:break
    else:raise ValueError
    info=dict(nodes=len(b),rings=len(rings),failed=bad,binary_period=j)
    if not bad:
        space={0}
        for a in basis:space|={u^a for u in space}
        sp=sorted(space)
        moves=[Permutation([sp.index(step(u,i)) for u in sp]) for i in range(len(b))]
        G=PermutationGroup(moves)
        info.update(group=int(G.order()),spider_group=int(PermutationGroup([moves[i] for i in set(letters)]).order()))
        assert info['group']=={2:51840,3:394813440}[m]
    out['controls'][m]=info
    print(m,info)
(D/'results.json').write_text(json.dumps(out,default=int,indent=2)+'\n')
