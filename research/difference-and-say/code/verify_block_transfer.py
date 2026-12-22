"""Independent check: actual fixed 24-pair suffix, arbitrary terminal tail
from the original 44-state-dependent outputs, all 32 phases.  This certificate
is used in the delayed simultaneous induction, not in a gap-cutoff argument.
"""
from verify_corridor_signal_closure import *
from verify_continuation import step,find,findlong,advance,norm
from functools import lru_cache
from collections import Counter
safe,_=safe_set()
for name in ('inner_emission_closure','corridor_signal_dag','prefix_cell_dag','three_tail_dag','terminal_cells_dag'):safe.update(tup(load(name+'.json')['states']))
X=load('block_transfer_explore.json');Y=set(tup(load('corridor_signal_catalogue.json')['signals']));Z=sorted({norm((3,)+tup(s)[0],tup(s)[1]) for a,j,s,*_ in load('three_tail_explore.json')['rows'] if a<4});assert len(Z)==44 and tuple(Z)==tup(X['Z'])
# Independently reconstruct the 32 suffix phases by direct encoding, not XOR.
S=tup(load('bounded_events_128.json')['states']);q=H(S[0])
for _ in range(93):q=T(q)
assert q[:2]==((2,2),(3,3)) and len(q)==50
r=q[-48:];B=[];seen=set()
while r not in seen:
 seen.add(r);bits=tuple(2-r[i][1] for i in range(0,len(r),2));assert r==tuple(x for b in bits for x in pair(b));B.append(bits)
 for z in (3,2):r=direct((r,False,3,((z,),(2,))))[0]
assert len(B)==32 and tuple(B)==tup(X['bits'])
@lru_cache(None)
def anchored_cell(r,w,sig):
 s=(r,False,w,sig);seen={};out=[];em=[]
 while s not in seen:
  assert len(seen)<1000 and len(s[0])<=100
  seen[s]=len(out);out.append(f(s[0][0]));r,e,w,sig=s
  s,*others=reference_split((step(r,e,w,value(sig)),e,w,advance(sig)));em.extend(others)
 a=seen[s];return norm(tuple(out[:a]),tuple(out[a:])),tuple(em)
@lru_cache(None)
def anchored_transfer(b,sig):
 n,tail=normalize_compatible(sig);assert tail is not None
 r=pair(b);out=[]
 for _ in range(n):
  out.append(f(r[0]));r=step(r,False,1,value(sig));sig=advance(sig)
 assert r in (pair(0),pair(1)) and norm(*sig)==tail
 v,em=anchored_cell(r,1,tail)
 return norm(tuple(out)+v[0],v[1]),em
E=set();allY=set();outs=set();rows=[]
for i,z in enumerate(Z):
 for k,bits in enumerate(B):
  sig,em=anchored_cell(pair(bits[-1]),3,z);E.update(em);allY.add(normalize_compatible(sig)[1])
  for b in reversed(bits[:-1]):
   sig,em=anchored_transfer(b,sig);E.update(em);allY.add(normalize_compatible(sig)[1])
  o=normalize_compatible(sig)[1];assert o in Y;outs.add(o);rows.append((i,k,sig))
assert rows==list(tup(X['rows'])) and outs==set(tup(X['outputs'])) and allY==set(tup(X['allY'])) and not X['fails']
unknown=sorted(s for s in E if s not in safe and not inert(s));assert unknown==list(tup(X['unknown']))
print('PASS',len(rows),'whole-block transfers,',len(B),'actual phases,',len(Z),'terminal drivers,',len(outs),'normalized final outputs ALL in original Y; intermediate tails',len(allY),'new emissions',len(unknown),flush=True)
G=load('block_transfer_dag.json');U=tup(G['states']);R=G['rows'];ui={s:i for i,s in enumerate(U)}
def idx(s):return -1 if s in safe or inert(s) else ui[s]
assert len(U)==len(R)==len(ui);assert [idx(s) for s in unknown]==G['roots']
for i,s in enumerate(U):assert [idx(x) for x in reference_split(direct(s))]==R[i]
g=nx.DiGraph();g.add_nodes_from(range(len(U)));g.add_edges_from((i,j) for i,row in enumerate(R) for j in row if j>=0);assert nx.is_directed_acyclic_graph(g)
depth={-1:0};mult={-1:1}
for i in reversed(list(nx.topological_sort(g))):depth[i]=1+max(depth[j] for j in R[i]);mult[i]=sum(mult[j] for j in R[i])
print('PASS',len(U),'new DAG states, max depth',max(depth.values()),'max terminal multiplicity',max(mult.values()),flush=True)
print('CONCLUSION uniform rho envelope for all descendants of the 24-pair suffix during/after any terminal interruption in Z. Output remains in U+Y.',flush=True)
