#!/usr/bin/env python3
"""The finite parts of PAIRS_PROOFS.md, by ChatGPT (PR 164).      python3 pairs_facts.py

The three parts are the scripts from the review, joined; only the headings and the range of n are new.
Output of part 1: n, frozen circles (with their slip modulo n and the place where one begins), intervals tried, longest one.
"""
print("1. Section 2: going back by S places, on all frozen circles of 2 to 12 runs")
from itertools import product
def tails(n,s):
 for e in product((0,1),repeat=n):
  k=[2+e[i]-e[(i+1)%n] for i in range(n)]
  d=[0]*n
  for i in range(n):
   j=(i+e[i]-1)%n
   c=k[(i+s)%n]
   if d[j] and d[j]!=c:break
   d[j]=c
  else:
   if all(not d[i] or d[i]!=d[i-1] for i in range(n)):
    yield k # unassigned digits isolated, each can avoid its two neighbours
def test(n):
 total=good=top=0
 for s in range(n):
  for k in tails(n,s):
   total+=1
   assert any(k[i]==k[i-1]==2 for i in range(n))
   for i in range(n):
    for L in range(1,n+1):
     w=[k[(i+t)%n] for t in range(L)]
     z=[k[(i+t-s)%n] for t in range(L-1)]
     assert z.count(2)<=2*(L-w.count(2))
     assert L-1-z.count(2)<=w.count(2)+1
     for r in [1,3]:
      # require a valid mirrored frozen length word, including partial ends
      u=[r if x==r else 6-r-x for x in w]
      v=[x for x in u if x!=2]
      if any(a==b for a,b in zip(v,v[1:])):continue
      assert all(x!=y for x,y in zip(w,w[1:]))
      assert any(all((x==r)==(j%3==p) for j,x in enumerate(w)) for p in range(3))
      assert all(len(set(w[j:j+3]))==3 for j in range(L-2) if w[j]==r)
      good+=1;top=max(top,L)
      for t in range(1,L):
       z=[k[(i+j-t*s)%n] for j in range(L-t)]
       h=(t*s)%n
       dist=min(h,n-h)
       B=2**(t//2+1)-(1 if t%2 else 2)
       assert (len(z)-z.count(2) if t%2 else z.count(2))<=B
       assert L<=dist+t+3*B+4
 return total,good,top
for n in range(2,13):print(n,*test(n),flush=True)
print("2. Section 3: steps between couples, those on closed walks, and these steps with their lengths")
from itertools import product
D=list(product((0,1),repeat=2))
V=list(product(D,repeat=2))
def ok(a,b,c):
 for t in (0,1):
  k=2+a[t]-b[t]
  eq=a[1-t]==b[1-t]==c[1-t]
  if k==3 and not eq or k==2 and eq:return False
 return True
E=[((a,b),(b,c)) for a,b,c in product(D,repeat=3) if ok(a,b,c)]
R=set(E)
while True:
 N=R|{(i,k) for i,j in R for h,k in E if j==h}
 if R==N:break
 R=N
C=[(a,b) for a,b in E if (b,a) in R]
print(len(E),len(C))
for ((a,b),(_,c)) in C:print(a,b,c,tuple(2+x-y for x,y in zip(a,b)))
print("3. Section 3: places tried to the left, and what is left")
from itertools import product
def test(N):
 # Components Y,X. List index 0 is local +1, index i is local 1-i.
 # By symmetry block beginning at 0 has tail lengths 31 in Y, 22 in X.
 blocks=[((v,1),(2,3)) for v in (1,3)]+[((1,v),(3,2)) for v in (1,3)]
 walks=[p for p in product([0,1],repeat=N) if not any(a*b for a,b in zip(p,p[1:]))]
 total=0
 for seq in product(blocks,repeat=N//2+1):
  if seq[0][1]!=(2,3):continue
  w=[z for pair in seq for z in pair][:N+1]
  if any(a[t]==b[t] for a,b in zip(w,w[1:]) for t in [0,1]):continue
  poss=[]
  for y in (0,1):
   poss.append([p for p in walks if all(not p[j] or w[j][y]!=w[j+2][y] for j in range(N-1))])
  for P in product(*poss):
   def visit(L):
    i=len(L)
    if i>N:return 1
    def valid(t):
     for y,p in enumerate(P):
      j=i-sum(p[:i-1]);r=1-y
      d=w[i][y];c=L[j-1][r]
      if p[i-1]:
       if c!=d or t[y]!=1:return False
      else:
       if c not in (w[i-1][y],d):return False
       h=L[j][r] if j<i else t[r]
       if t[y]!=1+(d==c)+(d==h):return False
     return True
    candidates=product([1,2],[1,3]) if i==1 else product([1,2,3],repeat=2)
    return sum(visit(L+[t]) for t in candidates if valid(t))
   total+=visit([(1,2)])
 print(N,total)
for n in [2,4,6,8]:test(n)
print("4. Section 1: a frozen circle for S = 2 whose lengths repeat earlier than its runs")
k = [2, 2, 2, 1, 3] * 2
v = [1, 3, 2, 1, 2, 1, 3, 2, 3, 2]
for i in range(10):
    assert k[i] == 1 + (k[(i + 2) % 10] == v[i]) + (k[(i + 3) % 10] == v[i]) and k[(i + 3) % 10] in (v[i], v[(i + 1) % 10])
print("lengths repeat after 5, runs after 10")
