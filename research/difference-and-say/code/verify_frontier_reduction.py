"""Exact graph-only checks for the one-active-frontier reduction.
Run the inherited verify_graph.py first to certify the grammar rows.
This script uses no numerical eigenvalue calculation or third-party packages.
"""
import json,sys
from pathlib import Path
from collections import Counter,deque
D=Path(__file__).resolve().parent
P=Path(sys.argv[1]) if len(sys.argv)>1 else D/'prior/core'
x=json.load(open(P/'graph30000.json'));s=x['states'];rows=x['rows'];m=len(rows);n=len(s)
core=set(json.load(open(P/'core_certificate.json'))['ids']);adj=rows+[[] for _ in range(n-m)];rev=[[] for _ in s]
for i,row in enumerate(adj):
 for j in row:assert 0<=j<n;rev[j].append(i)
def reach(start,edges):
 q=list(start);seen=set(q)
 for i in q:
  for j in edges[i]:
   if j not in seen:seen.add(j);q.append(j)
 return seen
assert len(reach([0],adj))==n
# Iterative Kosaraju; multiple arcs retained for the reproductive test.
seen=set();order=[]
for v in range(n):
 if v in seen:continue
 seen.add(v);stack=[(v,iter(adj[v]))]
 while stack:
  a,it=stack[-1];b=next(it,None)
  if b is None:order.append(a);stack.pop()
  elif b not in seen:seen.add(b);stack.append((b,iter(adj[b])))
label=[-1]*n;comps=[]
for v in reversed(order):
 if label[v]>=0:continue
 j=len(comps);q=[v];label[v]=j
 for a in q:
  for b in rev[a]:
   if label[b]<0:label[b]=j;q.append(b)
 comps.append(q)
ci=label[next(iter(core))];assert set(comps[ci])==core
branch=Counter();cyclic=set()
for i,row in enumerate(adj):
 k=sum(label[j]==label[i] for j in row)
 if k:cyclic.add(label[i])
 if k>1:branch[label[i]]+=1
assert set(branch)=={ci};assert all(sum(label[j]==label[i] for j in adj[i])==1 for c in cyclic-{ci} for i in comps[c])
print('PASS SCCs',len(comps),'cyclic',len(cyclic),'unique reproductive SCC size',len(core),'branching rows',branch[ci])
assert not (reach(core,adj)&set(range(m,n)))
print('PASS core forward closure:',len(reach(core,adj)),'known states, no unresolved states')
inert=[];active=[]
for i in range(m,n):
 r,e,w,(p,c)=s[i]
 if len(r)==1 and not e and set(p+c)<={r[0][0],w}:inert.append(i)
 else:active.append(i)
assert len(inert)==59 and active==[30026]
f=active[0];anc=reach([f],rev);assert 0 in anc and not (core&anc)
assert all(sum(j in anc for j in adj[i])==1 for i in anc-{f})
path=[];cur=0
while cur!=f:
 assert cur not in path;path.append(cur);cur=next(j for j in adj[cur] if j in anc)
assert len(path)==870 and len(anc)==871 and set(path)|{f}==anc
r,e,w,(p,c)=s[f];assert not e and not p and w==1 and len(c)==256 and set(c)=={1,2}
print('PASS unresolved inert',len(inert),'unique active',f,'generation',len(path),'runs',len(r),'driver period',len(c))
print('active runs',r,'external value',w,'signal',''.join(map(str,c)))
json.dump({'state_id':f,'generation':len(path),'state':s[f],'unique_path':path,'inert_frontier_ids':inert},open(D/'active_frontier_exact.json','w'),indent=2)
