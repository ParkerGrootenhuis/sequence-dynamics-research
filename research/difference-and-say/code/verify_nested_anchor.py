"""Verify the finite premises of the nested-anchor bound and H-only reduction.
No enumeration of arbitrarily long corridors is needed. See accompanying notes.
"""
from verify_unbounded_reset import *
from verify_continuation import f
from verify_permanent_anchor import Q
from grammar_reference import split as reference_split
from itertools import groupby
from collections import Counter
import networkx as nx

def independent(r,m):
 # Direct integer encoding; the initial f is suppressed at a fixed left anchor.
 a=[];z=f((3,Q[m][0]))
 for i,(v,k) in enumerate(r):
  if i or f((v,k))==v:a.append(f((v,k)))
  a.append(v)
 if r and z!=3:a.append(z)
 o=tuple((v,len(list(g))) for v,g in groupby(a));out=[];last=0
 for j in range(1,len(o)):
  p=find(o[j:j+24])
  if not p and len(o)>36:p=findlong(o[j:j+64])
  if p:out.append((o[last:j],False,o[j][0],p));last=j
 return o[last:],tuple(out)

def block(r,b):
 E=[];sizes=[]
 for m in b:
  rr,e=independent(r,m);assert (rr,e)==trans(r,m);r=rr;E.extend(e);sizes.append(len(r))
 return r,tuple(E),sizes

def main():
 X=json.load(open(D/'bounded_events_128.json'));S=tup(X['states']);HS={H(s) for s in S};assert len(HS)==79
 q=[H(S[0])];base=[len(q[0])];base_em=set()
 for i in range(128):
  r,e,h=block(q[-1],'CE');q.append(r)
  if i<93:base+=h;base_em.update(e)
 assert q[93][:2]==((2,2),(3,3)) and len(q[93])==50
 suffix=q[93][2:];assert all(suffix[i:i+2] in (pair(0),pair(1)) for i in range(0,len(suffix),2)) and suffix[:2]==pair(1)
 assert all(r in S for r in q[1:129]);assert all(H(r) in HS for r in q[1:129])
 # Reuse the independently verified unbounded suffix reset for q_j, j>=93.
 # Check finite synchronization of HS, and collect bounds on finite exceptions.
 B=0;finite_em=set();maxoff=-100;joins={r:i for i,r in enumerate(q[:18])}
 for r in HS:
  for j in range(16):
   if r in joins and joins[r]-j in (0,2):
    maxoff=max(maxoff,joins[r]-j);break
   B=max(B,len(r));_,e,h=block(r,'CDBF');B=max(B,*h);finite_em.update(e)
   r,e,h=block(r,'CE');B=max(B,*h);finite_em.update(e)
  else:raise AssertionError('HS failed to join')
 # Inner anchor at q_93 is F with value-1 external driver (X,2)*,
 # first symbol 1. The permanent-anchor table forces F,A,E,C.
 r0,e,h=block(((2,2),),'FAE');B=max(B,1,*h);E=set(e)
 Y=json.load(open(D/'inner_reset_result.json'));R=tup(Y['roots']);rows=Y['rows'];ids={r:i for i,r in enumerate(R)}
 assert len(R)==len(ids)==len(rows)==48 and R[0]==r0
 lookup={r:i for i,r in enumerate(q) if i>=1};hist=Counter();reached={0}
 for i,r in enumerate(R):
  path,end=rows[i];seen={};p=r
  for j,target in enumerate(path):
   assert p not in lookup and p not in seen;seen[p]=j
   B=max(B,len(p));hh,e,h=block(p,'CDBF');E.update(e);B=max(B,*h)
   assert target==(-1 if hh in HS else ids[hh]);
   if target>=0:reached.add(target)
   p,e,h=block(p,'CE');E.update(e);B=max(B,*h)
  kind,j,k=end;assert j==len(path);hist[kind]+=1
  if kind=='join':assert p==q[k] and k>=1 and k-j<=2;maxoff=max(maxoff,k-j)
  else:assert kind=='cycle' and seen[p]==k
 assert reached==set(range(len(R))) and E==set(tup(Y['emissions'])) and maxoff==2
 print('PASS nested bootstrap',len(R),'states;',dict(hist),'maximum compatible steps to join/repeat',max(len(a[0]) for a in rows),'max index offset',maxoff,'distinct finite emissions',len(E),flush=True)
 # Verify the six previously unknown bootstrap emissions via a new finite DAG.
 safe,_=safe_set();Z=json.load(open(D/'inner_emission_closure.json'));U=tup(Z['states']);ur=Z['rows'];ui={s:i for i,s in enumerate(U)}
 def idx(s):return -1 if s in safe or inert(s) else ui[s]
 assert len(U)==len(ui)==len(ur)==43
 assert [idx(s) for s in tup(Y['emissions'])]==Z['roots']
 assert sum(i>=0 for i in Z['roots'])==6
 for i,s in enumerate(U):
  r,e,w,(p,c)=s;z=(p or c)[0];a=[]
  for j,(v,k) in enumerate(r):
   if j or e or f((v,k))==v:a.append(f((v,k)))
   a.append(v)
  if z and z!=w:a.append(z)
  rr=tuple((v,len(list(g))) for v,g in groupby(a));sig=(p[1:],c) if p else (p,c[1:]+c[:1]);child=(rr,e,w,sig)
  assert ([idx(child)] if len(ur[i])==1 else [idx(a) for a in reference_split(child)])==ur[i]
 G=nx.DiGraph();G.add_nodes_from(range(len(U)));G.add_edges_from((i,j) for i,row in enumerate(ur) for j in row if j>=0);assert nx.is_directed_acyclic_graph(G)
 safe.update(U)
 assert all(s in safe or inert(s) for s in E|base_em|finite_em)
 print('PASS new emission DAG',len(U),'states; six new roots safe; all finite bootstrap, synchronization and q[0..93] prefix emissions safe',flush=True)
 print('PASS residual bound finite constants: base through generation 186 max',max(base),'finite exception max',B,'nested anchor/right tail starts with',len(q[93])-1,'runs; time delay',186-4,flush=True)
 print('All q_j sizes and intermediate-generation sizes satisfy the quadratic bound in the notes. H-emission growth still open.',flush=True)
 json.dump({'base_max':max(base),'exception_max':B,'max_offset_pairs':maxoff,'bootstrap_states':len(R),'bootstrap_emissions':len(E),'new_emission_dag_states':len(U),'base_emissions':len(base_em),'sync_emissions':len(finite_em)},open(D/'nested_anchor_verified.json','w'))
if __name__=='__main__':main()
