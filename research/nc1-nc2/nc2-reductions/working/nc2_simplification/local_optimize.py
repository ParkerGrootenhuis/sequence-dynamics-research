from coarsen import *
import random
rng=random.Random(20261217)
base=json.load(open(D/'best_compound.json'));h=base['horizons'];cuts={p for p in pairs if depth[p]<=h[color[p]]}
pre=C.defaultdict(list)
for p in pairs:pre[nxt(p)].append(p)

def build_local(cuts,cap=6000,maxlen=500,details=False):
 states=[(0,)];ids={(0,):0};edges=[];m=1;tot=0
 for s in states:
  le=sum(length[j] for j in s);m=max(m,le);tot+=le
  if len(states)>cap or le>maxlen:return None
  row=[];start=[];last=None
  for j in s:
   for k in E[j]:
    if last is not None and (last,k) in cuts:
     a=tuple(start);ix=ids.get(a)
     if ix is None:ix=len(states);ids[a]=ix;states.append(a)
     row.append(ix);start=[]
    start.append(k);last=k
  a=tuple(start);ix=ids.get(a)
  if ix is None:ix=len(states);ids[a]=ix;states.append(a)
  row.append(ix);edges.append(row)
 if details:return {'compound_states':states,'ordered_edges':edges,'cuts':sorted(cuts),'base_horizons':h}
 return (len(states),m,tot)

best=build_local(cuts);print('START',best,'cuts',len(cuts),flush=True)
seen=set();accepted=0
for step in range(1200):
 # randomly consider individual legal frontier boundary toggles, then revisit improved neighbourhood
 if step%20==0:
  moves=[(p,True) for p in pairs-cuts if nxt(p) in cuts]+[(p,False) for p in cuts if not any(q in cuts for q in pre[p])];moves.sort();rng.shuffle(moves)
 if not moves:continue
 p,on=moves.pop()
 if on and (p in cuts or nxt(p) not in cuts):continue
 if not on and (p not in cuts or any(q in cuts for q in pre[p])):continue
 key=(p,on)
 if key in seen:continue
 seen.add(key)
 if on:cuts.add(p)
 else:cuts.remove(p)
 r=build_local(cuts)
 if r is not None and r<best:
  best=r;accepted+=1;seen.clear()
  if accepted%10==0 or step==1199:print('BEST',step,accepted,best,len(cuts),flush=True)
 else:
  if on:cuts.remove(p)
  else:cuts.add(p)
assert all(nxt(p) in cuts for p in cuts)
print('FINAL',best,'accepted',accepted,'cuts',len(cuts),flush=True)
json.dump(build_local(cuts,details=True),open(D/'locally_optimized_compound.json','w'),separators=(',',':'))
