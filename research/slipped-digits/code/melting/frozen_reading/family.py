# READING_FROZEN_RUNS.md, section 2, by ChatGPT: the endless family in which exactly m insertions are possible.
def test(m):
 n=4*m;s=2*m-1
 v=('1232'*m)[:2*m]+'13'*m
 k='13'*m+'22'*m
 for p,w in enumerate(v):
  l=k[(p+s)%n];c=k[(p+s+1)%n]
  assert c in (w,v[(p+1)%n]) and int(k[p])==1+(w==l)+(w==c)
 r=b=0
 for p in range(2*m,-1,-1):
  w=v[p];c=k[(p+s+1+r)%n]
  if b:assert w!=v[(p+2)%n]
  else:assert c in (w,v[p+1])
  d=int(p==2*m or (p%2 and p<2*m-1))
  if d:assert not b and w==c
  r+=d;b=d
 assert r==m
for m in range(1,101):test(m)
print("family: ok")
