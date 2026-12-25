import json,numpy as np, collections as C
from scipy.sparse import csr_matrix
from pathlib import Path
D=Path(__file__).parent
p=json.load(open(D.parent/'nc2_next/positive_tail_population.json'));n=len(p['edges']);A=[{int(j):k for j,k in r.items()} for r in p['edges']];w=p['weights'];s=[p['initial'].get(str(i),0) for i in range(n)]
x,y,v=zip(*[(i,j,k) for i,r in enumerate(A) for j,k in r.items()]);B=csr_matrix((np.array(v,dtype=np.uint64),(x,y)),shape=(n,n));rng=np.random.default_rng(882)
for tag,M,vec in [('right',B,w),('left',B.T.tocsr(),s)]:
 a=np.array(vec,dtype=np.uint64);f=np.zeros(n,dtype=np.uint64);hist=[]
 for t in range(128):
  hist.append(a.copy());f+=rng.integers(0,2**64,dtype=np.uint64)*a;a=M@a
 hist=np.array(hist).T;np.save(D/(tag+'_hist.npy'),hist)
 h={int(x):i for i,x in enumerate(f)};print(tag,'unique',len(h),'zero',sum(f==0));pairs=[]
 for i in range(n):
  for j,val in enumerate(f[i:]+f[i],i):
   k=h.get(int(val));
   if k is not None and k not in (i,j) and np.array_equal(hist[i]+hist[j],hist[k]):pairs.append((k,i,j))
 print('additive',len(pairs),pairs[:40]);json.dump(pairs,open(D/(tag+'_pairs.json'),'w'))
