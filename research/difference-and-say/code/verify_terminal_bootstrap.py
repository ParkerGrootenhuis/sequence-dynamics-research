"""Independent verification of all finite terminal interruptions before the
reference q93 join, or in the one repeating compatible orbit."""
from verify_corridor_signal_closure import *
from verify_continuation import step,advance,norm
from verify_nested_anchor import block
from collections import Counter
import time
safe,_=safe_set()
for name in ('inner_emission_closure','corridor_signal_dag','prefix_cell_dag','three_tail_dag','terminal_cells_dag'):safe.update(tup(load(name+'.json')['states']))
X=load('terminal_bootstrap.json');S=tup(load('bounded_events_128.json')['states']);V={H(r) for r in S};R=set(tup(load('inner_reset_result.json')['roots']));U=sorted(V|R);assert tuple(U)==tup(X['starts'])
q=H(S[0]);Q=[q]
for _ in range(93):Q.append(block(Q[-1],'CE')[0])
assert Q[93][:2]==((2,2),(3,3)) and len(Q[93])==50
W=set();joins=[];E0=set();E1=set();eligible=set()
for r in U:
 seen=set();p=r;k=0
 while p!=Q[93] and p not in seen:
  seen.add(p);W.add(p)
  if r in R or k>=1:eligible.add(p)
  p,e,h=block(p,'CE');E0.update(e);k+=1;assert k<120
 if p in seen:eligible.add(p)
 joins.append((r,k,p==Q[93]))
assert tuple(joins)==tup(X['joins']) and W==set(tup(X['words']))
assert all(k>=91 for r,k,b in joins if b)
for p in eligible:
 h,e,_=block(p,'CDBF');assert h in V or h in R;E1.update(e)
assert all(s in safe or inert(s) for s in E0|E1)
r0,em,_=block(((2,2),),'FAE');assert r0 in R and not em
print('PASS',len(U),'episode starts;',len(W),'finite T words;',len(eligible),'eligible finite H inputs;',len(E0|E1),'safe T/H emissions; min time to q93',2*min(k for r,k,b in joins if b),'; repeats',sum(not b for r,k,b in joins),flush=True)
Z=tuple(sorted({norm((3,)+tup(s)[0],tup(s)[1]) for a,j,s,*_ in load('three_tail_explore.json')['rows'] if a<4}));assert len(Z)==44
roots=sorted((r,False,3,z) for r in W for z in Z);assert tuple(roots)==tup(X['terminal_roots'])
Y=load('terminal_bootstrap_cells.json');assert Y['processed']==len(roots) and not Y['fails'];old={tup(k):tup(v) for k,v in load('terminal_cells.json')['records']};new={tup(k):tup(v) for k,v in Y['records']};assert len(new)==len(Y['records']) and not (old.keys()&new.keys());rec=old|new
M=maxt=0
for i,(key,(out,em,m,t,P)) in enumerate(new.items()):
 r,w,sig=key;s=(r,False,w,sig);seen={};o=[];ee=[];mm=0
 while s not in seen:
  assert len(o)<t
  seen[s]=len(o);mm=max(mm,len(s[0]));o.append(f(s[0][0]));r,e,w,sig=s
  s,*other=reference_split((step(r,e,w,value(sig)),e,w,advance(sig)));ee.extend(other)
 a=seen[s];assert (norm(tuple(o[:a]),tuple(o[a:])),tuple(ee),mm,len(o),len(o)-a)==(out,em,m,t,P)
 if i%1000==999:print('verified new cells',i+1,flush=True)
used=set();E=set()
for r,e,w,sig in roots:
 for v,k in reversed(r):
  key=(((v,k),),w,sig);o,em,m,t,P=rec[key];used.add(key);E.update(em);M=max(M,m);maxt=max(maxt,t);sig=o;w=v
assert used==set(tup(Y['used'])) and new.keys()==used-old.keys() and E==set(tup(Y['emissions']))
unknown=sorted(s for s in E if s not in safe and not inert(s));assert unknown==list(tup(Y['unknown']))
print('PASS',len(roots),'finite terminal roots,',len(used),'distinct cell computations,',len(new),'new;',len(E),'emissions;',len(unknown),'new roots; max cell runs',M,'max repeat time',maxt,flush=True)
G=load('terminal_bootstrap_dag.json');U=tup(G['states']);R=G['rows'];ui={s:i for i,s in enumerate(U)}
# The constructor used a smaller safe base than the cell classification,
# so some already-proved cells are expanded redundantly. Reconstruct that
# exact smaller base rather than collapsing them to -1.
dag_safe,_=safe_set()
for name in ('inner_emission_closure','corridor_signal_dag','prefix_cell_dag'):dag_safe.update(tup(load(name+'.json')['states']))
assert dag_safe<=safe and all(s not in dag_safe and not inert(s) for s in U)
def idx(s):return -1 if s in dag_safe or inert(s) else ui[s]
assert len(U)==len(R)==len(ui);assert [idx(s) for s in unknown]==G['roots']
for i,s in enumerate(U):assert [idx(x) for x in reference_split(direct(s))]==R[i]
g=nx.DiGraph();g.add_nodes_from(range(len(U)));g.add_edges_from((i,j) for i,row in enumerate(R) for j in row if j>=0);assert nx.is_directed_acyclic_graph(g)
depth={-1:0};mult={-1:1}
for i in reversed(list(nx.topological_sort(g))):depth[i]=1+max(depth[j] for j in R[i]);mult[i]=sum(mult[j] for j in R[i])
print('PASS',len(U),'new DAG states; max depth',max(depth.values()),'max terminal multiplicity',max(mult.values()),flush=True)
print('CONCLUSION all finite exceptional terminal interruptions uniformly O(rho^t).',flush=True)
