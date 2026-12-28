"""SHORT_TAILS.md: for a frozen tail with the shortest period n (digits and lengths together), at the slips S = s mod n with S >= 80, no walk from it
has S + 21 places.  The method is that of uniform.py and seed.py in five_runs/ (by ChatGPT), for every n (by Claude).

  python3 short_tails.py FROM TO [CORES]     all tails with n = FROM..TO runs.  The class n = 6, s = 4 has to fail (minutes for 20 runs)
  python3 short_tails.py --control           walks that exist must not be excluded
  python3 short_tails.py --insertions TO     section 3 only: rows that read only frozen runs, for tails of up to TO runs

Do not run it with python -O: the assertions are the test.  One that fails means: not proved with this setting (C, HO).  Then the next setting is tried."""
import sys
if not __debug__:sys.exit('run without -O')
from itertools import product
from multiprocessing import Pool
import numpy as np
SETTINGS=((29,42),(50,66),(75,92))
EXCEPTION=(6,4) # here walks of 2S + 8 places exist (SHORT_TAILS.md): tried with the first setting and h = 8 only
def setup(n_,s_,C_,HO_,lim=21,s0=80):
 global n,s,C0,HO,P,W,SAT,LIM,S0
 n,s,C0,HO,LIM,S0=n_,s_,C_,HO_,lim,s0; P=70+4*n; W=95+4*n; SAT=150+8*n
def circles(n,s):
 """All frozen circles of n runs (digits, lengths), up to rotation.  Bit e[j]: the count between run j-1 and run j is of run j.
 Then the lengths are 2+e[j]-e[j+1], and the length at j+s is the digit of run j (e[j]=1) or of run j-1 (e[j]=0)."""
 e=((np.arange(2**n,dtype=np.uint32)[:,None]>>np.arange(n,dtype=np.uint32))&1).astype(np.int8)
 for j in range(n): # run j takes both its counts: they have to be equal
  a=lambda t:2+e[:,(j+s+t)%n]-e[:,(j+s+t+1)%n]
  e=e[~((e[:,j]==1)&(e[:,(j+1)%n]==0)&(a(0)!=a(1)))]
 out=set()
 for b in e.tolist():
  k=[2+b[j]-b[(j+1)%n] for j in range(n)]
  ch=[{k[(j+s)%n]} if b[j] else {k[(j+s+1)%n]} if not b[(j+1)%n] else {1,2,3}-{k[(j+s)%n],k[(j+s+1)%n]} for j in range(n)]
  for v in product(*ch):
   if all(v[j]!=v[j-1] and k[j]==1+(k[(j+s)%n]==v[j])+(k[(j+s+1)%n]==v[j]) for j in range(n)):
    r=[(''.join(map(str,v[i:]+v[:i])),''.join(map(str,k[i:]+k[:i]))) for i in range(n)]
    if len(set(r))==n:out.add(min(r))
 return sorted(out)
def rotations(T):return sorted({(v[r:]+v[:r],k[r:]+k[:r]) for v,k in T for r in range(n)})
def pre(V,K):
 """Section 3: a row that reads only frozen runs.  All its states (place, insertions, was the last run inserted)."""
 n=len(V);states={(p,0,0) for p in range(n)};todo=list(states)
 while todo:
  p,r,b=todo.pop();assert r<=2*n*n+1,'insertions without limit'
  w=V[p];c=K[(p+s+1+r)%n]
  if (b and w==V[(p+2)%n]) or (not b and c not in (w,V[(p+1)%n])):continue
  for z in [((p-1)%n,r,0)]+([((p-1)%n,r+1,1)] if not b and c==w else []):
   if z not in states:states.add(z);todo.append(z)
 return states
