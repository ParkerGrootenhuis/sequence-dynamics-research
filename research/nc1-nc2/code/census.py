from cuts import *
import json,random,csv
from pathlib import Path
D=Path(__file__).parent

def onecert(v,r,h=24,cap=100):
 from explore import guard
 orig=r; phases=[]
 for t in range(h):
  if not r or r[0]==v:return None
  phases.append((runs(r)[0][1],r[0]))
  r=guard(r)
  if r[:len(orig)]==orig:return phases
  r=r[:cap]
 return None

def minone(v,r,p):
 for n in range(3,len(r)+1):
  if onecert(v,r[:n],p):return r[:n]
 return r

def mintwo(l,r,p):
 changed=True
 while changed:
  changed=False
  for i in (0,1):
   ll,rr=(l[1:],r) if i==0 else (l,r[:-1])
   if cert(ll,rr,2,p):l,r=ll,rr;changed=True
 return l,r

def collect(s,t):
 a=(1,)
 for _ in range(t):a=step(a,s)
 rr=runs(a); pos=[];j=0
 for v,k in rr:pos.append(j);j+=k
 lib={};random.seed(2026+s)
 # use prior certificates as seeds
 for l,r,p,i in json.load(open(D/f'cuts{s}.json')):
  l,r=tuple(l),tuple(r)
  if s==1:
   p=onecert(l[-1],r);r=minone(l[-1],r,len(p));lib[(l[-1],r)]=onecert(l[-1],r)
  else:
   l,r=mintwo(l,r,len(p));lib[(l,r)]=cert(l,r,2)
 sample=random.sample(range(12,len(rr)-12),min(12000,len(rr)-24))
 for i in sample:
  if s==1:
   v=rr[i-1][0];r=expand(rr[i:i+12]);p=onecert(v,r)
   if p:
    r=minone(v,r,len(p));lib[(v,r)]=onecert(v,r)
  else:
   l,r=expand(rr[i-12:i]),expand(rr[i:i+12]);p=cert(l,r,2,18,100)
   if p:
    l,r=mintwo(l,r,len(p));lib[(l,r)]=cert(l,r,2)
 print('s',s,'initial lib',len(lib),flush=True)
 # phase rotations using proven guarded maps and minimize
 for (l,r),p in list(lib.items()):
  for _ in range(len(p)-1):
   if s==1:
    from explore import guard
    r=guard(r);r=r[:150]
    if onecert(l,r,len(p)):
     z=minone(l,r,len(p));lib[(l,z)]=onecert(l,z)
   else:
    l,r=evolve(l,r,s);l=l[-150:];r=r[:150]
    if cert(l,r,2,len(p)):
     ll,rrr=mintwo(l,r,len(p));lib[(ll,rrr)]=cert(ll,rrr,2)
 print('s',s,'rotated lib',len(lib),Counter(len(p) for p in lib.values()),flush=True)
 with open(D/f'library{s}.json','w') as f:json.dump([[l,r,p] for (l,r),p in lib.items()],f)
 # enumerate actual cut positions at each generation
 a=(1,); out=[]
 for i in range(t+3):
  if i>=10:
   # pattern matching using bytes.find, includes cut inequality as certificate
   b=bytes(a); hits={}
   for (l,r),p in lib.items():
    lb=bytes([l]) if s==1 else bytes(l); rb=bytes(r); w=lb+rb;j=b.find(w)
    while j>=0:
     hits[j+len(lb)]=(l,r,p);j=b.find(w,j+1)
   lens=[b-a for a,b in zip([0]+sorted(hits),sorted(hits)+[len(b)])]
   out.append([s,i,len(b),len(hits),max(lens),sum(x for x in lens if x<=100),sum(x for x in lens if x<=1000)])
   if i==t:print('census',out[-1],flush=True)
  a=step(a,s)
 with open(D/f'coverage{s}.csv','w') as f:
  w=csv.writer(f);w.writerow(['variant','generation','population','matched_cuts','max_fragment','population_fragments_le100','population_fragments_le1000']);w.writerows(out)
if __name__=='__main__':
 collect(1,30);collect(2,27)
