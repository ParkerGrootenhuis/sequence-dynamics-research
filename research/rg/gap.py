"""Autonomous protected-gap certificate; exact integers, no orbit assumptions beyond persistence."""
from event_tail import step
from itertools import product

def cuts(w):
 return [i for i in range(1,len(w)-2) if w[i]==1 and w[i+1]>=2 and w[i-1]<0 and w[i+2]<0]

def regular(w):
 i=0; gs=[]; rs=[]
 while i<len(w):
  j=i
  while j<len(w) and w[j]<0:j+=1
  if not 1<=j-i<=2:return None
  gs.append((i,j))
  if j==len(w):return gs,rs
  if j+2>=len(w) or w[j]!=1 or w[j+1]<2:return None
  rs.append(j);i=j+2
 return None

def certify(core,t,d,budget=10000):
 """Return barrier witness or unresolved. Endpoints live with deadline d."""
 steps=jumps=0
 while t<=d:
  for i in cuts(core):
   if t+core[i+1]-2>d:return ('shield',t,t+core[i+1]-2,steps,jumps)
  if t==d or steps>=budget:return ('unresolved',t,None,steps,jumps)
  info=regular(core)
  if info:
   gs,rs=info;h=min([d-t]+[core[i+1]-2 for i in rs])
   if h:
    v=list(core)
    for i,j in gs:
     for k in range(i,j):v[k]-=h*(2 if j-i==1 else 1)
    for i in rs:v[i+1]-=h
    core=tuple(v);t+=h;jumps+=1;continue
  b=d-t+2;w=step((-1000000007,1,b)+core+(1,b,-1000000009))
  assert w[1:3]==(1,b-1) and w[-3:-1]==(1,b-1)
  core=w[3:-3];t+=1;steps+=1
 raise AssertionError

def test():
 n=shield=0
 for side,gap,tail,x,y,z in product((0,1),(5,6,10,20),(5,6,10,30),(7,8,20,100),(7,8,20,100),(7,8,20,100)):
  e=0;f=gap;d=f+tail
  # x,y,z are singleton magnitudes at e, y is middle.
  a,b=(2,2+f) if side==0 else (2+f,2)
  core=(-x,1,a,-y,1,b,-z)
  w=(-1000000007,1,d+2)+core+(1,d+2,-1000000009)
  for _ in range(f+5):w=step(w)
  assert w[1:3]==(1,d-f-3) and w[-3:-1]==(1,d-f-3)
  c=w[3:-3];ds=[f+5+c[i+1]-2 for i in cuts(c)]
  expected=[] if (x==y if side==0 else y==z) else [2*f+y+(3 if side==0 else 2)]
  assert ds==expected,(side,gap,tail,x,y,z,ds,expected)
  result=certify(core,0,d)
  assert not any(q>d for q in expected) or result[0]=='shield',(core,d,result,expected)
  n+=1;shield+=result[0]=='shield'
 print('PASS',n,'two-stage cases;',shield,'certified shields; literal comparisons through second return')
 # Arbitrary precision and acceleration: first expiry at 0, second at 10^100.
 h=10**100; r=certify((-7,1,2,-8,1,h+2,-9),0,h+10)
 assert r[0]=='shield' and r[2]==2*h+11
 print('PASS arbitrary precision',r)
if __name__=='__main__':test()
