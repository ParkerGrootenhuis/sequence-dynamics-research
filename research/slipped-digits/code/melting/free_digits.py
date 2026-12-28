"""FREE_DIGITS.md, by Claude: tails whose LENGTHS repeat every d runs, S = s mod d.  The digits may repeat late, or never.
No walk of S + LIM places at any slip S >= S0, by the method of short_tails.py.  A digit is kept as a set, and decided only when a rule asks.

  python3 free_digits.py FROM TO [CORES]    all classes (d, s) with d = FROM..TO but the open ones
  python3 free_digits.py --control          walks that exist must not be excluded

The assertions are the test.  One that fails means: not proved."""
import sys,time
if not __debug__:sys.exit('run without -O')
from multiprocessing import Pool
sys.setrecursionlimit(20000)
OPEN={(6,1),(6,4),(17,1)}
# (C, H, LIM, S0), and the classes that need more room
USUAL=(50,66,21,80);SPECIAL={(13,5):(75,92,21,80),(15,1):(75,92,21,80),(17,7):(75,92,21,80),(17,15):(75,92,21,80),(17,8):(50,66,40,120)}
def setup(d,s_,C,H,lim,s0):
 global n,s,C0,HO,P,W,SAT,LIM,S0
 n,s,C0,HO,LIM,S0=d,s_,C,H,lim,s0;P=70+4*n;W=95+4*n;SAT=150+8*n
def tails(d,s):
 """All rotations of (digit sets, lengths).  The lengths repeat every d runs, no less; the sets are those of Theorem Y in
 READING_FROZEN_RUNS.md, as bit masks: 1, 2, 4 for the digits 1, 2, 3"""
 out=[]
 for w in range(2**d):
  e=[w>>j&1 for j in range(d)]
  # a run that takes both its counts needs two equal ones
  if any(e[j]>e[(j+1)%d] and e[(j+s)%d]-e[(j+s+1)%d]!=e[(j+s+1)%d]-e[(j+s+2)%d] for j in range(d)):continue
  if any(e[r:]+e[:r]==e for r in range(1,d)):continue
  K=[2+e[j]-e[(j+1)%d] for j in range(d)];D=[]
  for j in range(d):
   a,b=K[(j+s)%d],K[(j+s+1)%d]
   D.append(sum(1<<(x-1) for x in (1,2,3) if (x==a)==(e[j]==1) and (x==b)==(e[(j+1)%d]==0)))
  if all(D) and not any(D[j]==D[j-1] and D[j] in (1,2,4) for j in range(d)):out.append((tuple(D),''.join(map(str,K))))
 return out
ONE=(1,2,4)
def narrow(w,y,z,b,c,f):
 """run with digit set w after digits y, z (y nearest), b: the run before was inserted; counts c,f (as masks).
 Yields (w', y', length if ordinary, may insert)"""
 for wc in (0,1):
  w1=w&c if wc else w&~c
  if not w1:continue
  y1=y
  if wc:
   y1=y&~c
  elif not b:
   y1=y&c            # c has to be the digit before
  if not y1:continue
  for wf in ((0,1) if c!=f else (wc,)):
   w2=w1&f if wf else w1&~f
   if not w2:continue
   y2=y1
   if y2 in ONE:w2&=~y2
   if b and z in ONE:w2&=~z
   if not w2:continue
   if w2 in ONE:
    y2&=~w2
    if not y2:continue
   yield w2,y2,1+wc+wf,wc and not b
M=lambda ch:1<<(int(ch)-1)
def pre(V,K):
 st={(p,0,0,V[(p+1)%n],V[(p+2)%n]) for p in range(n)};todo=list(st)
 while todo:
  p,r,b,y,z=todo.pop();assert r<=2*n*n+1,'insertions without limit'
  c=M(K[(p+s+1+r)%n]);f=M(K[(p+s+r)%n])
  for w,y1,l,may in narrow(V[p],y,z,b,c,f):
   for t in [((p-1)%n,r,0,w,y1)]+([((p-1)%n,r+1,1,w,y1)] if may else []):
    if t not in st:st.add(t);todo.append(t)
 return st
