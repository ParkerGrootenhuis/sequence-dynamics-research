import json,collections as C,itertools,numpy as np
from pathlib import Path
D=Path(__file__).parent;p=json.load(open(D.parent/'nc2_next/positive_tail_population.json'));e=json.load(open(D/'eigenvectors.json'));n=len(p['edges']);A=[{int(j):k for j,k in r.items()} for r in p['edges']];w=p['weights'];s=[p['initial'].get(str(i),0) for i in range(n)]
def trans(A):
 T=[{} for _ in A]
 for i,r in enumerate(A):
  for j,k in r.items():T[j][i]=k
 return T
def candidates(vecs):
 V=[np.array(x) for x in vecs]
 for v in V:yield v
 for x,y in itertools.combinations(V,2):
  for k in [1,-1,2,-2]:yield x+k*y

def tryelim(M,vec,output,positive):
 res=[]
 for x in vec:
  for i in np.flatnonzero(abs(x)==1):
   k=int(x[i]);other=np.flatnonzero(x*k>0);row=M[i];ok=True
   for j in other:
    if j==i:continue
    z=int(x[j])*k
    if output[j]-z*output[i] < positive or any(M[j].get(h,0)<z*v for h,v in row.items() if h!=i):ok=False;break
   if ok:res.append((i,x.tolist()))
 return res
for side,M,output,positive in [('right',A,w,1),('left',trans(A),s,0)]:
 vs=e[side+'_0'];r=tryelim(M,candidates(vs),output,positive);print(side,'zero',len(r),[i for i,x in r][:40]);json.dump(r,open(D/(side+'_elim.json'),'w'))
# nonzero eigenvectors with s dot 0
v=e['right_1'];d=[sum(a*b for a,b in zip(x,s)) for x in v];vs=[]
for i,j in itertools.combinations(range(len(v)),2):vs.append((np.array(v[i])*d[j]-np.array(v[j])*d[i]).tolist())
r=tryelim(A,candidates(vs),w,1);print('nonzero',len(r),[i for i,x in r][:40]);json.dump(r,open(D/'nonzero_elim.json','w'))
