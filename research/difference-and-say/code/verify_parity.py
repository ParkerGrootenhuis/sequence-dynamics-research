"""Verify parity classes and singleton-transducer descriptions along the
certified active path from generation 870 through the new frontier.
The assertions are finite-path checks, not an induction on future frontiers.
"""
import json,collections
from verify_continuation import D,tup,step,advance,driven

def phase(w,c):
 assert len(c)%2==0 and set(c)=={1,2}
 if w==1:return tuple(j for j in (0,1) if all(c[i]==2 for i in range(j,len(c),2)))
 assert w==2
 return tuple(j for j in (0,1) if all(c[i]==c[(i+1)%len(c)] for i in range(j,len(c),2)))

def height(w,c):
 j,=phase(w,c)
 # A: select the variable parity, B: one representative of each pair.
 if w==1:j^=1
 bits=tuple(int(c[i]==1) for i in range(j,len(c),2));n=len(bits)
 assert n&(n-1)==0
 z=sum(b<<i for i,b in enumerate(bits));h=0
 while z:
  z^=(z>>1)|((z&1)<<(n-1));h+=1
 assert h>=2 and (1<<(h-1).bit_length())==n
 return h

def main():
 G=json.load(open(D/'continuation/graph.json'));S=tup(G['states']);R=G['rows']
 old=json.load(open(D/'active_frontier_extended.json'));new=json.load(open(D/'active_frontier_new.json'))
 P=old['path']+new['path']+[new['state_id']]
 assert len(P)==new['generation']-870+1
 classes=collections.Counter();events=collections.Counter();period_changes=[];mx=0;shapes=set();heights=[]
 for t,i in enumerate(P,870):
  r,e,w,(p,c)=S[i];assert not e;assert phase(w,c);classes[w,p,phase(w,c)]+=1;mx=max(mx,len(r));shapes.add((r,w));heights.append(height(w,c))
 for t,(i,j) in enumerate(zip(P,P[1:]),870):
  r,e,w,sig=S[i];a,b,v,out_sig=S[j];p,c=sig;o=step(r,e,w,(p or c)[0]);sig=advance(sig)
  row=R[i];ix=row.index(j);assert row.count(j)==1
  before=sum(len(S[k][0]) for k in row[:ix]);tail=o[before+len(a):];assert o[before:before+len(a)]==a
  if not tail:
   assert (v,out_sig)==(w,sig);events['phase shift']+=1
  else:
   assert len(tail)==1 and len(row[ix+1:])==1 and {tail[0][0],w}=={1,2}
   assert set(sig[0]+sig[1])<={1,2}
   assert v==tail[0][0] and driven(tail,w,sig)==out_sig
   events[f'peel value {v}']+=1
   if v==2:
    # Binary indicator b=1 iff the emitted value equals 1.
    # b(t+1)=b(t) XOR a(t). For periodic input its minimal
    # output period doubles precisely when a cycle has odd parity.
    expected=len(c)*(1+int(sum(z==1 for z in c)%2));assert len(out_sig[1])==expected
   else:assert len(out_sig[1])==len(c)
  assert heights[t+1-870]==heights[t-870]+int(bool(tail) and v==2)
  if len(out_sig[1])!=len(c):period_changes.append((t+1,j,len(c),len(out_sig[1])))
 print('PASS states',len(P),'max runs',mx,'distinct (run word, external value) pairs',len(shapes))
 print('finite-difference heights',heights[0],heights[-1]);print('classes',dict(classes));print('events',dict(events));print('period changes',period_changes)
if __name__=='__main__':main()