def solve(V,K,H):
 # all rows A, B with g - S = H (or beyond, for the two outer values): is there a walk of S + LIM places?
 split=abs(H)>=HO
 C=C0 if split else LIM+abs(H)
 def v(t):return V[-t%n]
 def k(t):return K[-t%n]
 def machine(t,r=0,b=0):return (t,r,v(t-2)+v(t-1),b,not r)
 sec=[None]
 if split:
  sec=[machine(H-1)]
  if H>0:sec=[machine(H-1,r,b) for p,r,b in pre(V,K) if p==(1-H)%n]
 init={(0,'','',v(-2)+v(-1),0,machine(0),cm,'', ''.join(k(j) for j in range(H-1,0)) if H<=0 and not split else '') for cm in sec}
 def advance(state,i,z,extra=False):
  u,L,E,D,prev,M,R,Q,F=state
  def stream(m,second): # the next run of B: a preset one, an old run, or an inserted one
   j,r,ds,b,seed=m
   pos=i+j
   digit=z+j-max(2*H,0)
   length=z+j-abs(H)-r
   if z<=-W-1:assert digit<0 and length<0,'W'
   if i>=SAT-n:assert pos>0,'pos'
   if split:
    if second:
     assert digit<0,'sign'
     if H<0:assert length<0,'sign'
    else:
     assert length<0,'sign'
     if H>0:assert digit<0,'sign'
   def count(l,t):
    if l<0:return k(t-s-r)
    assert l<P,'P'
    return L[l] if l<len(L) else '?'
   assert digit<P and length<P,'P'
   if digit>=len(E) or length>=len(L):
    assert not extra,'extra'
    return
   w=v(pos) if digit<0 else E[digit]
   if w==ds[-1]:return
   if not split and digit<0 and length>=0 and seed:
    yield (j+1,r,ds[-1]+w,0,True),w,k(pos),0
   c=count(length-1,pos-1);f=count(length,pos)
   if (b and w==ds[0]) or (not b and c not in (w,ds[-1])):return
   yield (j+1,r,ds[-1]+w,0,seed and length<0),w,str(1+(w==c)+(w==f)),0
   if not b and c==w and (second or pos>0):
    yield (j+1,r+1,ds[-1]+w,1,False),w,'1',1
  if extra:
   if Q or M[0]>M[1] or M[3]:yield True
   else:yield from stream(M,False)
   return
  if not Q or (not split and len(F)<2):
   for m,w,l,ins in stream(M,False):
    f=F
    if not split and M[0]>=H-u-1:f+=l
    yield from advance((u,L,E,D,prev,m,R,Q+('' if ins else w),f),i,z)
   return
  if split and len(F)<2:
   for m,w,l,ins in stream(R,True):
    yield from advance((u,L,E,D,prev,M,m,Q,F+l),i,z)
   return
  w=Q[0];c,f=F[:2]
  if w==D[-1] or (prev and w==D[0]) or (not prev and c not in (w,D[-1])):return
  def shift(m):return (m[0]-1,)+m[1:] if m else None
  for ins in (0,1):
   if ins and (prev or w!=c):continue
   l='1' if ins else str(1+(w==f)+(w==c))
   if not i and not ins and l==k(0):continue
   yield (u+ins,(L+l)[:P],(E+('' if ins else w))[:P],D[-1]+w,ins,shift(M),shift(R),Q[1:],F[1-ins:])
 def step(states,i,z):return {y for x in states for y in advance(x,i,z)}
 # sum over N: the part before the cut is shared, the end is done for each N until the set of states comes back
 start=(2*s%n if H>0 else 0) if split else (s-abs(H))%n
 if not start:start=n
 while start+abs(H)<S0 and not split:start+=n
 frontier=init;at=0;prev=None;peak=0
 for N in range(start,2000,n):
  cut=max(0,N-W)
  while at<cut:
   frontier=step(frontier,at,-W-1);at+=1;peak=max(peak,len(frontier))
  if cut>=SAT:assert all(len(x[2])==P and len(x[1])==P for x in frontier),'saturated'
  if cut>=SAT+n and frontier==prev:return N,peak
  prev=frontier;now=frontier
  for i in range(cut,N+C):
   if not now:break
   peak=max(peak,len(now));now=step(now,i,i-N)
  if now and (split or any(any(advance(x,N+C,C,True)) for x in now)):raise AssertionError('ESCAPE %s %s h=%d N=%d S=%d'%(V,K,H,N,N+abs(H)))
 raise Exception('no cycle')
def boxrun(V,K,N,D,e): # section 4: B is given beyond place S
 z=N+D;S=z+e;h=e+D
 def k(i):return K[-i%n]
 def v(i):return V[-i%n]
 L=[];E=[];B=[];Y=[];U=[];cap=min(z+C0,S+LIM)
 def go(i,u,r,b):
  if i>=cap:return True
  t=i-u
  if t>=z and t-z==len(B):
   w=v(t+h) if t<S else E[t-S]
   j=t-N-r;assert 0<=j<len(L)
   c=L[j-1] if j else k(-1);p=Y[-1] if Y else v(t+h-1)
   if w==p or (b and w==(Y[-2] if len(Y)>1 else v(t+h-2))) or (not b and c not in (w,p)):return
   Y.append(w)
   for ins in (0,1):
    if ins and (b or c!=w):continue
    B.append('1' if ins else str(1+(c==w)+(L[j]==w)))
    if go(i,u,r+ins,ins):return True
    B.pop()
   Y.pop();return
  w=v(i);c=B[t-z-1] if t>z else k(t+h-1);f=B[t-z] if t>=z else k(t+h);prev=i>0 and i-1 in U
  if (prev and w==v(i-2)) or (not prev and c not in (w,v(i-1))):return
  for ins in (0,1):
   if ins and (prev or c!=w or u>=e):continue
   if not i and not ins:continue
   (U if ins else E).append(i if ins else w);L.append('1' if ins else str(1+(c==w)+(f==w)))
   if go(i+1,u+ins,r,b):return True
   L.pop();(U if ins else E).pop()
 return go(0,0,0,0)
