from explore import step
from collections import Counter,deque
from pathlib import Path
import json,csv
D=Path(__file__).parent

def period(p):
 p=tuple(p)
 for n in range(1,len(p)+1):
  if len(p)%n==0 and p[:n]*(len(p)//n)==p:return p[:n]
def rotate(p):return p[1:]+p[:1]
class Grammar:
 def __init__(self,s):
  self.s=s;self.lib=[]
  for l,r,p in json.load(open(D/f'library{s}.json')):
   lb=bytes([l]) if s==1 else bytes(l);rb=bytes(r)
   L=(0,) if s==1 else period(z[0] for z in p)
   R=period(z[0 if s==1 else 1] for z in p)
   self.lib.append((lb+rb,len(lb),L,R))
 def split(self,a,L,R):
  cuts={}
  for w,k,l,r in self.lib:
   i=a.find(w)
   while i>=0:
    j=i+k
    if j in cuts:
     assert cuts[j]==(l,r), (self.s,j,cuts[j],(l,r))
    cuts[j]=(l,r);i=a.find(w,i+1)
  start=0;out=[]
  for j,(l,r) in sorted(cuts.items()):
   out.append((a[start:j],L,r));start=j;L=l
  out.append((a[start:],L,R));return out
 def advance(self,z):
  a,L,R=z;b=bytes(step(a,self.s,L[0],R[0]));return self.split(b,rotate(L),rotate(R))
 def verify(self,n):
  actual=(1,);m=Counter({(b'\x01',(0,),(0,)):1})
  for t in range(n+1):
   assert len(actual)==sum(len(z[0])*c for z,c in m.items()), (self.s,t)
   if t==n:break
   actual=step(actual,self.s);o=Counter()
   for z,c in m.items():
    for x in self.advance(z):o[x]+=c
   m=o
  print('verified',self.s,n,'distinct',len(m),flush=True)
 def graph(self,limit=50000,maxlen=12000):
  root=(b'\x01',(0,),(0,));ids={root:0};states=[root];edges=[];i=0
  while i<len(states) and i<limit:
   z=states[i]
   if len(z[0])>maxlen: edges.append(None);i+=1;continue
   ch=Counter(self.advance(z));row={}
   for x,c in ch.items():
    if x not in ids:ids[x]=len(states);states.append(x)
    row[ids[x]]=c
   edges.append(row);i+=1
  edges.extend([None]*(len(states)-len(edges)))
  print('graph',self.s,len(states),'processed',sum(e is not None for e in edges),'frontier',sum(e is None for e in edges),flush=True)
  import scipy.sparse as sp
  import numpy as np
  from scipy.sparse.csgraph import connected_components
  ii=[];jj=[];vv=[]
  for a,e in enumerate(edges):
   if e:
    for b,c in e.items():ii.append(a);jj.append(b);vv.append(c)
  M=sp.csr_matrix((vv,(ii,jj)),shape=(len(states),len(states)))
  n,labels=connected_components(M,directed=True,connection='strong');sizes=Counter(labels);recur=[]
  for a,k in sizes.items():
   ix=np.where(labels==a)[0]
   if k>1 or M[ix[0],ix[0]]:
    block=M[ix][:,ix].astype(float);rho=max(abs(np.linalg.eigvals(block.toarray()))) if k<40 else float(sp.linalg.eigs(block,k=1,which="LM",return_eigenvectors=False,maxiter=10000)[0].real)
    recur.append((float(rho),k,[int(x) for x in ix]))
  recur.sort(reverse=True)
  print('recurrent',[(rho,k) for rho,k,_ in recur[:15]],flush=True)
  with open(D/f'graph{self.s}.json','w') as f:json.dump({'states':[[list(a),L,R] for a,L,R in states],'edges':edges,'scc':recur},f,separators=(',',':'))
if __name__=='__main__':
 for s in [1,2]:
  g=Grammar(s);g.graph()
