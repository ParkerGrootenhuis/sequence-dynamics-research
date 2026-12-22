from explore import runs,step
from collections import Counter
from pathlib import Path
import json
D=Path(__file__).parent

def split(a,R):
 a=bytes(a);cuts=[0];i=0
 while True:
  j=a.find(b'\x03\x03\x03',i)
  if j<0:break
  if j>0 and j+3<len(a) and a[j-1]!=3 and a[j+3]!=3:cuts.append(j)
  i=j+3
 cuts.append(len(a))
 return [(a[l:r],3 if r<len(a) else R) for l,r in zip(cuts,cuts[1:])]
def advance(z):
 a,R=z;return split(step(a,2,0,R),R)
def build(limit=20000,maxlen=10000):
 root=(b'\x01',0);states=[root];ids={root:0};edges=[];i=0
 while i<len(states) and i<limit:
  z=states[i]
  if len(z[0])>maxlen:edges.append(None);i+=1;continue
  ch=Counter(advance(z));row={}
  for x,c in ch.items():
   if x not in ids:ids[x]=len(states);states.append(x)
   row[ids[x]]=c
  edges.append(row);i+=1
 edges.extend([None]*(len(states)-len(edges)))
 print('graph',len(states),sum(e is None for e in edges),'maxlen',max(len(z[0]) for z in states))
 for i,z in enumerate(states):
  if edges[i] is None: print('frontier',i,len(z[0]),z[0][:50],z[0][-50:])
 json.dump({'states':[[list(a),R] for a,R in states],'edges':edges},open(D/'stable_graph.json','w'))
 return states,edges
if __name__=='__main__':build()
