from collections import Counter
from itertools import groupby

def step(s):
 n=len(s); c={i for i in range(1,n-1) if s[i]<0<s[i-1] and s[i+1]>0}; f={i for i in c if not(s[i-1]==1 and i-2 in c or s[i+1]==1 and i+2 in c)}; a=list(s)
 for i in f:a[i]-=2;a[i-1]-=1;a[i+1]-=1
 t=[]
 # remove zeros before grouping reds
 for k,grp in groupby((i for i,x in enumerate(a) if x),lambda i:a[i] if a[i]>0 else (i,)):
  ix=list(grp)
  if isinstance(k,int):t.extend((len(ix),k))
  else:t.append(a[ix[0]] if ix[0] in f else -a[ix[0]])
 while True:
  u=[]
  for x,g in groupby(t):
   k=len(list(g));u.append(x if k==1 else -abs(x)*k)
  if len(u)==len(t):return tuple(u)
  t=u
if __name__=='__main__':
 s=(1,)
 for t in range(41):
  print(t,len(s),s if t<24 else '')
  s=step(s)
