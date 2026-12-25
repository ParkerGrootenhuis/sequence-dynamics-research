import numpy as np,json,time
from scipy.sparse import csr_matrix
from pathlib import Path
D=Path(__file__).parent;p=json.load(open(D.parent/'nc2_next/positive_tail_population.json'));n=len(p['edges']);prime=65521
x,y,v=zip(*[(i,int(j),k) for i,r in enumerate(p['edges']) for j,k in r.items()]);M=csr_matrix((np.array(v,dtype=np.int64),(x,y)),shape=(n,n));rng=np.random.default_rng(345)
s=np.array([p['initial'].get(str(i),0)%prime for i in range(n)],dtype=np.int64);w=np.array([x%prime for x in p['weights']],dtype=np.int64);sr=rng.integers(0,prime,n);wr=rng.integers(0,prime,n)
def bm(a):
 N=len(a);C=np.zeros(N+1,dtype=np.int64);B=C.copy();C[0]=B[0]=1;L=0;m=1;b=1
 for k in range(N):
  d=int(np.dot(C[:L+1],a[k-L:k+1][::-1])%prime)
  if d==0:m+=1;continue
  T=C.copy();C[m:]=(C[m:]-d*pow(b,-1,prime)%prime*B[:N+1-m])%prime
  if 2*L<=k:L=k+1-L;B=T;b=d;m=1
  else:m+=1
 return C[:L+1].tolist()
results={}
for name,a in [('w',w),('random',wr)]:
 out=[[],[]]
 for t in range(2*n+20):
  out[0].append(s@a%prime);out[1].append(sr@a%prime);a=M@a%prime
 for label,seq in zip(['s','random'],out):
  pol=bm(np.array(seq));z=0
  while pol[-1]==0:z+=1;pol.pop()
  print(label,name,'degree',len(pol)-1+z,'nonzero',len(pol)-1,'zero',z,flush=True);results[label+'_'+name]=dict(poly=pol,zero=z)
json.dump(dict(prime=prime,results=results),open(D/'spectral_probe.json','w'))
