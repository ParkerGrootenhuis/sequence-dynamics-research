"""Exact capture identity/visibility audit of the CP34 fixed tail.
Positive label = protected value identity; negative label = expiry mark identity.
Conditional on inherited CP34 bulk/interface schedule and CP35 jump formula.
"""
from event_tail import *
from audit_tail import births
from parity import capacity,insertion,expiry
from collections import Counter
import json

def cuts(w):
 return [i+1 for i in range(1,len(w)-2) if w[i]==1 and w[i+1]>=2 and w[i-1]<0 and w[i+2]<0]

def tagged_step(w,labels,stats):
 n=len(w);a=list(w);fed=set();demand=Counter()
 for i,x in enumerate(w):
  if x<0:
   ds=[j for j in (i-1,i+1) if 0<=j<n and w[j]>0]
   if ds:
    fed.add(i);a[i]-=len(ds);demand.update(ds)
 for j,d in demand.items():
  assert w[j]>=d
  a[j]-=d
 raw=[]
 for key,g in groupby((i for i,x in enumerate(a) if x),lambda i:a[i] if a[i]>0 else (i,)):
  ix=list(g)
  if isinstance(key,int):
   ids=[labels[i] for i in ix if labels[i]]
   assert not ids or len(ids)==len(ix)==1 and ids[0]>0
   raw.extend(((len(ix),0),(key,ids[0] if ids else 0)))
  else:
   i=ix[0];assert not labels[i] or labels[i]<0 and i not in fed
   raw.append((a[i] if i in fed else -a[i],0))
 while True:
  out=[]
  for x,g in groupby(raw,lambda z:z[0]):
   g=list(g);ids=[p for _,p in g if p]
   if len(g)==1:out.append(g[0]);continue
   assert not ids or len(ids)==1 and ids[0]>0 and x==1 and len(g)==2
   out.append((-abs(x)*len(g),-ids[0] if ids else 0))
  if len(out)==len(raw):break
  raw=out
 v=tuple(x for x,_ in out);lab=tuple(p for _,p in out)
 assert v==step(w),(w,v,step(w));stats['literal_comparisons']+=1
 return v,lab

