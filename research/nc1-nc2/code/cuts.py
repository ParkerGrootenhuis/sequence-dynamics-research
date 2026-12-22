from explore import runs,step
from collections import Counter

def expand(r):return tuple(v for v,k in r for _ in range(k))
def evolve(l,r,s):
 L,R=runs(l),runs(r)
 if len(L)<3 or len(R)<3:return (),()
 Lout=tuple(x for i,(v,k) in enumerate(L) if i>=2 for x in (k+(L[i+1][1] if i+1<len(L) else R[0][1])+(L[i-1][1] if s==2 else 0),v))
 Rout=tuple(x for i,(v,k) in enumerate(R[:-2]) for x in (k+R[i+1][1]+((R[i-1][1] if i else L[-1][1]) if s==2 else 0),v))
 return Lout,Rout

def cert(l,r,s,h=30,cap=160):
 L,R=l,r; phases=[]
 for t in range(1,h+1):
  if not l or not r or l[-1]==r[0]:return None
  phases.append((runs(l)[-1][1],runs(r)[0][1],l[-1],r[0]))
  l,r=evolve(l,r,s)
  if l and r and l[-1]!=r[0] and l[-len(L):]==L and r[:len(R)]==R:return phases
  l=l[-cap:];r=r[:cap]
 return None
if __name__=='__main__':
 import random,time,json
 random.seed(4)
 for s,t in [(1,29),(2,26)]:
  a=(1,)
  for _ in range(t):a=step(a,s)
  rr=runs(a);print('s',s,'n',len(a),'r',len(rr),flush=True)
  hits=Counter(); cs=[]
  for i in random.sample(range(16,len(rr)-16),min(3000,len(rr)-32)):
   l,r=expand(rr[i-12:i]),expand(rr[i:i+12]); p=cert(l,r,s,h=24)
   if p: hits[len(p)]+=1;cs.append((l,r,p,i))
  print(hits,'examples',cs[:3],flush=True)
  with open(f'/mnt/data/neighbour_count_poly/cuts{s}.json','w') as f:json.dump(cs,f)