def solve(V,K,H):
 split=abs(H)>=HO;C=C0 if split else LIM+abs(H)
 def v(t):return V[-t%n]
 def k(t):return K[-t%n]
 def machine(t,r=0,b=0,y=None,z=None):return (t,r,y or v(t-1),z or v(t-2),b,not r)
 sec=[None]
 if split:
  sec=[machine(H-1)]
  if H>0:sec=[machine(H-1,r,b,y,z) for p,r,b,y,z in pre(V,K) if p==(1-H)%n]
 # sets of end states that a state of B can still reach while it reads only the tail
 reach={}
 if split and H>0:
  G=pre(V,K)
  def nxt(q):
   p,r,b,y,z_=q
   c=M(K[(p+s+1+r)%n]);f=M(K[(p+s+r)%n]);o=[]
   for w,y1,l,may in narrow(V[p],y,z_,b,c,f):
    o.append(((p-1)%n,r,0,w,y1))
    if may:o.append(((p-1)%n,r+1,1,w,y1))
   return o
  ends=[q for q in G if q[0]==(1-H)%n];back={}
  for q in G:
   for x in nxt(q):back.setdefault(x,[]).append(q)
  for q in ends:
   se={q};td=[q]
   while td:
    for x in back.get(td.pop(),()):
     if x not in se:se.add(x);td.append(x)
   for x in se:reach.setdefault(x,set()).add(q)
  Rm=max(q[1] for q in G)
 def fits(m,i,tg):
  # m: first copy (relative depth, r, y, z, b); its depth now is below HO-1 for sure
  if tg is None or i+m[0]>=HO-1:return True
  return tg in reach.get(((-(i+m[0]))%n,m[1],m[4],m[2],m[3]),())
 init={(0,'',(),v(-1),v(-2),0,machine(0),cm+((((1-H)%n,cm[1],cm[4],cm[2],cm[3]),) if H>0 else (None,)) if split else cm,(),''.join(k(j) for j in range(H-1,0)) if H<=0 and not split else '') for cm in sec}
 def advance(state,i,z,extra=False):
  u,L,E,D1,D2,prev,Mm,R,Q,F=state
  def stream(m,second):
   j,r,y,zz,b,seed=m[:6];pos=i+j
   digit=z+j-max(2*H,0);length=z+j-abs(H)-r
   if z<=-W-1:assert digit<0 and length<0,'W'
   if i>=SAT-n:assert pos>0,'pos'
   if split:
    if second:
     assert digit<0,'sign'
     if H<0:assert length<0,'sign'
    else:
     assert length<0,'sign'
     if H>0:assert digit<0,'sign'
   assert digit<P and length<P,'P'
   if digit>=len(E) or length>=len(L):
    assert not extra,'extra'
    return
   w=v(pos) if digit<0 else E[digit]
   if not split and digit<0 and length>=0 and seed:
    w0=w&~y if y in ONE else w
    if w0:yield (j+1,r,w0,y,0,True),w0,k(pos),0
   cnt=lambda l,t:M(k(t-s-r) if l<0 else L[l])
   for w1,y1,l,may in narrow(w,y,zz,b,cnt(length-1,pos-1),cnt(length,pos)):
    yield (j+1,r,w1,y1,0,seed and length<0),w1,str(l),0
    if may and (second or pos>0):yield (j+1,r+1,w1,y1,1,False),w1,'1',1
  if extra:
   if Q or Mm[0]>Mm[1] or Mm[4]:yield True
   else:yield from stream(Mm,False)
   return
  if not Q or (not split and len(F)<2):
   for m,w,l,ins in stream(Mm,False):
    f=F
    if not split and Mm[0]>=H-u-1:f+=l
    if split and not fits(m,i,R[6]):continue
    yield from advance((u,L,E,D1,D2,prev,m,R,Q+(() if ins else (w,)),f),i,z)
   return
  if split and len(F)<2:
   for m,w,l,ins in stream(R,True):
    yield from advance((u,L,E,D1,D2,prev,Mm,m+(R[6],),Q,F+l),i,z)
   return
  def shift(m):return (m[0]-1,)+m[1:] if m else None
  for w,y1,l,may in narrow(Q[0],D1,D2,prev,M(F[0]),M(F[1])):
   if i or str(l)!=k(0):yield (u,(L+str(l))[:P],(E+(w,))[:P],w,y1,0,shift(Mm),shift(R),Q[1:],F[1:])
   if may:yield (u+1,(L+'1')[:P],E,w,y1,1,shift(Mm),shift(R),Q[1:],F)
 def step(states,i,z):return {y for x in states for y in advance(x,i,z)}
 start=(2*s%n if H>0 else 0) if split else (s-abs(H))%n
 if not start:start=n
 while start+abs(H)<S0 and not split:start+=n
 frontier=init;at=0;prev=None;peak=0
 for N in range(start,2000,n):
  cut=max(0,N-W)
  while at<cut:
   frontier=step(frontier,at,-W-1);at+=1
   if len(frontier)>200000:raise AssertionError('too many states')
  if cut>=SAT:assert all(len(x[2])==P and len(x[1])==P for x in frontier),'saturated'
  if cut>=SAT+n and frontier==prev:return N,peak
  prev=frontier;now=frontier
  for i in range(cut,N+C):
   if not now:break
   peak=max(peak,len(now));now=step(now,i,i-N)
   if peak>200000:raise AssertionError('too many states')
  if now and (split or any(any(advance(x,N+C,C,True)) for x in now)):raise AssertionError('ESCAPE %s %s h=%d N=%d S=%d'%(V,K,H,N,N+abs(H)))
 raise AssertionError('no cycle')
