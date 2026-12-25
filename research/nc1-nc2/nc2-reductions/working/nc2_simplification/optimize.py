from coarsen import *
import random
rng=random.Random(42);cache={};best=None;besth=None

def test(h):
 global best,besth
 h=tuple(h)
 if h not in cache:cache[h]=build(h,cap=8000,maxlen=3000) or (999999,999999,999999)
 r=cache[h]
 if best is None or r<best:
  best=r;besth=h;print('BEST',best,besth,'evaluations',len(cache),flush=True)
  json.dump(build(h,details=True),open(D/'best_compound.json','w'))
 return r
limits=[max(v for p,v in depth.items() if color[p]==i) for i in range(len(cycles))];print('limits',limits,flush=True)
def descent(h,rounds=4):
 h=list(h);test(h)
 for r in range(rounds):
  old=tuple(h);order=list(range(len(h)));rng.shuffle(order)
  for i in order:
   cur=h[i];opts=[]
   for x in range(-1,limits[i]+1):
    h[i]=x;opts.append((test(h),abs(x-cur),x))
   h[i]=min(opts)[2]
  print('round',r,test(h),h,'evaluations',len(cache),flush=True)
  if tuple(h)==old:break
 return h
if __name__=='__main__':
 for h in range(7,17):test([min(h,x) for x in limits])
 descent(besth,2)
 print('FINAL',best,besth,'evaluations',len(cache),flush=True)
 json.dump({'best':best,'horizons':besth,'evaluations':len(cache),'limits':limits},open(D/'optimization_summary.json','w'))
