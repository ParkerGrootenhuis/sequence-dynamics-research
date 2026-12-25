"""Exact literal tests of CP42 single-intermediate-cut shielding criterion."""
from event_tail import step
from itertools import product

def verify():
 n=shield=none=0
 for l,r in product((1,2),repeat=2):
  for g in (5,6,7,8,10,20,100,1000):
   for x,y in product((6,7,8,9,19,99,999,10**100),repeat=2):
    L=(-x-2,-x) if l==2 else (-x,)
    R=(-y,-y-2) if r==2 else (-y,)
    w=(-10**105,1,g+2)+L+(1,2)+R+(1,g+2,-10**105-1)
    a=([x+1] if l==2 else [])+([y+1] if r==2 else [])
    offsets=[v+1 for v in a[:-1]]+([a[-1]-(r==2)] if a else [])
    for _ in range(5):w=step(w)
    # guards survive to state 5; extract internal cuts
    assert w[1:3]==(1,g-3) and w[-3:-1]==(1,g-3),w
    core=w[3:-3];ds=[5+core[i+1]-2 for i in range(1,len(core)-2) if core[i]==1 and core[i+1]>=2 and core[i-1]<0 and core[i+2]<0]
    assert ds==offsets,(L,R,g,ds,offsets,w)
    assert (any(d>g for d in ds))==any(d>g for d in offsets)
    if offsets and max(a)>=g+2:assert max(ds)>g
    n+=1;shield+=any(d>g for d in ds);none+=not ds
 print('PASS',n,'cases',5*n,'literal transitions',shield,'shielding cases',none,'no-new-cut cases')
if __name__=='__main__':verify()