def first(V,K,n,s):
 """states of A while it reads only the tail, if it starts with an insertion at place 0; most insertions R, longest path (None: endless)"""
 c=M(K[(s+1)%n]);f=M(K[s%n]);st={}
 for w,y1,l,may in narrow(V[0],V[1%n],V[2%n],0,c,f):
  if may:st[((-1)%n,1,1,w,y1)]=1
 todo=list(st);succ={}
 while todo:
  q=todo.pop();p,r,b,y,z=q;c=M(K[(p+s+1+r)%n]);f=M(K[(p+s+r)%n]);o=[]
  for w,y1,l,may in narrow(V[p],y,z,b,c,f):
   o.append(((p-1)%n,r,0,w,y1))
   if may:o.append(((p-1)%n,r+1,1,w,y1))
  succ[q]=o
  for t in o:
   if t not in st:st[t]=1;todo.append(t)
 if not st:return 0,0
 R=max(q[1] for q in st);dep={};col={}
 # longest path, endless if there is a cycle
 cyc=False
 for q0 in list(st):
  if q0 in col:continue
  stack=[(q0,iter(succ[q0]))];col[q0]=1
  while stack:
   q,it=stack[-1]
   for t in it:
    if col.get(t)==1:cyc=True
    elif t not in col:col[t]=1;stack.append((t,iter(succ[t])));break
   else:
    dep[q]=1+max((dep.get(t,0) for t in succ[q]),default=0);col[q]=2;stack.pop()
 return R,(None if cyc else 1+max(dep.values()))
