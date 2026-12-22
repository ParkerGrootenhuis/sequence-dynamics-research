from pathlib import Path
import json
from collections import Counter
import scipy.sparse as sp
from scipy.sparse.csgraph import connected_components
D=Path(__file__).parent
for s in (1,2):
 d=json.load(open(D/f'graph{s}.json'));c=json.load(open(D/f'root_cert{s}.json'));e=d['edges'];ix=c['state_ids'];v=dict(zip(ix,c['integer_vector']));assert all(x>0 for x in v.values());p,L,U=(c[k] for k in ('denominator','lower_numerator','upper_numerator'))
 for i in ix:
  a=sum(z*v[int(j)] for j,z in e[i].items() if int(j) in v);assert L*v[i]<=p*a<=U*v[i]
 ii=[];jj=[];vv=[]
 for i,r in enumerate(e):
  for j,z in r.items():ii.append(i);jj.append(int(j));vv.append(z)
 n=len(e);M=sp.csr_matrix((vv,(ii,jj)),shape=(n,n));k,l=connected_components(M,directed=True,connection='strong');assert set(ix)=={i for i in range(n) if l[i]==l[ix[0]]};assert all(sum(z for j,z in r.items() if l[i]==l[int(j)])<=1 for i,r in enumerate(e) if i not in v)
 print('PASS exact root bound',s,L,U,p)
