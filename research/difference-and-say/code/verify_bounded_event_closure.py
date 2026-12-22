"""Check all 256 transitions per event word (K=128), their emitted fragments,
and replay the actual 100,000-event continuation using certified edges.
The construction used direct encoding; this verifier uses anchored run updates.
Event map arithmetic is checked by the defining cyclic difference identity.
"""
import json,time
from pathlib import Path
from functools import lru_cache
from collections import Counter
from verify_continuation import step,find,findlong,tup,inert
from verify_permanent_anchor import Q,classify
from verify_event_map import archive_events,event,rotate
D=Path(__file__).resolve().parent

def safe_set():
 G=json.load(open(D/'continuation/graph.json'));S=tup(G['states']);R=G['rows'];rev=[[] for s in S]
 for i,row in enumerate(R):
  for j in row:rev[j].append(i)
 front=[i for i in range(len(R),len(S)) if not inert(S[i])];assert len(front)==1
 anc=set(front);q=list(anc)
 for i in q:
  for j in rev[i]:
   if j not in anc:anc.add(j);q.append(j)
 return (set(S)-{S[i] for i in anc})|set(tup(json.load(open(D/'emission_extension_complete.json'))['states'])),S[front[0]]

@lru_cache(None)
def trans(r,m):
 z=1+abs(Q[m][0]-3);o=step(r,False,3,z) if r else ();em=[];last=0
 for j in range(1,len(o)):
  p=find(o[j:j+24])
  if not p and len(o)>36:p=findlong(o[j:j+64])
  if p:em.append((o[last:j],False,o[j][0],p));last=j
 return o[last:],tuple(em)

def checked_event(x,n):
 xx,nn,dt,k=event(x,n)
 assert nn in (n,2*n) and dt==4+2*k and k>=1
 y=rotate(xx,nn,-k);d=rotate(x,n,2)^((1<<n)-1)
 if nn==2*n:d|=d<<n
 assert y^rotate(y,nn,1)==d
 assert y&((1<<k)-1)==0 and (y>>k)&1
 assert rotate(xx,nn,nn//2)!=xx # minimal period for a power-of-two cycle
 return xx,nn,dt,k

def main():
 safe,front=safe_set();X=json.load(open(D/'bounded_events_128.json'));K=X['K'];assert K==128
 S=tup(X['states']);ids={r:i for i,r in enumerate(S)};assert len(ids)==len(S)==len(X['rows'])
 all_em=set();maxr=0;maxem=0;max3=0;meta={};all_interior=set()
 def advance_block(r,block):
  em=[];vis=[];sizes=[];n3=[]
  for m in block:
   vis.append((r,m));r,e=trans(r,m);em.extend(e);sizes.append(len(r));n3.append(sum(v==3 for v,k in r))
  return r,tuple(em),tuple(vis),tuple(sizes),tuple(n3)
 for i,r in enumerate(S):
  row=[];s,e0,v0,h0,g0=advance_block(r,'CDBF')
  for b in (0,1):
   q=s;e=e0;v=v0;h=h0;g=g0
   if b==0:
    q,ee,vv,hh,gg=advance_block(q,'AE');e+=ee;v+=vv;h+=hh;g+=gg
   for k in range(1,K+1):
    if b or k>1:
     q,ee,vv,hh,gg=advance_block(q,'CE');e+=ee;v+=vv;h+=hh;g+=gg
    row.append(ids[q]);meta[i,b,k]=(len(e),frozenset(e),frozenset(v),max(h),max(g))
    all_em.update(e);all_interior.update(v);maxr=max(maxr,max(h));max3=max(max3,max(g));maxem=max(maxem,len(e))
  assert row==X['rows'][i],i
 assert all_em==set(tup(X['emissions']));assert all(a in safe or inert(a) for a in all_em)
 print('PASS conditional graph:',len(S),'event states,',len(S)*2*K,'event edges,',len(all_em),'distinct safe emissions,',len(all_interior),'intermediate word/mode states, max residual runs',maxr,'max 3 runs',max3,'max emissions per event',maxem,flush=True)
 # Initial tail from archived generation 2187 to first event 2189.
 ev=archive_events();t,x,n=ev[-1];assert t==2179
 r=front[0][:-1];assert classify(front)=='C';xx,nn,dt,k=checked_event(x,n)
 block='CDBF'+('CE'*k if x&2 else 'AE'+'CE'*(k-1));assert t+dt==2189 and block[2187-t:]=='CE'
 r,e,vis,h,g=advance_block(r,block[2187-t:]);assert all(a in safe or inert(a) for a in e);i=ids[r]
 print('PASS initial bridge generation 2187 to 2189, event state',i,flush=True)
 t+=dt;x,n=xx,nn;E=set(e);V=set(vis);total=len(e);M=max(h);M3=max(g);maxgap=dt;gaps=Counter([dt])
 # Remaining 99,999 events of the previous actual continuation.
 for _ in range(99999):
  xx,nn,dt,k=checked_event(x,n);assert k<=K
  b=int(bool(x&2));j=X['rows'][i][b*K+k-1];count,ee,vv,m,m3=meta[i,b,k]
  total+=count;E.update(ee);V.update(vv);M=max(M,m);M3=max(M3,m3);maxgap=max(maxgap,dt);gaps[dt]+=1
  i=j;t+=dt;x,n=xx,nn
 Y=json.load(open(D/'event_frontier_result.json'))
 assert (t,S[i],n,hex(x))==(Y['generation'],tup(Y['word']),Y['event_pair_period'],Y['event_cycle_hex'])
 assert E==set(tup(Y['emission_roots']));assert not Y['unknown'];assert total==564039 and M==23 and M3==4 and len(V)==468
 assert maxgap==36 and t==802083 and t-2187==799896
 print('PASS actual replay:',t-2187,'generations to',t,'distinct word/mode states',len(V),'max runs',M,'max 3 runs',M3,'emissions',total,'distinct',len(E),'all safe, max event gap',maxgap,'final pair period',n,flush=True)
if __name__=='__main__':main()
