import json,collections as C,numpy as np
from pathlib import Path
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
D=Path(__file__).parent
q=json.load(open(D/'population_quotient.json'));g=json.load(open(D/'polynomial_feedback_matrix.json'));E=[{int(j):int(k) for j,k in r.items()} for r in q['edges']];n=len(E)
R=g['retained'];I=set(g['elimination_order']);core=set(g['core']);assert set(R).isdisjoint(I) and set(R)|I==core
# Independently establish largest SCC, other SCC growth <=1 and reachable root.
r=[i for i,d in enumerate(E) for j in d];c=[j for d in E for j in d];M=csr_matrix(([1]*len(r),(r,c)),shape=(n,n));_,lab=connected_components(M,directed=True,connection='strong');cnt=C.Counter(lab);assert core=={i for i,l in enumerate(lab) if l==cnt.most_common(1)[0][0]};assert all(sum(k for j,k in E[i].items() if lab[i]==lab[j])<=1 for i in range(n) if i not in core)
seen={0};queue=[0]
for i in queue:
 for j in E[i]:
  if j not in seen:seen.add(j);queue.append(j)
assert len(seen)==n
# Acyclicity, independently from elimination order.
deg={i:0 for i in I}
for i in I:
 for j in E[i]:
  if j in I:deg[j]+=1
order=sorted(i for i in I if deg[i]==0)
for i in order:
 for j in E[i]:
  if j in I:
   deg[j]-=1
   if not deg[j]:order.append(j)
assert len(order)==len(I)
print('DAG verified',len(I),'retained',len(R),'other SCC internal row sums <=1',flush=True)
# Count ALL paths from each retained vertex, terminating at first retained vertex.
# Python integers first, then int64 coefficient propagation with a rigorous bound.
ix={i:k for k,i in enumerate(sorted(core))};rs={i:k for k,i in enumerate(R)}
Dmax=max(a for row in g['rows'] for p in row.values() for a,k in p)
max_paths=0;max_deg=0
for si,s in enumerate(R):
 totals=C.Counter();longest={}
 for j,k in E[s].items():
  if j in core:totals[j]+=k;longest[j]=1
 for i in order:
  if not totals[i]:continue
  for j,k in E[i].items():
   if j in core:totals[j]+=totals[i]*k;longest[j]=max(longest.get(j,0),longest[i]+1)
 bound=max(totals.values());max_paths=max(max_paths,bound);assert bound<2**63
 for j in R:max_deg=max(max_deg,longest.get(j,0))
 assert max_deg<=Dmax
 a=np.zeros((len(core),Dmax+1),dtype=np.int64)
 for j,k in E[s].items():
  if j in core:a[ix[j],1]+=k
 for i in order:
  if not totals[i]:continue
  for j,k in E[i].items():
   if j in core:a[ix[j],1:]+=k*a[ix[i],:-1]
 for j in R:
  expected=np.zeros(Dmax+1,dtype=np.int64)
  for d,k in g['rows'][si].get(str(rs[j]),[]):expected[d]=k
  assert np.array_equal(expected,a[ix[j]]),(s,j)
 if (si+1)%25==0:print('rows checked',si+1,flush=True)
print('all',len(R)**2,'entries verified; exact max path sum bound',max_paths,'longest path',max_deg,flush=True)
# Independent numeric Perron check via iteration on the original core (not a proof of prior algebraic factorization)
x=np.ones(n);x[[i for i in range(n) if i not in core]]=0;A=csr_matrix(([E[i][j] for i,j in zip(r,c)],(r,c)),shape=(n,n))
for t in range(2000):
 y=A@x;y[[i for i in range(n) if i not in core]]=0;rho=max(y);x=y/rho
rat=(A@x)[list(core)]/x[list(core)];print('numeric Collatz bounds',min(rat),max(rat),flush=True)