def run(T):
 w=tuple(map(int,Path(__file__).with_name('tail8687.txt').read_text().split()));t=8687;k=1;guard=D(104,k);lab=(0,)*len(w);stats=Counter();births_at={};live={};uid=0;minface=None;maxlive=0;ties=[];events=[];min_gap=None;maxlen=len(w);report=0;previous_order=[];P=0;shield_events=[];P0=None
 def snapshot(w,lab,t):
  nonlocal uid,live,minface,maxlive,min_gap,maxlen,previous_order,P,P0
  
  if 57710<=t<=61700: print("TRACE",t,w,flush=True)
  c=cuts(w);ll=list(lab);new=[];ls={};cs=set(c);maxlen=max(maxlen,len(w))
  for i,p in enumerate(ll):
   if p>0:assert i in cs
   elif p<0:assert w[i]==-2
  for i in c:
   p=ll[i];d=t+w[i]-2
   if not p:
    uid+=1;p=uid;ll[i]=p;births_at[p]=t;new.append(p)
   else:assert live[p]==d
   ls[p]=d
   f=min(-w[i-2],-w[i+1])+w[i]-1
   minface=f if minface is None else min(minface,f);stats['face_checks']+=2
   if p in new and f<7:stats['immature_births']+=1
  if live:
   for p,d in live.items():
    if d>=t:assert ls[p]==d
    else:assert d==t-1 and -p in ll and p not in ls
  for p in ll:
   if p<0:assert live[-p]==t-1
  stats['captures']+=len(new);stats['states']+=1;maxlive=max(maxlive,len(ls))
  order=[ll[i] for i in c];old=set(ls)-set(new);cnt=Counter(ls[p] for p in old)
  if P0 is None:
   P0=capacity([ls[p] for p in order]);P=P0
  else:
   expired=set(live)-set(ls);ds=[live[p] for p in previous_order]
   q=expiry(ds,t-1) if expired else 0
   remaining=[p for p in previous_order if p not in expired]
   assert remaining==[p for p in order if p in old]
   vals=[live[p] for p in remaining];assert capacity(vals)==P-q
   P-=q;stats['expiry_pair_capacity']+=q
   for p in new:
    # Insert in final spatial order among previously installed cuts.
    pos=order.index(p);i=sum(order.index(a)<pos for a in remaining)
    d=ls[p];b,s,sp=insertion(vals,i,d);P+=b-s
    stats['odd_pair_births']+=b;stats['odd_barrier_splits']+=s
    if sp:shield_events.append(dict(t=t,new_deadline=d,split_deadlines=sp,cut=p))
    remaining.insert(i,p);vals.insert(i,d)
   assert remaining==order and vals==[ls[p] for p in order]
   assert P==capacity(vals)==P0+stats['odd_pair_births']-stats['odd_barrier_splits']-stats['expiry_pair_capacity']
  stats['max_pair_capacity']=max(stats['max_pair_capacity'],P)
  previous_order=order
  for p in new:
   d=ls[p];idx=order.index(p);vis=False
   for direction in (-1,1):
    j=idx+direction
    while 0<=j<len(order) and ls[order[j]]<=d:
     if ls[order[j]]==d and order[j] in old:vis=True;break
     j+=direction
   if cnt[d]:
    stats['equal_deadline_births']+=1;stats['visible_births']+=vis
    ties.append(dict(t=t,deadline=d,new=p,visible=vis,existing=[q for q in old if ls[q]==d],ordered_deadlines=[ls[q] for q in order]))
   cnt[d]+=1;old.add(p)
  if ls:
   ds=sorted(ls.values());stats['max_simultaneous_live_deadlines']=max(stats['max_simultaneous_live_deadlines'],max(Counter(ds).values()))
   if len(ds)>1:
    gap=min(b-a for a,b in zip(ds,ds[1:]));min_gap=gap if min_gap is None else min(min_gap,gap)
  live=ls
  return tuple(ll)
 def before(w,lab,t):
  # The artificial/supplied guard at the left is outside the counted tail.
  # Initial green is fed, so cannot be in a flipped run.
  for i,p in enumerate(lab):
   if p<0:
    assert i>0 and i+1<len(w) and w[i-1]<0 and w[i+1]<0
  i=1
  while i<len(w):
   if w[i]>0 or w[i-1]>0 or i+1<len(w) and w[i+1]>0:i+=1;continue
   j=i+1
   while j<len(w) and w[j]<0 and w[j-1]<0 and (j+1==len(w) or w[j+1]<0):j+=1
   W=tuple(-x for x in w[i:j]);mk=[a-i for a in range(i,j) if lab[a]<0];bd=j<len(w)
   stats['bounded_blocks']+=bd;stats['terminal_resets']+=not bd and len(W)>1
   if bd:
    e2=len(W)>1 and 0 in mk and len(W)-1 in mk
    es=bool(mk) and (0 in mk or len(W)-1 in mk) and births(W,True)==len(W)
    stats['E2']+=e2;stats['Es']+=es
    if e2 or es:events.append((t,W,mk,e2,es))
   i=j
 lab=snapshot(w,lab,t);stats['initial_cuts']=len(live);stats['captures']=0;stats['equal_deadline_births']=0;stats['visible_births']=0;ties.clear()
 while t<T:
  if t==guard:
   assert T>=t+3
   x,y=mag(104,k);left=D(106,k)-t+2;assert left>5 and w[0]<0 and w[1]==1 and w[2]>5
   full=(-10**(len(str(T))+3),1,left,-x,-y,1,2)+w;flab=(0,)*7+lab
   for j in range(3):
    # The deeper word's first green follows the surviving first tail cut.
    # Use the stable-tail first 3 tokens only at j=0; at intermediate
    # generations the first four are the local interface word.
    off=3 if j==0 else 4
    before(w[off:],lab[off:],t+j)
    full,flab=tagged_step(full,flab,stats)
    start=5 if j<2 else 6
    w=full[start:];lab=snapshot(w,flab[start:],t+j+1);flab=(0,)*start+lab
   assert full[3:6]==(-(x+4),1,y) and full[6]==-2
   t+=3;k+=1;guard=D(104,k);stats['external']+=1
  else:
   info=stable(w)
   if info is not None:
    assert all(p>=0 for p in lab)
    gs,rs=info;h=min([guard-t,T-t]+[w[j+1]-2 for j in rs]);assert h>=0
    if h:
     # Independent literal checks for a short prefix of the jump.
     if stats['jumps']<100:
      q=min(h,5);v=(-10**(len(str(T))+3),1,guard-t+2)+w
      for _ in range(q):v=step(v);stats['jump_prefix_literal']+=1
      assert v[3:]==jump(w,q,info)
     w=jump(w,h,info);t+=h;lab=snapshot(w,lab,t);stats['jumps']+=1;continue
   before(w,lab,t);pre=(-10**(len(str(T))+3),1,guard-t+2)
   v,l=tagged_step(pre+w,(0,)*3+lab,stats);assert v[1:3]==(1,guard-t+1)
   w=v[3:];t+=1;lab=snapshot(w,l[3:],t)
  if len(str(t))//5>report:
   report=len(str(t))//5;print('progress',t,'captures',stats['captures'],'visible',stats['visible_births'],'ties',stats['equal_deadline_births'],'E2',stats['E2'],'Es',stats['Es'],flush=True)
 assert t==T
 assert stats['E2']<=stats['expiry_pair_capacity']
 print('PASS final',t,'maxlen',maxlen,'maxlive',maxlive,'minface',minface,'min_global_deadline_gap',min_gap,'P0',P0,'P_final',P,dict(stats),flush=True)
 print('ties',[(r['t'],r['deadline'],r['visible']) for r in ties],'events',events,'shield_events',shield_events,flush=True)
 json.dump(dict(final=t,stats=stats,ties=ties,events=events,minface=minface,P0=P0,P=P,shield_events=shield_events),open('deadline_audit_result.json','w'),indent=2)
if __name__=='__main__':run(int(sys.argv[1]))
