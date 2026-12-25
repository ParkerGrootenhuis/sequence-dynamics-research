import json,subprocess,collections as C, numpy as np,time
from pathlib import Path
D=Path(__file__).parent;p=json.load(open(D.parent/'nc2_next/positive_tail_population.json'));n=len(p['edges']);A=[{int(j):k for j,k in r.items()} for r in p['edges']];w=p['weights'];s=[p['initial'].get(str(i),0) for i in range(n)]
def trans(A):
 T=[{} for _ in A]
 for i,r in enumerate(A):
  for j,k in r.items():T[j][i]=k
 return T
def solve(M):
 edges=[(i,j,k) for i,r in enumerate(M) for j,k in r.items() if k];inp=f'{n} {len(edges)}\n'+'\n'.join(f'{i} {j} {k}' for i,j,k in edges)+'\n';out=subprocess.check_output([str(D/'null')],input=inp.encode());return [list(map(int,row.split())) for row in out.decode().splitlines()[1:]]
T=trans(A);allres={}
for side,M,vec in [('left',T,w),('right',A,s)]:
 for lam in [1,-1,0]:
  start=time.time();B=[dict(r) for r in M]
  for i in range(n):B[i][i]=B[i].get(i,0)-lam
  ns=solve(B);valid=[x for x in ns if all(sum(k*x[j] for j,k in r.items())==lam*x[i] for i,r in enumerate(M))];print(side,lam,'null',len(ns),'exact',len(valid),'supports',[sum(v!=0 for v in x) for x in valid][:50],'orthogonal',sum(sum(xi*vi for xi,vi in zip(x,vec))==0 for x in valid),'time',time.time()-start,flush=True);allres[side+'_'+str(lam)]=valid
json.dump(allres,open(D/'eigenvectors.json','w'))
