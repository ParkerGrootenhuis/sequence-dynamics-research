import json,collections as C,csv,sys
from pathlib import Path
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
D=Path(__file__).parent

def read(p):return json.load(open(D/p))
def rows(x):return [{int(j):int(k) for j,k in r.items()} for r in x]
def step(count,A):
 q=C.Counter()
 for i,k in count.items():
  for j,m in A[i].items():q[j]+=k*m
 return dict(q)
def weight(count,w):return sum(k*w[i] for i,k in count.items())

g=read('population_quotient.json');A=rows(g['edges']);w=g['weights'];s={0:1};F=read('positive_extended_factorization.json');original=A;original_w=w;prefix=[]
assert len(F['factors'])==F['shift']
for h,f in enumerate(F['factors']):
 U,V=rows(f['U']),rows(f['V']);assert len(U)==len(A);assert all(0<=j<len(V) and k>0 for r in U for j,k in r.items());assert all(0<=j<len(A) and k>0 for r in V for j,k in r.items())
 # Reconstruct every row of A by applying the two rectangular maps to a unit vector.
 for i,r in enumerate(A):assert step(U[i],V)==r,(h,i)
 prefix.append(weight(s,w));s=step(s,U);w=[weight(r,w) for r in V];A=[step(r,U) for r in V]
 assert all(x>0 for x in w)
assert A==rows(F['edges']) and w==F['weights'] and s=={int(i):k for i,k in F['initial'].items()} and prefix==F['prefix']
print('verified all',len(F['factors']),'exact integer factorizations, prefix, initial and output transforms',flush=True)
# Add a finite prefix chain to get a single autonomous positive weighted grammar from generation zero.
h=len(prefix);n=len(A);B=[{i+1:1} for i in range(h-1)]+[{h+i:k for i,k in s.items()}]+[{h+j:k for j,k in r.items()} for r in A];W=prefix+w
assert len(B)==h+n
seen={0};q=[0]
for i in q:
 for j in B[i]:
  if j not in seen:seen.add(j);q.append(j)
print('full grammar',len(B),'reachable',len(seen),'tail',n,'prefix',h,'edges',sum(map(len,B)),flush=True)
assert len(seen)==len(B)
x={0:1};y={0:1};out=[]
for t in range(401):
 v=weight(x,original_w);assert weight(y,W)==v,(t,v);out.append(v);x=step(x,original);y=step(y,B)
print('independent exact counts 0..400 agree',flush=True)
json.dump({'weights':W,'edges':B,'initial':{0:1},'prefix_length':h},open(D/'positive_full_population.json','w'),separators=(',',':'))
json.dump({'weights':w,'edges':A,'initial':s,'start_generation':h},open(D/'positive_tail_population.json','w'),separators=(',',':'))
with open(D/'populations_0_400.csv','w') as f:
 p=csv.writer(f);p.writerow(['generation','population']);p.writerows(enumerate(out))
# Independent FVS certificate verification on the new quotient.
c=read('feedback_certificate.json');assert c['source']=='population_quotient.json';E=original;N=len(E);rr=[i for i,d in enumerate(E) for j in d];cc=[j for d in E for j in d];_,labs=connected_components(csr_matrix(([1]*len(rr),(rr,cc)),shape=(N,N)),directed=True,connection='strong');label=C.Counter(labs).most_common(1)[0][0];core={i for i,k in enumerate(labs) if k==label};assert core==set(c['core']);assert all(sum(k for j,k in E[i].items() if labs[i]==labs[j])<=1 for i in range(N) if i not in core)
R=set(c['retained']);order=c['topological_order'];I=core-R;assert len(order)==len(I) and set(order)==I;pos={i:k for k,i in enumerate(order)};assert all(pos[i]<pos[j] for i in I for j in E[i] if j in I)
print('feedback certificate: core',len(core),'retained',len(R),'acyclic',len(I),flush=True)
# Exact sparse path circuit complexity: each vertex expression is evaluated once
# in reverse topological order; measure additions and maximum path length.
longest={i:0 for i in R};edgecount=0
for i in reversed(order):
 a=[j for j in E[i] if j in core];edgecount+=len(a);longest[i]=max((1+longest[j] for j in a),default=0)
maxpath=max(1+longest[j] for i in R for j in E[i] if j in core);edgecount+=sum(sum(j in core for j in E[i]) for i in R)
print('sparse circuit weighted edges',edgecount,'maximum first-return path length',maxpath,flush=True)
