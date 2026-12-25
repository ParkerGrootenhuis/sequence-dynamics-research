import sys,json, time
from collections import Counter
from pathlib import Path
D=Path(__file__).parent
sys.path.insert(0,str(D/'neighbour_count_poly'))
from grammar import Grammar,period
from explore import runs,step
# signal=(finite prefix, primitive repeating period), canonicalized

def signal(pre,cyc):
 pre=tuple(pre);cyc=period(cyc)
 while pre and pre[-1]==cyc[-1]:
  pre=pre[:-1];cyc=cyc[-1:]+cyc[:-1]
 return (pre,cyc)
def head(s):return (s[0] or s[1])[0]
def tail(s):
 p,c=s
 return signal(p[1:],c) if p else ((),c[1:]+c[:1])
def prepend(x,s):return signal((x,)+s[0],s[1])
class Anticipate:
 def __init__(self,h,library=None):
  self.h=h;self.g=Grammar(2);self.lib=self.g.lib if library is None else library
 def split(self,a,L,R):
  cuts={};b=a;rev=[];l=L;r=R
  for h in range(self.h+1):
   for w,k,sl,sr in self.lib:
    i=b.find(w)
    while i>=0:
     j=i+k;ls=((),sl);rs=((),sr)
     for m in reversed(rev):
      if j not in m:break
      j,lk,rk=m[j];ls=prepend(lk,ls);rs=prepend(rk,rs)
     else:
      val=(ls,rs)
      if j in cuts:assert cuts[j]==val,(j,cuts[j],val)
      cuts[j]=val
     i=b.find(w,i+1)
   if h==self.h:break
   rr=runs(b);m={};pos=0
   for i,(v,n) in enumerate(rr[:-1]):
    pos+=n;m[2*(i+1)]=(pos,n,rr[i+1][1])
   rev.append(m);b=bytes(step(b,2,head(l),head(r)));l=tail(l);r=tail(r)
  start=0;out=[]
  for j,(ls,rs) in sorted(cuts.items()):
   out.append((a[start:j],L,rs));start=j;L=ls
  out.append((a[start:],L,R));return out
 def advance(self,z):
  a,L,R=z;return self.split(bytes(step(a,2,head(L),head(R))),tail(L),tail(R))
 def graph(self,limit=30000,maxlen=20000):
  root=(b'\x01',((),(0,)),((),(0,)));states=[root];ids={root:0};edges=[];start=time.time()
  for i,z in enumerate(states):
   if i>=limit or len(z[0])>maxlen:raise RuntimeError(('limit',i,len(states),len(z[0])))
   row={}
   for x,c in Counter(self.advance(z)).items():
    if x not in ids:ids[x]=len(states);states.append(x)
    row[ids[x]]=c
   edges.append(row)
   if i%1000==0:print('progress',self.h,i,len(states),round(time.time()-start,1),flush=True)
  print('RESULT',self.h,len(states),'words',len(set(a for a,l,r in states)),'maxlen',max(len(a) for a,l,r in states),'total length',sum(len(a) for a,l,r in states),'time',time.time()-start,flush=True)
  return {'states':[[list(a),l,r] for a,l,r in states],'edges':edges}
if __name__=='__main__':
 h=int(sys.argv[1]);d=Anticipate(h).graph();json.dump(d,open(D/f'anticipation_{h}.json','w'),separators=(',',':'))
