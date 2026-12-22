from anchor import anchor_step,f,cert
import json,time
from functools import lru_cache

def norm(pre,cyc):
 for d in range(1,len(cyc)+1):
  if len(cyc)%d==0 and cyc==cyc[:d]*(len(cyc)//d):cyc=cyc[:d];break
 while pre and pre[-1]==cyc[-1]:pre=pre[:-1];cyc=cyc[-1:]+cyc[:-1]
 return pre,cyc

def advance(sig):
 p,c=sig
 return (p[1:],c) if p else (p,c[1:]+c[:1])
def val(sig):return (sig[0] or sig[1])[0]
@lru_cache(None)
def find(r):
 for n in (4,8,12,16,24):
  if n>len(r):break
  p=cert(r[:n],h=90,cap=60)
  if p:return norm(p[0],p[1])
 return None

def evolve(state):
 r,edge,w,sig=state
 fs=[f(a) for a in r]+[val(sig)];o=[]
 if edge and fs[0]!=r[0][0]:o.append((fs[0],1))
 for i,(v,k) in enumerate(r):
  z=fs[i+1];nxt=r[i+1][0] if i+1<len(r) else w
  o.append((v,1+(fs[i]==v)+(z==v)))
  if z and z!=v and z!=nxt:o.append((z,1))
 return tuple(o),edge,w,advance(sig)

@lru_cache(None)
def driven(r,w,sig):
 seen={};ph=[];a=(r,False,w,sig)
 for t in range(max(120, 4*len(sig[1])+len(sig[0]))):
  if a in seen:
   i=seen[a];return norm(tuple(ph[:i]),tuple(ph[i:]))
  if len(a[0])>160:return None
  seen[a]=t;ph.append(f(a[0][0]));a=evolve(a)
 return None

@lru_cache(None)
def findlong(r):
 for n in (24,40,64):
  if n>len(r):break
  p=cert(r[:n],h=260,cap=180)
  if p:return norm(p[0],p[1])
 return None

def split(state):
 r,edge,w,sig=state;out=[];last=0
 for j in range(1,len(r)):
  p=find(r[j:j+24])
  if not p and len(r)-j<=16:p=driven(r[j:],w,sig)
  if not p and len(r)>36:p=findlong(r[j:j+64])
  if p:out.append((r[last:j],edge and last==0,r[j][0],p));last=j
 out.append((r[last:],edge and last==0,w,sig));return out

def build(limit=100000,maxword=1000,resume=False):
 states=[(((1,1),),True,0,((),(0,)))];idx={states[0]:0};rows=[];start=time.time()
 if resume:
  def tup(x):return tuple(tup(y) for y in x) if isinstance(x,list) else x
  old=json.load(open("graph.json"));states=[tup(a) for a in old["states"]];rows=old["rows"];idx={a:i for i,a in enumerate(states)}
 for i in range(len(rows),limit+1):
  if i>=len(states):break
  s=states[i]
  if i%1000==0:print('i',i,'states',len(states),'maxword',max(len(a[0]) for a in states),'time',time.time()-start,flush=True)
  if i>=limit or len(s[0])>maxword:break
  child=split(evolve(s));row=[]
  for a in child:
   if a not in idx:idx[a]=len(states);states.append(a)
   row.append(idx[a])
  rows.append(row)
 print('END',len(rows),len(states),max(len(a[0]) for a in states),time.time()-start,flush=True)
 with open('graph.json','w') as fh:json.dump({'states':states,'rows':rows},fh)
 return states,rows
if __name__=='__main__':build()
