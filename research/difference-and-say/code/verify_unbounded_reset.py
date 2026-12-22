"""Unconditional post-disturbance reset theorem for the actual left residual.
No upper bound on gap length is assumed. Exact finite checks; the infinite
induction and its remaining growth limitation are in the handoff notes.
"""
from verify_bounded_event_closure import safe_set,trans,checked_event
from verify_event_map import archive_events
from pathlib import Path
from collections import Counter
import json
D=Path(__file__).resolve().parent
from verify_continuation import tup,inert,step,find,findlong

def pair(b):return ((1,2-b),(2,2+b))
def apply(r,block):
 out=[]
 for m in block:r,e=trans(r,m);out.extend(e)
 return r,tuple(out)
def H(r):return apply(r,'CDBF')[0]
def T(r):return apply(r,'CE')[0]
def main():
 X=json.load(open(D/'bounded_events_128.json'));S=tup(X['states']);K=X['K'];assert K==128
 assert all(row[:K]==row[K:] for row in X['rows'])
 HS={H(r) for r in S};assert len(HS)==79
 # Each H(s) joins a single T-orbit with phase offset 0 or +2.
 q=[H(S[0])]
 for i in range(128):q.append(T(q[-1]))
 joins=[];seen={r:i for i,r in enumerate(q[:18])}
 for i,r in enumerate(S):
  a=H(r)
  for j in range(16):
   if a in seen and seen[a]-j in (0,2):
    joins.append((i,j,seen[a]));break
   a=T(a)
  else:raise AssertionError(i)
 assert len(joins)==len(S)
 print('PASS all',len(S),'event states have H-image in a shared compatible orbit by at most',max(j for i,j,k in joins),'T steps; offsets',dict(Counter(k-j for i,j,k in joins)),flush=True)
 # q93 carries 24 good pairs at its right end.
 J=93;L=24;r=q[J];suffix=r[-2*L:];assert len(suffix)==2*L
 bits=tuple(2-suffix[i][1] for i in range(0,2*L,2));assert suffix==tuple(a for b in bits for a in pair(b))
 # Check every phase of the exact right suffix orbit under T.  The no-cut
 # checks hold for any left prefix: both words have >36 runs, and every
 # potential cut *inside* the suffix sees exactly the same right substring.
 seenbits=set();reset=set();hist=Counter();phase0=bits
 while bits not in seenbits:
  seenbits.add(bits);r=tuple(a for b in bits for a in pair(b))
  bb=tuple(a^b for a,b in zip(bits,bits[1:]+(1,)))
  rr=r
  for m in 'CE':
   rr,e=trans(rr,m);assert not e and len(rr)==2*L
  assert rr==tuple(a for b in bb for a in pair(b))
  # During H the first three steps leave the whole suffix intact (same
  # one-sided evolution in any larger word). At the fourth step the
  # rightmost guarded cut is strictly inside the suffix.
  rr=r
  for m in 'CDB':
   rr,e=trans(rr,m);assert not e and len(rr)==2*L
  o=step(rr,False,3,1);assert len(o)>36
  rr,e=trans(rr,'F');assert e and len(rr)<len(o) and rr in HS
  reset.add(rr);hist[len(rr)]+=1;bits=bb
 assert bits==phase0 and len(seenbits)==32 and len(reset)==15
 print('PASS q[93] has a permanent compatible suffix of',2*L,'runs; all',len(seenbits),'phases have no internal T-cut and reset inside suffix on fourth H step; outputs',len(reset),'all in H(S); length histogram',dict(sorted(hist.items())),flush=True)
 # Check the finite bridge from the actual archived frontier to S. The full
 # conditional graph and replay are independently checked by the other verifier.
 safe,front=safe_set();ev=archive_events();t,x,n=ev[-1];xx,nn,dt,k=checked_event(x,n);assert t==2179 and t+dt==2189
 start,e=apply(front[0][:-1],'CE');assert start in S and all(a in safe or inert(a) for a in e)
 print('PASS initial actual event at generation 2189 belongs to S; H(S) closed at every subsequent H completion for arbitrary finite k>=1',flush=True)
 print('IMPORTANT: the reset theorem certifies the residual only, not the possibly long fragments emitted during unbounded T excursions or their terminating H blocks.',flush=True)
 # Exploratory catalogue to guide next work; not used in the infinite proof.
 q=q[0];unknown_T=set();unknown_H=set();first_T=None;first_H=None;maxlen=0
 for j in range(257):
  maxlen=max(maxlen,len(q));_,em=apply(q,'CDBF');u={a for a in em if a not in safe and not inert(a)}
  if u and first_H is None:first_H=j
  unknown_H.update(u)
  q,em=apply(q,'CE');u={a for a in em if a not in safe and not inert(a)}
  if u and first_T is None:first_T=j
  unknown_T.update(u)
 print('Exploration q[0..256]: max runs',maxlen,'unknown T emissions',len(unknown_T),'first T index',first_T,'unknown H emissions',len(unknown_H),'first H index',first_H,flush=True)
 json.dump({'shared_orbit_joins':joins,'phase_count':32,'reset_outputs':list(reset),'unknown_T_emissions':list(unknown_T),'unknown_H_emissions':list(unknown_H),'first_T_index':first_T,'first_H_index':first_H},open(D/'unbounded_reset_result.json','w'))
if __name__=='__main__':main()
