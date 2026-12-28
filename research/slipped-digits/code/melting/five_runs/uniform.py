# FIVE_RUN_TAILS.md, by ChatGPT, 27 December 2026. The upper bound, sections 3 and 4.
#   python3 uniform.py [h ...]        h = g - S, with -42 and 43 for everything beyond; default: all.  An error means: not proved
#   python3 uniform.py --control      (by Claude) asks for one place less at h = 8.  Walks of S + 8 exist, so this has to fail
from itertools import product
def tails():
 n=5;s=2
 for v in product('123',repeat=n):
  if any(x==y for x,y in zip(v,v[1:]+v[:1])):continue
  for k in product('123',repeat=n):
   if all(int(k[j])==1+(k[(j+s)%n]==v[j])+(k[(j+s+1)%n]==v[j]) and k[(j+s+1)%n] in (v[j],v[(j+1)%n]) for j in range(n)):
    yield ''.join(v),''.join(k)
# close periodic B states (phase, insertions already seen, previous inserted?)
def pre(V,K):
 states={(p,0,0) for p in range(5)}
 while True:
  old=states.copy()
  for p,r,b in old:
   w=V[p];c=K[(p+3+r)%5]
   if (b and w==V[(p+2)%5]) or (not b and c not in (w,V[(p+1)%5])):continue
   states.add(((p-1)%5,r,0))
   if not b and c==w:states.add(((p-1)%5,r+1,1))
  if states==old:return states
P=70; W=95
def solve(V,K,H,limit=9):
 # H actual g-S, or -42,43 to stand for extremes
 split=H in (-42,43)
 # N=min(g,2S-g), z=i-N, first terminal check N+C
 C=29 if split else limit+abs(H)
 def v(t):return V[-t%5]
 def k(t):return K[-t%5]
 def machine(t,r=0,b=0):
  return (t,r,v(t-2)+v(t-1),b,not r)
 # A paid, lengths prefix, kept digit prefix, last digits, insertion bit,
 # digit producer, optional count producer, queued digits, queued lengths
 sec=[None]
 if split:
  sec=[machine(H-1)]
  if H>0:sec=[machine(H-1,r,b) for p,r,b in pre(V,K) if p==(1-H)%5]
 init={(0,'','',v(-2)+v(-1),0,machine(0),cm,'', ''.join(k(j) for j in range(H-1,0)) if H<=0 and not split else '') for cm in sec}
 def advance(state,i,z,extra=False):
  u,L,E,D,prev,M,R,Q,F=state
  def stream(m,second):
   j,r,ds,b,seed=m # j is position relative to i
   pos=i+j
   # B digit source = j+i-g. B count source = j+i-S-r
   digit=z+j-max(2*H,0)
   length=z+j-abs(H)-r
   if z<=-W-1:assert digit<0 and length<0
   if i>=150:assert pos>0
   if split:
    if second:
     assert digit<0
     if H<0:assert length<0
    else:
     assert length<0
     if H>0:assert digit<0
   def count(l,t):
    if l<0:return k(t-2-r)
    assert l<P
    return L[l] if l<len(L) else '?'
   assert digit<P and length<P
   if digit>=len(E) or length>=len(L):
    assert not extra
    return
   w=v(pos) if digit<0 else E[digit]
   if w==ds[-1]:return
   # allow preset tail entries before the actual search start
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
 # ordinary before feedback
 def step(states,i,z):
  return {y for x in states for y in advance(x,i,z)}
 start=4 if H==43 else 5 if H==-42 else (2-abs(H))%5
 if not start:start=5
 if not split:
  while start+abs(H)<27:start+=5
 if split and H>0:assert start==4 # N = 2S-g
 # compute common prefix until N. Before i=N-W no feedback.
 frontier=init;at=0;prev=None;peak=0
 for N in range(start,500,5):
  cut=max(0,N-W)
  while at<cut:
   assert all(len(e)==P for u,l,e,*rest in frontier) if at>=150 else True
   frontier=step(frontier,at,-W-1)
   at+=1
  if cut>=150:assert all(len(x[2])==P and len(x[1])==P for x in frontier)
  if cut>=155 and frontier==prev:
   return N,peak
  prev=frontier
  now=frontier
  for i in range(cut,N+C):
   if not now:break
   peak=max(peak,len(now))
   now=step(now,i,i-N)
  if now and (split or any(any(advance(x,N+C,C,True)) for x in now)):
   raise AssertionError(('ESCAPE',V,K,H,N,len(now)))
 raise Exception('no cycle')
if __name__=='__main__':
 import sys
 if sys.argv[1:]==['--control']:
  try:
   for V,K in tails():solve(V,K,8,8)
  except AssertionError as e:
   assert e.args[0][0]=='ESCAPE';print('control: the walks of S + 8 are seen');sys.exit()
  raise Exception('the control should have failed')
 Hs=list(map(int,sys.argv[1:])) or list(range(-42,44,5))
 for H in Hs:
  a=[solve(V,K,H) for V,K in tails()]
  print(H,max((r for r in a if r),default=0),a.count(False),flush=True)
