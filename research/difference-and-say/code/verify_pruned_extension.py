"""Verify the previous exploratory extension as a grammar with inert terminal leaves.
Inert leaves contribute one run forever, NOT a fixed integer length.
Requires inherited exact grammar verification for rows <30000.
"""
import sys,json
from pathlib import Path
from collections import Counter
D=Path(__file__).resolve().parent
P=Path(sys.argv[1]) if len(sys.argv)>1 else D/'prior/core'
sys.path.insert(0,str(P))
from grammar_reference import split,evolve

def tup(x):return tuple(tup(y) for y in x) if isinstance(x,list) else x
def inert(s):
 r,e,w,(p,c)=s
 return len(r)==1 and not e and set(p+c)<={r[0][0],w}
def check(old,ex):
 a=tup(old['states']);b=tup(ex['states']);m=len(old['rows']);n=len(ex['rows']);assert a==b[:len(a)] and old['rows']==ex['rows'][:m]
 dummy=(((1,1),),False,2,((),(2,)));ix=b.index(dummy);assert inert(dummy)
 for i in range(m,n):
  state=b[i];row=ex['rows'][i]
  if inert(state):assert all(inert(b[j]) for j in row);continue
  children=split(evolve(state));expected=[dummy if inert(x) else x for x in children];assert tuple(expected)==tuple(b[j] for j in row),(i,expected,row)
 active=[i for i in range(n,len(b)) if not inert(b[i])];assert len(active)==1
 # Use reachability, not merely newly created state IDs: new states can be safe.
 oldf=30026;f=active[0];rev=[[] for _ in b]
 adj=[([i] if inert(b[i]) else row) for i,row in enumerate(ex['rows'])]+[[] for _ in b[n:]]
 for i,row in enumerate(adj):
  for j in row:rev[j].append(i)
 anc={f};q=[f]
 for i in q:
  for j in rev[i]:
   if j not in anc:anc.add(j);q.append(j)
 assert 0 in anc and all(sum(j in anc for j in adj[i])==1 for i in anc-{f})
 path=[];cur=0
 while cur!=f:
  assert cur not in path;path.append(cur);cur=next(j for j in adj[cur] if j in anc)
 assert path[870]==oldf and set(path)|{f}==anc
 # New noninert rows outside the path must all drain into old safe states
 # or inert states. Verify by reverse topological elimination of new nodes.
 extra={i for i in range(m,n) if not inert(b[i]) and i not in anc}
 remaining={i:sum(j in extra for j in adj[i]) for i in extra};q=[i for i,k in remaining.items() if not k]
 for i in q:
  for j in rev[i]:
   if j in remaining:
    remaining[j]-=1
    if remaining[j]==0:q.append(j)
 assert len(q)==len(extra)
 assert all(j not in anc for i in extra for j in adj[i])
 path=path[870:];cur=f
 print('PASS pruned continuation',len(path),'generations, unique frontier state',cur,'at generation',870+len(path),'runs',len(b[cur][0]),'period',len(b[cur][3][1]))
 json.dump({'state_id':cur,'generation':870+len(path),'state':b[cur],'path':path},open(D/'active_frontier_extended.json','w'),indent=2)
if __name__=='__main__':check(json.load(open(P/'graph30000.json')),json.load(open(P/'frontier30300_exploratory.json')))
