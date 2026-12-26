"""WAIT_STRUCTURE.md, digit 1: the table of the eight-count test.  [Finite]     python3 two_insertions.py

By ChatGPT, as posted in issue 130. Each line: place a of the second insertion, S mod 4, survivors after 1 to 8 counts.
"""
from itertools import product
def F(x):return (0,1,3,2)[x]
def test(a,s,n=8):
 # construct one phase's digits
 D=[1,3,2]+([1] if a==2 else [3,1])
 while len(D)<=s:D.append(F(D[-2]))
 profile=[0]*(n+1)
 def allowed(seq,bit):
  for L in seq:
   if L==3 and bit:return False
   bit^=L%2
  return True
 for size in range(1,n+1):
  ways=[]
  for i in range(1,size+1):
   ways.append([2] if i==1 else [1] if i==a else [D[i-1],D[i]])
  for c in product(*ways):
   if not allowed(c,0) or not allowed(map(F,c),0):continue
   v=[D[s-2:],list(map(F,D[s-2:]))]
   z=[[],[]];l=[0,0]
   for x in c:
    for j,L in enumerate([F(x),x]):
     i=l[j]//2
     w=6-v[j][i]-v[j][i+1] if L==1 and l[j]%2==0 else v[j][i+1]
     v[1-j].append(w)
     z[j].extend(w for k in range(l[j],l[j]+L) if k%2==0)
     l[j]+=L
   if all(allowed(u,0) or allowed(u,1) for u in z):profile[size]+=1
 return profile[1:]
for a in (2,3):
 for s in range(12,16):print(a,s%4,test(a,s))
