import json,itertools,numpy as np,math
from pathlib import Path
D=Path(__file__).parent;p=json.load(open(D.parent/'nc2_next/positive_tail_population.json'));e=json.load(open(D/'eigenvectors.json'));n=len(p['edges']);A=[{int(j):k for j,k in r.items()} for r in p['edges']];w=p['weights'];s=np.array([p['initial'].get(str(i),0) for i in range(n)]);V=np.array(e['right_1']);ds=V@s
print('dots',ds)
res=[];nontrivial=[]
for c in itertools.product(range(-5,6),repeat=4):
 if not any(c) or np.dot(c,ds) or math.gcd(*c)!=1:continue
 x=np.array(c)@V;neg=np.flatnonzero(x<0);pos=np.flatnonzero(x>0)
 vals=[]
 for sign,S in [(1,neg),(-1,pos)]:
  if not len(S):continue
  r=min(S,key=lambda i:len(A[i]));cand=[j for j,k in A[r].items() if k>=abs(x[r])]
  for j in cand:
   if all(A[i].get(j,0)>=abs(x[i]) for i in S):
    vals.append((j,sign,int(x[j])))
    if sign*x[j]==-1:res.append((c,j,sign))
 if vals:nontrivial.append((c,vals))
print('nontrivial',len(nontrivial),'kill',res[:10]);json.dump(dict(nontrivial=nontrivial,kills=res),open(D/'rankone.json','w'))
