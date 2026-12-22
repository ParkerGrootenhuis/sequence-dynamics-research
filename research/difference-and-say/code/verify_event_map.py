"""Event-level exact recurrence for the permanent 3. No graph expansion.
Bit i of x is the indicator that paired driver symbol i is 1.
At a C event x_0=1. The derived recurrence is documented in the handoff.
"""
from verify_permanent_anchor import *
from collections import Counter

def rotate(x,n,k):
 k%=n;return (x>>k)|((x&((1<<k)-1))<<(n-k))

def event(x,n):
 assert x&1 and n&(n-1)==0
 # y_0=0, y_{j+1}+y_j=1+x_{j+2}. Integrate over doubled period if needed.
 d=rotate(x,n,2)^((1<<n)-1)
 if d.bit_count()%2:
  d|=d<<n;n*=2
 y=d<<1;s=1;mask=(1<<n)-1;y&=mask
 while s<n:
  y^=(y<<s)&mask;s*=2
 assert y and not (y&1)
 k=(y&-y).bit_length()-1
 return rotate(y,n,k),n,4+2*k,k

def archive_events():
 G=json.load(open(D/'continuation/graph.json'));S=G['states'];old=json.load(open(D/'active_frontier_extended.json'));new=json.load(open(D/'active_frontier_new.json'));path=old['path']+new['path']+[new['state_id']]
 out=[]
 for t,i in enumerate(path,870):
  s=S[i]
  if classify(s)!='C' or (s[3][0] or s[3][1])[0]!=1:continue
  p,c=s[3];assert not p and c[::2]==c[1::2]
  x=sum(int(z==1)<<i for i,z in enumerate(c[::2]));out.append((t,x,len(c)//2))
 for (t,x,n),(tt,xx,nn) in zip(out,out[1:]):
  y,m,dt,k=event(x,n);assert (t+dt,y,m)==(tt,xx,nn),(t,tt,dt,n,m,nn)
 print('PASS exact event map on',len(out)-1,'archived event transitions, first and last event generations',out[0][0],out[-1][0],flush=True)
 return out
if __name__=='__main__':
 import sys,time
 out=archive_events();t,x,n=out[-1];mx=0;hist=Counter();N=int(sys.argv[1]) if len(sys.argv)>1 else 10000
 start=time.monotonic()
 for i in range(N):
  x,n,dt,k=event(x,n);t+=dt;hist[dt]+=1
  if dt>mx:mx=dt;print('record at event',i+1,'generation',t,'gap',dt,'pair period',n,flush=True)
 print('END',N,'events, generation',t,'pair period',n,'maximum gap',mx,'histogram',dict(sorted(hist.items())),'seconds',round(time.monotonic()-start,2),flush=True)
 json.dump({'events':N,'generation':t,'pair_period':n,'pair_cycle_hex':hex(x),'max_gap':mx,'histogram':dict(hist)},open(D/'event_map_result.json','w'))
