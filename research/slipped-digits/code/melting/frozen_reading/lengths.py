# READING_FROZEN_RUNS.md, section 3, by ChatGPT: all lengths of period d, any digits.   python3 lengths.py [TO]
# Prints d, how many lengths (with S mod d) there are, and the most insertions.
from collections import defaultdict
def lift(K,s):
 n=len(K)
 # enumerate possible digit sets using ownership of K
 i=K.index('3');e=[None]*n;e[i]=1
 for j in range(i,i+n):
  e[(j+1)%n]=e[j%n]+2-int(K[j%n])
  if e[(j+1)%n] not in (0,1):return
 def v(j):
  l=K[(j+s)%n];r=K[(j+s+1)%n]
  return {x for x in '123' if (x==l)==bool(e[j%n]) and (x==r)!=bool(e[(j+1)%n])}
 D=[v(j) for j in range(n)]
 if any(not D[j] or (len(D[j])==1 and D[j]==D[j-1]) for j in range(n)):return
 # V1 free, neighbours forced and different from it by ownership
 todo=[(i,0,0,y,z) for i in range(n) for y in D[(i+1)%n] for z in D[(i+2)%n] if y!=z];seen=set(todo)
 while todo:
  p,r,b,y,z=todo.pop()
  if r>12*n*n:return -1
  c=K[(p+s+1+r)%n]
  for x in D[p]:
   if x==y or (b and x==z) or (not b and c not in (x,y)):continue
   for d in range(1+int(not b and c==x)):
    t=((p-1)%n,r+d,d,x,y)
    if t not in seen:todo.append(t);seen.add(t)
 return max(t[1] for t in seen)
def necklace(n):
 a=[0]*(n+1)
 def gen(t,p):
  if t>n:
   if p==n:yield a[1:]
   return
  a[t]=a[t-p]
  yield from gen(t+1,p)
  if not a[t-p]:
   a[t]=1
   yield from gen(t+1,t)
 yield from gen(1,1)
if __name__=='__main__':
 import sys
 for n in range(2,int(sys.argv[1])+1 if len(sys.argv)>1 else 21):
  A=[]
  for e in necklace(n):
   K=''.join(str(2+x-e[(i+1)%n]) for i,x in enumerate(e))
   for s in range(n):
    r=lift(K,s)
    if r is not None:
     assert r>=0,(K,s)
     A.append(r)
  print(n,len(A),max(A,default=0),flush=True)