def seeds(V,K):
 R=max(r for p,r,b in pre(V,K));box=max(C0+R+(R+1)*(n+3)+2,HO)+n;ebox=max(C0+2*R+n,HO)+n
 for N in range((2*s-1)%n+1,box+1,n):
  for D in range(1,box+1):
   for e in range((-s-D-1)%n+1,ebox+1,n):
    if D+e>=HO:assert not boxrun(V,K,N,D,e),'ESCAPE given digits %s %s N=%d D=%d e=%d'%(V,K,N,D,e)
def job(z):
 n,s,(C,HO),V,K,H=z;setup(n,s,C,HO);sys.setrecursionlimit(9999)
 try:
  if H is None:seeds(V,K)
  else:solve(V,K,H)
  return z,None
 except AssertionError as e:return z,str(e) or 'assertion'
def heights(n,s,HO):
 lo=max(h for h in range(-HO-n+1,-HO+1) if (h+s)%n==0);hi=min(h for h in range(HO,HO+n) if (h+s)%n==0);return range(lo,hi+1,n)
def main(a,b,cores):
 T={(n,s):t for n in range(a,b+1) for s in range(n) for t in [circles(n,s)] if t}
 print('tails of %d to %d runs: %d classes (n, S mod n), %d tails'%(a,b,len(T),sum(map(len,T.values()))),flush=True)
 todo=sorted(T)
 with Pool(cores) as pool:
  for q,(C,HO) in enumerate(SETTINGS):
   J=[]
   for z in todo:
    setup(*z,C,HO);J+=[(*z,(C,HO),V,K,H) for V,K in rotations(T[z]) for H in ((None,*heights(*z,HO)) if z!=EXCEPTION else (8,))]
   bad={}
   # the big ones first, and nothing more for a class that has failed
   J.sort(key=lambda z:(z[5] is not None,-z[0]))
   for z,e in pool.imap_unordered(job,J,chunksize=1):
    if e:
     assert z[:2]!=EXCEPTION or e.startswith('ESCAPE'),e
     bad.setdefault(z[:2],e)
   print('setting C = %d, |h| up to %d: %d classes proved, %d left'%(C,HO,len(todo)-len(bad),len(bad)),flush=True)
   todo=sorted(z for z in bad if z!=EXCEPTION);failed=[z for z in bad if z==EXCEPTION] if not q else failed
  todo=sorted(todo+failed)
 for z in todo:print('NOT PROVED: n = %d, S = %d mod %d'%(z[0],z[1],z[0]))
 return todo
if __name__=='__main__':
 if sys.argv[1]=='--control':
  # (n, s, h, x): the longest real walk has S + x places.  To exclude walks of S + x has to fail
  for n_,s_,h,x in ((5,2,8,8),(9,4,5,5),(10,2,-2,2),(10,7,3,4),(11,5,6,4),(6,1,5,-1)):
   setup(n_,s_,29,42,x,35);T=rotations(circles(n_,s_))
   try:
    for V,K in T:solve(V,K,h)
   except AssertionError as e:assert str(e).startswith('ESCAPE');print('control n=%d S=%d mod %d: walks of S%+d are seen'%(n_,s_,n_,x));continue
   sys.exit('the control should have failed')
 elif sys.argv[1]=='--insertions':
  for n_ in range(2,int(sys.argv[2])+1):
   m=c=0
   for s_ in range(n_):
    setup(n_,s_,29,42)
    for V,K in circles(n_,s_):c+=1;m=max(m,max(r for p,r,b in pre(V,K)))
   if c:print('n = %d: %d tails, at most %d insertions'%(n_,c,m),flush=True)
 else:
  a,b=int(sys.argv[1]),int(sys.argv[2]);left=main(a,b,int(sys.argv[3]) if len(sys.argv)>3 else None)
  assert left==([EXCEPTION] if a<=6<=b else [])
