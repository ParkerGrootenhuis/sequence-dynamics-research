from event_tail import *
from functools import lru_cache

@lru_cache(maxsize=8192)
def births(w,right=True,h=4):
 if right and len(w)==2 and w[0]==1 and w[1]>=2:return 0
 assert h>0,(w,right)
 a=list(w);a[0]-=1;a[-1]-=int(right);assert min(a)>=0
 raw=[]
 for x,g in groupby(x for x in a if x):raw +=[len(list(g)),x]
 n=0;c=[]
 for x,g in groupby(raw):
  if len(list(g))==1:c.append(x)
  else:
   n+=1
   if c:n+=births(tuple(c),True,h-1);c=[]
 if c:n+=births(tuple(c),right,h-1)
 return n

def marked(w,marks):
 # Independent direct implementation of clean feeding and expiry marks.
 raw=[];f=[];E=0;L=0;n=len(w);i=0
 while i<n:
  j=i+1
  while j<n and (w[j]>0)==(w[i]>0):j+=1
  if w[i]>0:
   a=list(w[i:j]);e=i>0 and j<n and a==[1,2];E+=e
   a[0]-=i>0;a[-1]-=j<n;assert min(a)>=0
   for x,g in groupby(x for x in a if x):raw.extend([(len(list(g)),e),(x,e)])
  else:
   a=[];m=0;start=None;end=None
   for z in range(i,j):
    gain=int(z>0 and w[z-1]>0)+int(z+1<n and w[z+1]>0)
    if gain:
     assert not marks[z];raw.append((w[z]-gain,False))
    else:
     if start is None:start=z
     end=z;a.append(-w[z]);m+=marks[z];raw.append((-w[z],False))
   if a:f.append((tuple(a),m,start>0 and end+1<n))
  i=j
 while True:
  out=[]
  for x,g in groupby(raw,key=lambda z:z[0]):
   g=list(g);k=len(g);m=any(z[1] for z in g)
   if k==1:out.append(g[0]);continue
   if x<0:assert not m;L+=k-1
   elif m:assert x==1 and k==2 and all(z[1] for z in g)
   out.append((-abs(x)*k,m))
  if len(out)==len(raw):break
  raw=out
 return tuple(z[0] for z in out),tuple(z[1] for z in out),f,E,L

def potential(w,marks):
 H=sum(x<0 for x in w);M=sum(marks);Phi=0;i=0
 while i<len(w):
  if w[i]<0:i+=1;continue
  j=i+1
  while j<len(w) and w[j]>0:j+=1
  Phi+=births(w[i:j],j<len(w));i=j
 return H+Phi-M

def safe_cut(w,i):
 # i is first red of a bounded protected expiry (1,2).
 assert w[i:i+2]==(1,2) and w[i-1]<0 and w[i+2]<0
 l=i-1
 while l>0 and w[l-1]<0:l-=1
 if not(1<=i-l<=2 and l>=3 and w[l-2]==1 and w[l-1]>=3 and w[l-3]<0 and all(x<=-7 for x in w[l:i])):return False
 r=i+2;j=r+1
 while j<len(w) and w[j]<0:j+=1
 if j==len(w) and w[-1]==-2:
  return j-r==2 and w[r]<=-7
 if j==len(w)-1 and w[j]==2:
  return j-r==1 and w[r]<=-7
 return (1<=j-r<=2 and j+2<len(w) and w[j]==1 and w[j+1]>=3 and w[j+2]<0 and all(x<=-7 for x in w[r:j]))

