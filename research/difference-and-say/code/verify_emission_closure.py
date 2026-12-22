"""Independent exact verification of the finite emitted-fragment extension.
Use original archived grammar for guarded cut certificates and direct run encoding
for every unsplit transition. No floating point, optimization or search cap.
"""
from pathlib import Path
import json,sys,collections,itertools
import networkx as nx
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D/'prior/core'))
from grammar_reference import split as reference_split

def tup(x):return tuple(tup(y) for y in x) if isinstance(x,list) else x
G=json.load(open(D/'continuation/graph.json'));S=tup(G['states']);R=G['rows'];rev=[[] for s in S]
for i,row in enumerate(R):
 for j in row:rev[j].append(i)
# All states that can reach the one unexpanded non-inert frontier are excluded.
def inert(s):
 r,e,w,(p,c)=s
 return len(r)==1 and not e and set(p+c)<={r[0][0],w}
front=[i for i in range(len(R),len(S)) if not inert(S[i])];assert len(front)==1
anc=set(front);q=list(anc)
for i in q:
 for j in rev[i]:
  if j not in anc:anc.add(j);q.append(j)
safe=set(S)-{S[i] for i in anc}
assert all(inert(S[i]) for i in range(len(R),len(S)) if S[i] in safe)
X=json.load(open(D/'emission_extension_complete.json'));T=tup(X['states']);rows=[X['rows'][str(i)] for i in range(len(T))];ids={s:i for i,s in enumerate(T)}
assert len(ids)==len(T) and all(s not in safe and not inert(s) for s in T)
E=tup(json.load(open(D/'rightmost3_explore.json'))['unseen_emissions'])
def index(s):return -1 if s in safe or inert(s) else ids[s]
assert [index(s) for s in E]==X['roots']

def evolve(s):
 r,e,w,(p,c)=s;z=(p or c)[0];a=[]
 for i,(v,k) in enumerate(r):
  f=1+abs(k-v)
  if i or e or f==v:a.append(f)
  a.append(v)
 if z and z!=w:a.append(z)
 rr=tuple((v,len(list(g))) for v,g in itertools.groupby(a))
 sig=(p[1:],c) if p else (p,c[1:]+c[:1])
 return rr,e,w,sig
single=multi=0
for i,s in enumerate(T):
 row=rows[i];a=evolve(s)
 if len(row)==1:
  assert index(a)==row[0],(i,s,a,row)
  single+=1
 else:
  assert [index(b) for b in reference_split(a)]==row,(i,s,a,row)
  multi+=1
 if (i+1)%5000==0:print('verified',i+1,'rows',flush=True)
print('PASS all',len(T),'rows:',single,'direct unsplit,',multi,'independent guarded or driven splits',flush=True)
H=nx.DiGraph();H.add_nodes_from(range(len(T)));H.add_edges_from((i,j) for i,row in enumerate(rows) for j in row if j>=0)
scc=list(nx.strongly_connected_components(H));cyclic=[c for c in scc if len(c)>1 or H.has_edge(next(iter(c)),next(iter(c)))];assert all(sum(j in c for j in rows[i])==1 for c in cyclic for i in c)
assert len(E)==493
print('PASS all',len(E),'emission roots covered;',X['roots'].count(-1),'direct safe/inert;',len(scc),'SCCs;',len(cyclic),'cyclic SCCs; no internal reproductive SCC',flush=True)
print('maximum new fragment runs',max(len(s[0]) for s in T),'maximum preperiod',max(len(s[3][0]) for s in T),'maximum period',max(len(s[3][1]) for s in T),flush=True)
# Every path leaves the new DAG in bounded time; count exits with multiplicity.
depth={-1:0};exits={-1:1}
for i in reversed(list(nx.topological_sort(H))):
 depth[i]=1+max(depth[j] for j in rows[i]);exits[i]=sum(exits[j] for j in rows[i])
assert max(depth.values())==max(depth[i] for i in X['roots'])==170
assert max(exits.values())==max(exits[i] for i in X['roots'])==429
print('PASS maximum steps to terminal safe/inert fragments 170; maximum terminal fragment multiplicity 429',flush=True)
