from search import runs,step
from functools import lru_cache
from collections import Counter

def f(r):v,k=r;return 1+abs(k-v)
def anchor_step(r,guard=False,left=False,external=0):
 fs=[f(x) for x in r]+[external];o=[]
 if left and fs[0]!=r[0][0]:o.append((fs[0],1))
 for i,(v,k) in enumerate(r[:len(r)-int(guard)]):
  w=fs[i+1];o.append((v,1+(fs[i]==v)+(w==v)))
  if i+1<len(r) and w!=v and w!=r[i+1][0]:o.append((w,1))
 return tuple(o)
@lru_cache(None)
def cert(r,h=80,cap=50):
 a=r;seen={};ph=[]
 for t in range(h):
  if not a:return None
  for b,i in seen.items():
   if a[:len(b)]==b:return (tuple(ph[:i]),tuple(ph[i:]),b)
  seen[a]=t;ph.append(f(a[0]));a=anchor_step(a,True)[:cap]
 return None
if __name__=='__main__':
 a=(1,)
 for t in range(102):
  if t%10==0:
   r=tuple(runs(a));cs=Counter(); examples={}; last=0;maxgap=0
   for i in range(1,len(r)):
    p=cert(r[i:i+24]);
    if p:
     cs[(p[0],p[1])]+=1;examples[(p[0],p[1])]=p[2];maxgap=max(maxgap,i-last);last=i
   print(t,len(a),len(r),sum(cs.values()),len(cs),max(maxgap,len(r)-last),cs.most_common(5),list(examples.items())[:2],flush=True)
  a=step(a)
