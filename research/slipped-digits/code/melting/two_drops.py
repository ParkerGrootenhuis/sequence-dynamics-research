# SIX_WINDOWS.md, section 5, by ChatGPT. Unchanged but for these lines.  The implications A and B, by graphs.   python3 two_drops.py
"""Two-drop certificate. Run with assertions enabled."""
assert __debug__
from itertools import product
from collections import defaultdict
B=range(2);A=range(1,4)
G=defaultdict(set)
for e,f,k,l,w,u,p,q,h,j in product(B,B,B,B,A,A,A,A,B,B):
 if w==u or p==q or not {2+h-e,2+j-f}<={p,q}:continue
 c=k+(w if e else u)-2;d=l+(w if f else u)-2
 if c in B and d in B:G[e,f,k,l,w,p].add((h,j,c,d,u,q))
def bad(s,t):return t[0]-s[0]!=t[1]-s[1]
def extend(G):
 H=defaultdict(set)
 for s in G:
  for t in G[s]:
   p,q=s[-1],t[-1]
   m,n=(2+t[0]-s[0],2+t[1]-s[1]) if len(s)==6 else (2+t[-3]-s[-3],2+t[-2]-s[-2])
   a,b=int(p==m),int(p==n)
   for c,d,r,u in product(B,B,A,A):
    if r!=u and {2+c-a,2+d-b}<={r,u}:H[s+(a,b,r)].add(t+(c,d,u))
 return H
def prune(G):
 A=set(G)&set.union(*G.values())
 return {s:t&A for s,t in G.items() if s in A and t&A}
def trim(G,n,test=bad):
 for i in range(n):
  G=prune(G)
 print("after",n,"trims:",sum(map(len,G.values())),"edges,",sum(test(s,t) for s in G for t in G[s]),"bad")
 return G

def clean(G,test=bad):
 assert G and all(not test(s,t) for s in G for t in G[s])

for depth,n in enumerate([2,4,4,3],1):
 if depth>1:G=extend(G)
 G=trim(G,n)
clean(G)
# previous aligned: X(i), Y(i-1) produce current lengths X(i),Y(i-1), at common P
# state e,f,k,l,w,P,prev kinds a,b, old Y length
G=defaultdict(set)
for e,f,k,l,w,p,a,b,v in product(B,B,B,B,A,A,B,B,A):
 if f-v+2 not in B:continue
 for h,j,u,q,r in product(B,B,A,A,A):
  if w==u or p==q:continue
  c=k+(w if e else u)-2;d=l+(w if f else u)-2
  if c not in B or d not in B:continue
  if (p if a else q)!=2+h-e or (p if b else q)!=v:continue
  for t in B:
   z=b+t-a
   if z in B:G[e,f,k,l,w,p,a,b,v].add((h,j,c,d,u,q,t,z,2+j-f))

# Y output one column later equals X output here
K={(s,o):{(t,t[2]-s[2]) for t in G[s] if t[1]!=s[0] and t[3]-s[3]==o} for s in G for o in [-1,0,1]}
test=lambda s,t:bad(s[0],t[0])
clean(trim(K,2,test),test)
# Or a further common symbol row
G=trim(G,4)
H=defaultdict(set)
for s in G:
 for t in G[s]:
  for w,u,k,l in product(A,A,B,B):
   if w==u:continue
   h=k+(w if s[2] else u)-2;j=l+(w if s[3] else u)-2
   if h in B and j in B:H[s+(w,k,l)].add(t+(u,h,j))
clean(trim(H,4))
