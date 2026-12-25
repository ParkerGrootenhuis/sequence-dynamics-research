from pathlib import Path
from itertools import groupby
from collections import Counter
import sys
from reference import step as ref

def step(w): return ref(tuple(w),[None]*len(w),0,'one_neighbor')[0]
def td(a): return 3*a*a//4+11*a//2+3
def I(a): return 35*a-238-td(a)
p=[None,10,42];q=[None,-264,-590]
def D(a,k):
 while len(p)<=k:
  p.append(p[-1]+p[-2]+38);q.append(q[-1]+q[-2]+2*p[-3]-222)
 return td(a)+p[k]*a+q[k]
def mag(a,k):
 if k==1:return 13*a-175,32*a-327
 s=D(a+2,k-1);return D(a,k)-s-1,I(a)+s+1

def stable(w):
 if w[-1] not in (-2,2) or w[-2]>-5:return None
 v=w[:-1];i=0;rs=[];gs=[]
 while i<len(v):
  if v[i]>0:return None
  j=i+1
  while j<len(v) and v[j]<0:j+=1
  if j==len(v):
   if j-i!=1:return None
   break
  if j-i>2:return None
  gs.append((i,j))
  if j+2>=len(v) or v[j]!=1 or v[j+1]<2 or v[j+2]>=0:return None
  rs.append(j);i=j+2
 return gs,rs

def jump(w,h,info):
 gs,rs=info;v=list(w)
 for i,j in gs:
  for a in range(i,j):v[a]-=h*(2 if j-i==1 else 1)
 for j in rs:v[j+1]-=h
 v[-2]-=h+(h+(w[-1]==2))//2
 if h%2:v[-1]=-v[-1]
 return tuple(v)

def run(T,check=0):
 w=tuple(map(int,Path(__file__).with_name('tail8687.txt').read_text().split()));t=8687;k=1;guard=D(104,k);stats=Counter();maxlen=len(w);lastreport=0;maxH=0;min_gap=None;events=[];max_exp=0
 while t<T:
  if t==guard:
   x,y=mag(104,k);assert w[0]<0 and w[1]==1 and w[2]>5
   left=D(106,k)-t+2;assert left>5
   full=(-10**(len(str(T))+3),1,left,-x,-y,1,2)+w
   for _ in range(3):full=step(full)
   assert full[3:6]==(-(x+4),1,y) and full[6]==-2
   w=full[6:];t+=3;k+=1;guard=D(104,k);stats['external']+=1
  else:
   info=stable(w)
   if info is not None:
    gs,rs=info;h=min([guard-t,T-t]+[w[j+1]-2 for j in rs]);assert h>=0
    if h:
     if check and stats['jumps']<check:
      g=guard-t+2;u=(-10**(len(str(T))+3),1,g)+w
      for s in range(h):u=step(u)
      assert u[3:]==jump(w,h,info)
     w=jump(w,h,info);t+=h;stats['jumps']+=1;stats['skipped']+=h
     continue
    if t==T:break
    marks=[j for j in rs if w[j+1]==2];assert marks
    stats['expiry_events']+=1;stats['expiry_cuts']+=len(marks);max_exp=max(max_exp,len(marks));stats[f'multiplicity{len(marks)}']+=1
    if len(marks)>1:events.append((t,'tie',len(marks)))
    if len(rs)>1:
     gaps=sorted(w[j+1]-2 for j in rs);d=min(b-a for a,b in zip(gaps,gaps[1:]));min_gap=d if min_gap is None else min(min_gap,d)
   if t==T:break
   g=guard-t+2;assert g>=3
   v=step((-10**(len(str(T))+3),1,g)+w);assert v[1:3]==(1,g-1)
   w=v[3:];t+=1;stats['literal']+=1
  maxlen=max(maxlen,len(w));maxH=max(maxH,sum(x<0 for x in w))
  if len(str(t))>lastreport:
   lastreport=len(str(t)); print('t',t,'len',len(w),'maxlen',maxlen,'H',sum(x<0 for x in w),'maxH',maxH,'events',stats['expiry_events'],'external',stats['external'],flush=True)
 print('final',t,'len',len(w),'maxlen',maxlen,'maxH',maxH,'max_exp',max_exp,'min_gap',min_gap,stats, 'ties',events[:30],flush=True)
 return w,stats
if __name__=='__main__':run(int(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else 0)
