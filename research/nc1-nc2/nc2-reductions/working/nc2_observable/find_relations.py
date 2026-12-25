import json,numpy as np, collections as C,time
from pathlib import Path
D=Path(__file__).parent
p=json.load(open(D.parent/'nc2_next/positive_tail_population.json'));n=len(p['edges']);A=[{int(j):k for j,k in r.items()} for r in p['edges']];w=p['weights'];s=[p['initial'].get(str(i),0) for i in range(n)]
def trans(A):
 T=[{} for r in A]
 for i,r in enumerate(A):
  for j,k in r.items():T[j][i]=k
 return T
for tag,M,init in [('right',A,s),('left',trans(A),w)]:
 h=np.load(D/(tag+'_hist.npy'));rng=np.random.default_rng(456);f=h@rng.integers(0,2**64,size=h.shape[1],dtype=np.uint64)
 T=trans(M); cand=[]
 for i,c in enumerate(T):
  if not c:continue
  rows=sorted((k for k in c if k!=i),key=lambda k:len(M[k]))
  if not rows:continue
  for j in M[rows[0]]:
   if j==i or init[j]<init[i]:continue
   if all(M[k].get(j,0)>=c[k] for k in rows):cand.append((i,j))
 print(tag,'dominated',len(cand),flush=True)
 target=C.defaultdict(list)
 for i,j in cand:target[int(f[i]+f[j])].append((i,j))
 out=[]
 for k in range(n):
  for l,val in enumerate(f[k:]+f[k],k):
   if int(val) in target:
    for i,j in target[int(val)]:
     if len({i,j,k,l})<4 and (i in (k,l) or j in (k,l)):continue
     if np.array_equal(h[i]+h[j],h[k]+h[l]):out.append((i,j,k,l))
 print(tag,'relations',len(out),out[:50],flush=True);json.dump(out,open(D/(tag+'_signed_pairs.json'),'w'))
