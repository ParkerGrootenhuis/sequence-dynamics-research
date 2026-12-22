"""Finite proof for the bounded-compatible-gap E0 subclass.
Independent direct integer updates for prefix graph and DAG, anchored updates
for cell records. No assertion about arbitrary gap lengths.
"""
from verify_corridor_signal_closure import *
from verify_continuation import step,find,findlong,advance,norm
from itertools import groupby
from collections import Counter
from functools import lru_cache
import time
safe,_=safe_set()
for name in ('inner_emission_closure','corridor_signal_dag','prefix_cell_dag','three_tail_dag'):
 safe.update(tup(load(name+'.json')['states']))
X=load('terminal_prefix_graph.json');K=X['K'];S=tup(X['states']);rows=X['rows'];ids={s:i for i,s in enumerate(S)}
assert S[0]==(((2,2),),0,0) and len(S)==len(rows)==len(ids)
nexts=((1,2),(3,2),(3,2),(0,0));out=(1,2,2,2)
@lru_cache(None)
def one(r,z):
 a=[]
 for i,(v,k) in enumerate(r):
  if i or f((v,k))==v:a.append(f((v,k)))
  a.append(v)
 if z!=3:a.append(z)
 o=tuple((v,len(list(g))) for v,g in groupby(a));last=0;em=[]
 for j in range(1,len(o)):
  p=find(o[j:j+24])
  if not p and len(o)>36:p=findlong(o[j:j+64])
  if p:em.append((o[last:j],False,o[j][0],p));last=j
 return o[last:],tuple(em)
E=set();reach={0}
for i,(r,a,k) in enumerate(S):
 assert i in reach
 if a==0 or k<K:
  rr,e=one(r,out[a]);rr,g=one(rr,3);E.update(e+g)
  row=[ids[(rr,b,0 if a==0 else k+1)] for b in nexts[a]]
 else:row=[]
 assert row==rows[i];reach.update(row)
assert reach==set(range(len(S))) and E==set(tup(X['emissions']))
assert all(x in safe or inert(x) for x in E)
Z=[set() for _ in range(4)]
for a,j,s,*_ in load('three_tail_explore.json')['rows']:
 if a<4:Z[a].add(tup(s))
roots=sorted({(r,False,3,s) for r,a,k in S for s in Z[a]})
assert roots==list(tup(X['terminal_roots']))
print('PASS prefix graph',len(S),'states;',len({(r,a) for r,a,k in S}),'word/automaton pairs;',len(E),'safe emissions;',len(roots),'terminal roots; max even-time runs',max(len(r) for r,a,k in S),flush=True)
Y=load('terminal_cells.json');records={tup(k):tup(v) for k,v in Y['records']};assert len(records)==len(Y['records']) and not Y['fails']
E2=set();M=maxt=0
for i,(key,(out,em,m,t,P)) in enumerate(records.items()):
 r,w,sig=key;s=(r,False,w,sig);seen={};o=[];ee=[];mm=0
 while s not in seen:
  assert len(o)<t
  seen[s]=len(o);mm=max(mm,len(s[0]));o.append(f(s[0][0]));r,e,w,sig=s
  s,*other=reference_split((step(r,e,w,value(sig)),e,w,advance(sig)));ee.extend(other)
 a=seen[s];assert (norm(tuple(o[:a]),tuple(o[a:])),tuple(ee),mm,len(o),len(o)-a)==(out,em,m,t,P)
 E2.update(ee);M=max(M,m);maxt=max(maxt,t)
 if i%500==499:print('verified cells',i+1,flush=True)
assert E2==set(tup(Y['emissions']))
assert len(Y['rootrows'])==len(roots)
for (r,e,w,sig),row in zip(roots,tup(Y['rootrows'])):
 rr=[]
 for v,k in reversed(r):
  key=(((v,k),),w,sig);rr.append(key);sig=records[key][0];w=v
 assert tuple(rr)==row
print('PASS',len(records),'original-run cell computations covering all terminal roots;',len(E2),'emitted states; max tracked runs',M,'max steps',maxt,flush=True)
unknown=sorted(s for s in E2 if s not in safe and not inert(s));assert unknown==list(tup(Y['unknown']))
G=load('terminal_cells_dag.json');U=tup(G['states']);R=G['rows'];ui={s:i for i,s in enumerate(U)}
def idx(s):return -1 if s in safe or inert(s) else ui[s]
assert len(U)==len(R)==len(ui);assert [idx(s) for s in unknown]==G['roots']
for i,s in enumerate(U):assert [idx(x) for x in reference_split(direct(s))]==R[i]
g=nx.DiGraph();g.add_nodes_from(range(len(U)));g.add_edges_from((i,j) for i,row in enumerate(R) for j in row if j>=0);assert nx.is_directed_acyclic_graph(g)
depth={-1:0};mult={-1:1}
for i in reversed(list(nx.topological_sort(g))):depth[i]=1+max(depth[j] for j in R[i]);mult[i]=sum(mult[j] for j in R[i])
print('PASS',len(U),'new DAG states for',len(unknown),'new emissions; max depth',max(depth.values()),'max terminal multiplicity',max(mult.values()),flush=True)
print('CONCLUSION bounded-gap E0 subclass including every allowed terminal interruption is uniformly O(rho^t); unrestricted E2 remains open.',flush=True)
