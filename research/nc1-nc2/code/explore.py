from itertools import groupby
from collections import Counter

def runs(a): return [(v,len(list(g))) for v,g in groupby(a)]
def step(a,s=1,left=0,right=0):
 r=runs(a);return tuple(x for i,(v,k) in enumerate(r) for x in (k+(r[i+1][1] if i+1<len(r) else right)+( (r[i-1][1] if i else left) if s==2 else 0),v))
def guard(a,s=1,left=0):
 r=runs(a);return tuple(x for i,(v,k) in enumerate(r[:-2]) for x in (k+r[i+1][1]+((r[i-1][1] if i else left) if s==2 else 0),v))
if __name__=='__main__':
 a=(1,)
 for t in range(27):a=step(a,1)
 r=runs(a); print('len',len(a),'runs',len(r),flush=True)
 cand=Counter((r[i-1][0],tuple(r[i:i+12])) for i in range(1,len(r)-12))
 print('candidates',len(cand),flush=True)
 hits=Counter(); examples={}
 for (v,block),count in cand.items():
  b=tuple(x for x,k in block for _ in range(k)); orig=b
  for t in range(1,25):
   if not b or b[0]==v:break
   b=guard(b)
   if b[:len(orig)]==orig:
    hits[(v,t)]+=count;examples[(v,t)]=orig;break
   if len(b)>400:b=b[:400]
 print(hits,examples,flush=True)
