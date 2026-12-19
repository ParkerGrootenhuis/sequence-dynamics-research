"""Independent standard-library checks. No SymPy or graph24 imports."""
from itertools import combinations
from math import gcd
import json
from pathlib import Path
r=json.loads((Path(__file__).parent/'results.json').read_text())
def unit(i,n):return tuple(int(i==j) for j in range(n))
def links(m):return [(i,i+1) if i%m else (0,i+1) for i in range(3*m)]
def matrix(vertices,m):
    e=links(m)
    return [[2 if i==j else -int((min(i,j),max(i,j)) in e) for j in vertices] for i in vertices]
def det(A):
    if not A:return 1
    return sum((-1)**j*a*det([x[:j]+x[j+1:] for x in A[1:]]) for j,a in enumerate(A[0]) if a)
for m in range(2,6):
    for n in range(1,8):
        singular=[v for v in combinations(range(3*m+1),n) if det(matrix(v,m))==0]
        assert singular==([] if n<7 else [(0,1,2,m+1,m+2,2*m+1,2*m+2)])
A=matrix(range(7),2)
g=0
for i in range(7):
    for j in range(7):
        g=gcd(g,det([row[:j]+row[j+1:] for a,row in enumerate(A) if a!=i]))
assert g==3
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def refl(x,i):
    y=list(x);y[i]-=dot(A[i],x);return tuple(y)
def step(x):
    for i in reversed([0,1,2,0,3,4,0,5,6]):x=refl(x,i)
    return x
d=r['delta']
assert all(dot(a,d)==0 for a in A) and d[-1]==1
I=[unit(i,7) for i in range(7)]
def project(x):return tuple(a-x[-1]*b for a,b in zip(x,d))
t=I
for k in range(1,11):
    t=list(map(step,t))
    assert (list(map(project,t))==list(map(project,I)))==(k==10)
    assert (all((a-b)%g==0 for x,y in zip(t,I) for a,b in zip(x,y)))==(k==10)
for j,x in enumerate(t):assert all(a-b==r['shift'][j]*c for a,b,c in zip(x,I[j],d))
# Prove orbit span by a small determinant witness. Any collection of
# full minors has gcd divisible by the lattice index.
v=tuple(r['translation'])
assert [dot(row,v) for row in A[:6]]==r['shift'][:6]
todo=[v];orbit=[v];seen={v}
while todo:
    x=todo.pop()
    for i in range(6):
        y=refl(x,i)
        if y not in seen:seen.add(y);todo.append(y);orbit.append(y)
assert len(seen)==216 and all(dot(row,x)%3==0 for row in A[:6] for x in seen)
import random
rng=random.Random(26)
index_multiple=0
for j in range(1000):
    index_multiple=gcd(index_multiple,det(rng.sample(orbit,6)))
    if index_multiple==243:break
assert index_multiple==243 and det([row[:6] for row in A[:6]])==3
print('Shortest singular set unique for arms 2 to 5. Minor gcd',g)
print('Projected and ternary return 10. Translation orbit',len(seen),'minor gcd',index_multiple)
for m in [3,4,5]:
    A=matrix(range(3*m+1),m)
    x=unit(3,len(A));y=x
    for _ in range(10):
        for i in reversed([0,1,2,0,m+1,m+2,0,2*m+1,2*m+2]):y=refl(y,i)
    assert any((a-b)%3 for a,b in zip(y,x))
    print('Full graph ternary test fails as expected for arm length',m)
