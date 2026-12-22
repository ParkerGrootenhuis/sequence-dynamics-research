from itertools import groupby
from functools import lru_cache
from collections import Counter

def runs(s):return [(v,len(list(g))) for v,g in groupby(s)]
def step(s):return tuple(x for v,k in runs(s) for x in (1+abs(k-v),v))
# evolve all runs except final, whose continuation is unknown. Keep only known prefix.
def guarded(s):return tuple(x for v,k in runs(s)[:-1] for x in (1+abs(k-v),v))
@lru_cache(None)
def cert(v,s,h=60,cap=80):
 a=s; seen=[]
 for t in range(h):
  if not a or a[0]==v:return None
  if any(a[:len(b)]==b for b in seen):return True
  seen.append(a)
  a=guarded(a)[:cap]
 return None

def split(a,m=24):
 out=[]; i=0
 for j in range(1,len(a)):
  if a[j]!=a[j-1] and cert(a[j-1],a[j:j+m]):out.append(a[i:j]);i=j
 out.append(a[i:]);return out
if __name__=='__main__':
 a=(1,)
 for t in range(65):
  if t%5==0:
   b=split(a); print(t,len(a),len(b),max(map(len,b)),Counter(b).most_common(4),flush=True)
  a=step(a)
