import json,collections as C,itertools,time
from pathlib import Path
D=Path(__file__).parent
d=json.load(open(D.parent/'nc2_reduction/maximal_graph.json')); S=d['states']; E=d['ordered_edges']; n=len(S)
pairs=set(p for row in E for p in zip(row,row[1:])); queue=list(pairs)
def nxt(p):return E[p[0]][-1], E[p[1]][0]
for p in queue:
 q=nxt(p)
 if q not in pairs:pairs.add(q);queue.append(q)
color={}; cycles=[];depth={}
for p in sorted(pairs):
 if p in color:continue
 path=[]; idx={};q=p
 while q not in color and q not in idx:
  idx[q]=len(path);path.append(q);q=nxt(q)
 if q in idx:
  cyc=path[idx[q]:]; c=len(cycles);cycles.append(cyc)
  for x in cyc:color[x]=c;depth[x]=0
 for x in reversed(path):
  if x not in color:color[x]=color[nxt(x)];depth[x]=depth[nxt(x)]+1
print('cycles',len(cycles),'lengths',C.Counter(map(len,cycles)),flush=True)
print('basins',sorted(C.Counter(color.values()).items(),key=lambda x:-x[1]),flush=True)
length=[len(s[0]) for s in S]
# group by local pair type; allow cuts only if their eventual cycle is retained and distance <= horizon
# depth cutoff forwards closed; each basin may have its own horizon. -1 removes that basin.
def build(horizons,cap=20000,maxlen=4000,details=False):
 cuts={p for p in pairs if depth[p]<=horizons[color[p]]}; states=[(0,)]; ids={(0,):0};edges=[];m=1;tot=0
 for i,s in enumerate(states):
  le=sum(length[j] for j in s);m=max(m,le);tot+=le
  if len(states)>cap or le>maxlen:return None
  row=[];start=[];last=None
  for j in s:
   for k in E[j]:
    if last is not None and (last,k) in cuts:
     a=tuple(start);ix=ids.get(a)
     if ix is None:ix=len(states);ids[a]=ix;states.append(a)
     row.append(ix);start=[]
    start.append(k);last=k
  a=tuple(start);ix=ids.get(a)
  if ix is None:ix=len(states);ids[a]=ix;states.append(a)
  row.append(ix);edges.append(row)
 if details:return {'compound_states':states,'ordered_edges':edges,'horizons':horizons,'cycles':cycles}
 return (len(states),m,tot)
if __name__=='__main__':
 hmax=max(depth.values());print('max depth',hmax,flush=True)
 for h in [0,1,2,3,4,5,6,8,10,12,16,20,hmax]:
  print('uniform',h,build([h]*len(cycles)),flush=True)
 for c in range(len(cycles)):
  h=[hmax]*len(cycles);h[c]=-1; print('remove',c,build(h),flush=True)
