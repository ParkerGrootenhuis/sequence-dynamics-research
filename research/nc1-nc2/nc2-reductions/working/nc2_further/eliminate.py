import json,heapq,collections as C,sys
from pathlib import Path
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
D=Path(__file__).parent
source=Path(sys.argv[1]) if len(sys.argv)>1 else D.parent/'nc2_simplification/local_population_quotient.json'
g=json.load(open(source));E=[{int(j):int(k) for j,k in r.items()} for r in g['edges']];n=len(E)
r=[i for i,d in enumerate(E) for j in d];c=[j for d in E for j in d];M=csr_matrix(([1]*len(r),(r,c)),shape=(n,n));_,labels=connected_components(M,directed=True,connection='strong');counts=C.Counter(labels);core=set(i for i,l in enumerate(labels) if l==counts.most_common(1)[0][0]);print('largest SCC',len(core),'other sizes',C.Counter(counts.values()),flush=True)
# eliminate loop-free states, weighting every length by exact multiplicity
out={i:{j:{1:k} for j,k in E[i].items() if j in core} for i in core};inc={i:set() for i in core}
for i,row in out.items():
 for j in row:inc[j].add(i)
h=[];alive=set(core)
def score(i):return (len(inc[i])*len(out[i])-len(inc[i])-len(out[i]),len(inc[i])*len(out[i]),i)
def push(i):
 if i in alive and i not in out[i]:heapq.heappush(h,score(i))
for i in sorted(core):push(i)
order=[]
while h:
 s=heapq.heappop(h);v=s[-1]
 if v not in alive or v in out[v] or s!=score(v):continue
 pred=sorted(inc[v]);succ=sorted(out[v]);order.append(v);alive.remove(v)
 for i in pred:
  p=out[i].pop(v)
  for j in succ:
   if j not in out[i]:out[i][j]={};inc[j].add(i)
   target=out[i][j]
   for a,x in p.items():
    for b,y in out[v][j].items():target[a+b]=target.get(a+b,0)+x*y
 for j in succ:inc[j].remove(v)
 del out[v];del inc[v]
 for i in sorted(set(pred+succ)):push(i)
 if len(order)%500==0:print('eliminated',len(order),'remaining',len(alive),flush=True)
ids={i:k for k,i in enumerate(sorted(alive))};rows=[{str(ids[j]):sorted(p.items()) for j,p in sorted(out[i].items())} for i in sorted(alive)]
print('final',len(alive),'eliminated',len(order),'entries',sum(len(r) for r in rows),'monomials',sum(len(p) for r in rows for p in r.values()),'max degree',max(a for r in rows for p in r.values() for a,k in p),'max multiplicity',max(k for r in rows for p in r.values() for a,k in p),flush=True)
json.dump({'source':source.name,'core':sorted(core),'elimination_order':order,'retained':sorted(alive),'rows':rows},open(D/'polynomial_feedback_matrix.json','w'),separators=(',',':'))