def run_audit(T, snapshots=(), outname=None):
 w=tuple(map(int,Path(__file__).with_name('tail8687.txt').read_text().split()));marks=(False,)*len(w);t=8687;k=1;guard=D(104,k);C=Counter();last_exp=None;mingap=None;maxlen=len(w);maxX=potential(w,marks);X0=maxX;lastreport=0;pos=[];short=[];ties=[];unsafe=[];qsum=0;loss=0;external=0;checkpoints=iter(sorted(snapshots));nextsnap=next(checkpoints,None);lines=[];X=X0
 def save():
  nonlocal nextsnap
  if t==nextsnap:
   lines.append(str(t)+' '+ ' '.join(map(str,w)));nextsnap=next(checkpoints,None)
 def do_one(w,marks,B,t,independent=True):
  nonlocal qsum,loss,last_exp,mingap
  pre=(-10**(len(str(T))+3),1,B);v,m,flips,E,L=marked(pre+w,(False,)*3+marks);assert v[1:3]==(1,B-1)
  if independent:assert step(pre+w)==v
  for f,n,bd in flips:
   q=births(f,bd)-len(f)+n;qsum+=q
   if bd or len(f)>1:C[('bounded' if bd else 'terminal',q)]+=1
   if q>0:pos.append((t+1,'bounded' if bd else 'terminal',q,f,n))
   if bd and q>0 and n==1:C['smallpositive']+=1
  loss+=L
  if E:
   ww=pre+w;cuts=[i for i in range(1,len(ww)-2) if ww[i:i+2]==(1,2) and ww[i-1]<0 and ww[i+2]<0];assert len(cuts)==E
   for i in cuts:
    if not safe_cut(ww,i):unsafe.append((t,i))
   C['expiry dates']+=1;C['expiry cuts']+=E
   if E>1:ties.append((t,E))
   if last_exp is not None:
    d=t-last_exp;mingap=d if mingap is None else min(mingap,d)
    if d<=8:short.append((last_exp,t))
   last_exp=t
  return v[3:],m[3:]
 save()
 while t<T:
  if t==guard:
   x,y=mag(104,k);assert w[0]<0 and w[1]==1 and w[2]>5 and not any(marks[:3]);left=D(106,k)-t+2;assert left>5
   full=(-10**(len(str(T))+3),1,left,-x,-y,1,2)+w
   deep=w[3:];dm=marks[3:];B=w[2]
   for j in range(3):
    full=step(full);deep,dm=do_one(deep,dm,B-j,t+j)
    if j<2:
     assert full[9:]==deep and len(full[5:])==4+len(deep)
     maxlen=max(maxlen,len(full[5:]));maxX=max(maxX,1+potential(deep,dm))
     assert 1+potential(deep,dm)==X0+external+qsum-loss
   assert full[3:6]==(-(x+4),1,y) and full[6]==-2 and full[10:]==deep
   w=full[6:];marks=(False,)*4+dm;t+=3;k+=1;guard=D(104,k);external+=1
   X=potential(w,marks);assert X==X0+external+qsum-loss
  else:
   info=stable(w)
   if info is not None:
    assert not any(marks)
    gs,rs=info;h=min([guard-t,T-t]+[w[j+1]-2 for j in rs]+([nextsnap-t] if nextsnap is not None else []));assert h>=0
    if h:
     w=jump(w,h,info);t+=h;C['jumps']+=1;C['skipped']+=h
     assert potential(w,marks)==X;save();continue
   if t==T:break
   w,marks=do_one(w,marks,guard-t+2,t);t+=1;C['literal']+=1
   X=potential(w,marks);assert X==X0+external+qsum-loss
  maxX=max(maxX,X);maxlen=max(maxlen,len(w));save()
  if len(str(t))>lastreport:
   lastreport=len(str(t));print('t',t,'len',len(w),'maxlen',maxlen,'X',X,'maxX',maxX,'Q',qsum,'L',loss,'external',external,flush=True)
 assert t==T
 if outname:Path(outname).write_text('\n'.join(lines)+'\n')
 print('final',t,'len',len(w),'maxlen',maxlen,'X',X,'maxX',maxX,'Q',qsum,'L',loss,'external',external,'counts',C,'ties',ties,'short',short,'unsafe',unsafe,'positive',pos,flush=True)
 return w,marks
if __name__=='__main__':run_audit(int(sys.argv[1]),[10000,20000,50000,100000,200000,500000,1000000] if len(sys.argv)>2 else [],'snapshots.txt' if len(sys.argv)>2 else None)