def boxrun(V,K,n,N,D,e,C0,LIM):
 z=N+D;S=z+e;h=e+D
 k=lambda i:M(K[-i%n]);v=lambda i:V[-i%n]
 L=[];E=[];B=[];cap=min(z+C0,S+LIM)
 def go(i,u,r,b,prev,ay,az,by,bz):
  if i>=cap:return True
  t=i-u
  if t>=z and t-z==len(B):
   w=v(t+h) if t<S else E[t-S];j=t-N-r;assert 0<=j<len(L)
   for w1,y1,l,may in narrow(w,by,bz,b,L[j-1] if j else k(-1),L[j]):
    B.append(1<<(l-1))
    if go(i,u,r,0,prev,ay,az,w1,y1):return True
    B.pop()
    if may:
     B.append(1)
     if go(i,u,r+1,1,prev,ay,az,w1,y1):return True
     B.pop()
   return False
  c=B[t-z-1] if t>z else k(t+h-1);f=B[t-z] if t>=z else k(t+h)
  for w1,y1,l,may in narrow(v(i),ay,az,prev,c,f):
   if i:
    E.append(w1);L.append(1<<(l-1))
    if go(i+1,u,r,b,0,w1,y1,by,bz):return True
    E.pop();L.pop()
   if may and u<e:
    L.append(1)
    if go(i+1,u+1,r,b,1,w1,y1,by,bz):return True
    L.pop()
  return False
 return go(0,0,0,0,0,v(-1),v(-2),v(z+h-1),v(z+h-2))
def given(V,K):
 """The digits of B are given beyond place S: all cases in the box"""
 R,far=first(V,K,n,s)
 if not R:return
 box=max(C0+R+(R+1)*(n+3)+2,HO)+n;ebox=max(C0+2*R+n,HO)+n
 for N in range((2*s-1)%n+1,box+1,n):
  for D in range(1,box+1):
   if far is not None and N+D>far+1:break # A breaks down before it leaves the tail
   for e in range((-s-D-1)%n+1,ebox+1,n):
    if D+e>=HO:assert not boxrun(V,K,n,N,D,e,C0,LIM),'ESCAPE given digits %s %s N=%d D=%d e=%d'%(V,K,N,D,e)
def heights(d,s,HO):
 lo=max(h for h in range(-HO-d+1,-HO+1) if (h+s)%d==0);hi=min(h for h in range(HO,HO+d) if (h+s)%d==0);return range(lo,hi+1,d)
def job(z):
 d,s_,V,K,H=z
 try:
  if H is None:setup(d,s_,*USUAL);given(V,K)
  else:setup(d,s_,*SPECIAL.get((d,s_),USUAL));solve(V,K,H)
  return z,None
 except AssertionError as e:return z,str(e) or 'assertion'
if __name__=='__main__':
 if sys.argv[1]=='--control':
  # d, s, h, x: walks of S + x places exist (exact search), so they must not be excluded
  for d,s_,h,x in ((5,2,8,8),(5,2,-2,8),(6,1,17,14),(9,4,5,5)):
   setup(d,s_,29,42,x,35)
   try:
    for V,K in tails(d,s_):solve(V,K,h)
   except AssertionError as e:assert str(e).startswith('ESCAPE'),e;print('control d=%d S=%d mod %d h=%d: walks of S+%d are seen'%(d,s_,d,h,x));continue
   sys.exit('the control should have failed')
  sys.exit()
 a,b=int(sys.argv[1]),int(sys.argv[2]);J=[];cl={}
 for d in range(a,b+1):
  for s_ in range(d):
   T=tails(d,s_)
   if not T:continue
   if (d,s_) in OPEN:print('open: lengths of %d, S = %d mod %d'%(d,s_,d));continue
   HO_=SPECIAL.get((d,s_),USUAL)[1];cl[d,s_]=len(T)//d
   J+=[(d,s_,V,K,H) for V,K in T for H in (None,*heights(d,s_,HO_))]
 with Pool(int(sys.argv[3]) if len(sys.argv)>3 else None) as pool:
  for z,e in pool.imap_unordered(job,sorted(J,key=lambda z:-z[0])):assert e is None,(z,e)
 print('lengths that repeat every %d to %d runs: %d classes, %d patterns, all proved'%(a,b,len(cl),sum(cl.values())))
