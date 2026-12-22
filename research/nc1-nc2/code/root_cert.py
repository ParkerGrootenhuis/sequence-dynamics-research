import json,csv, fractions,math
from pathlib import Path
from collections import Counter
import numpy as np
import scipy.sparse as sp
from scipy.sparse.csgraph import connected_components
from scipy.sparse.linalg import eigs
D=Path(__file__).parent
for s in (1,2):
 d=json.load(open(D/f'graph{s}.json'));n=len(d['states']);e=d['edges'];ii=[];jj=[];vv=[]
 for a,r in enumerate(e):
  for b,c in r.items():ii.append(a);jj.append(int(b));vv.append(c)
 M=sp.csr_matrix((vv,(ii,jj)),shape=(n,n));nsc,labels=connected_components(M,directed=True,connection='strong');sizes=Counter(labels);ix=sorted(d['scc'][0][2]);assert set(ix)==set(np.where(labels==labels[ix[0]])[0]);X=M[ix][:,ix];lam,vec=eigs(X.astype(float),k=1,which='LM',tol=1e-14,maxiter=10000);v=abs(vec[:,0].real);v=[int(round(x/v.max()*10**18)) for x in v];assert min(v)>0
 rows=[sum(int(X.data[j])*v[X.indices[j]] for j in range(X.indptr[i],X.indptr[i+1])) for i in range(len(v))]
 from fractions import Fraction as F
 lo=min(F(a,b) for a,b in zip(rows,v));hi=max(F(a,b) for a,b in zip(rows,v));p=10**12;L=(lo*p).__floor__();U=(hi*p).__ceil__();assert 1<L/p<=U/p<2
 others=[]
 for c,k in sizes.items():
  if c==labels[ix[0]]:continue
  I=np.where(labels==c)[0];B=M[I][:,I];mx=int(B.sum(axis=1).max());assert mx<=1
  others.append((int(k),mx))
 print(s,'bracket',L,U,'scale',p,'other SCCs',Counter(others),'minv',min(v),'maxv',max(v),flush=True)
 # exact verify using integer arithmetic
 assert all(L*b<=p*a<=U*b for a,b in zip(rows,v))
 with open(D/f'root_cert{s}.json','w') as f:json.dump({'state_ids':ix,'integer_vector':v,'lower_numerator':L,'upper_numerator':U,'denominator':p,'other_scc_maxrow':1},f)
 # exact population from graph through archived range
 a=[0]*n;a[0]=1;lens=[len(z[0]) for z in d['states']];rowsout=[]
 for t in range(201):
  N=sum(x*y for x,y in zip(a,lens));rowsout.append((t,N));b=[0]*n
  for i,x in enumerate(a):
   if x:
    for j,c in e[i].items():b[int(j)]+=x*c
  a=b
 old=list(csv.DictReader(open(D/'prior_population.csv')))
 for r in old:
  if int(r['variant'])==s:assert rowsout[int(r['generation'])][1]==int(r['population'])
 print('matched archive; gen100',rowsout[100][1], 'gen200',rowsout[200][1],flush=True)
 with open(D/f'population{s}.csv','w') as f:
  w=csv.writer(f);w.writerow(['generation','population']);w.writerows(rowsout)
