from anticipate import *
from collections import deque,defaultdict

def build():
 d=json.load(open(D/'neighbour_count_poly/graph2.json'));orig=[(bytes(a),tuple(l),tuple(r)) for a,l,r in d['states']]; ids={z:i for i,z in enumerate(orig)};g=Grammar(2);n=len(orig)
 # Map each input run boundary to its output coordinate; reverse map uses run lengths.
 rr=[];parents=[[] for _ in orig];children=[];cuts=[{} for _ in orig];todo=deque();initial=0
 def mark(i,p,sl,sr):
  val=(sl,sr)
  if p in cuts[i]:assert cuts[i][p]==val,(i,p,cuts[i][p],val);return
  cuts[i][p]=val;todo.append((i,p))
 for i,z in enumerate(orig):
  r=runs(z[0]);m=[None];pos=0
  for k in range(len(r)-1):
   pos+=r[k][1];m.append((pos,r[k][1],r[k+1][1]))
  rr.append(m);ch=g.advance(z);assert Counter(ids[x] for x in ch)=={int(j):c for j,c in d['edges'][i].items()}
  offset=0;row=[]
  for k,x in enumerate(ch):
   ci=ids[x];row.append((ci,offset));parents[ci].append((i,offset));offset+=len(x[0])
   if k+1<len(ch) and offset%2==0:
    p,l,r=m[offset//2];mark(i,p,prepend(l,((),ch[k+1][1])),prepend(r,((),x[2])))
  children.append(row)
 initial=len(todo);print('initial cuts',initial,flush=True)
 # Complete finite functional graph of candidate run boundaries.
 # node (i,k) = boundary following run k-1, 1<=k<len(runs).
 import bisect
 from array import array
 bases=[0]
 for m in rr:bases.append(bases[-1]+len(m)-1)
 N=bases[-1];succ=array('i',[-1])*N
 node_i=array('i');node_k=array('i')
 index=[{m[k][0]:k for k in range(1,len(m))} for m in rr]
 for i,m in enumerate(rr):
  row=children[i];ends=[off+len(orig[ci][0]) for ci,off in row];idx=0
  for k in range(1,len(m)):
   node_i.append(i);node_k.append(k);p=2*k
   while p>ends[idx]:idx+=1
   ci,off=row[idx];node=bases[i]+k-1
   if p==ends[idx]:
    assert idx+1<len(row);succ[node]=-2 # previously certified external cut
   else:
    kk=index[ci].get(p-off)
    if kk is not None:succ[node]=bases[ci]+kk-1
 print('candidate nodes',N,flush=True)
 status=bytearray(N);cycles=[];survive=bytearray(N)
 for root in range(N):
  if status[root]:continue
  path=[];x=root
  while x>=0 and not status[x]:
   status[x]=1;path.append(x);x=succ[x]
  if x>=0 and status[x]==1:
   start=path.index(x);cyc=path[start:];cycles.append(cyc);ok=1
  else:ok=1 if x==-2 else (survive[x] if x>=0 else 0)
  for y in path:status[y]=2;survive[y]=ok
 print('cycles',len(cycles),'lengths',Counter(map(len,cycles)),'permanent',sum(survive),'transient',N-sum(survive),flush=True)
 cycle_records=[]
 for cyc in cycles:
  l=[];r=[]
  for node in cyc:
   i,k=node_i[node],node_k[node];p,lk,rk=rr[i][k];l.append(lk);r.append(rk)
  cycle_records.append({'nodes':[[node_i[node],rr[node_i[node]][node_k[node]][0]] for node in cyc],'left_lengths':l,'right_lengths':r,'left_values':[orig[node_i[node]][0][rr[node_i[node]][node_k[node]][0]-1] for node in cyc],'right_values':[orig[node_i[node]][0][rr[node_i[node]][node_k[node]][0]] for node in cyc]})
  for k,node in enumerate(cyc):
   i,kk=node_i[node],node_k[node];p=rr[i][kk][0];mark(i,p,signal((),l[k:]+l[:k]),signal((),r[k:]+r[:k]))
 json.dump(cycle_records,open(D/'new_boundary_cycles.json','w'),indent=2)
 del index,status,node_i,node_k,succ

 while todo:
  i,p=todo.popleft();sl,sr=cuts[i][p]
  for par,off in parents[i]:
   k=p+off
   if k%2:continue
   x,l,r=rr[par][k//2];mark(par,x,prepend(l,sl),prepend(r,sr))
 assert sum(map(len,cuts))==sum(survive)
 print('backward closure cuts',sum(map(len,cuts)),'max prefix',max((len(s[0]) for c in cuts for v in c.values() for s in v),default=0),flush=True)
 # All pieces with their exact signals. For every occurrence verify the same ordered row.
 pieces=[];states=[];sid={};edges={};positions=[]
 def ident(z):
  if z not in sid:sid[z]=len(states);states.append(z)
  return sid[z]
 for i,(a,l,r) in enumerate(orig):
  start=0;L=((),l);row=[];pos=[0]
  for p,(sl,sr) in sorted(cuts[i].items()):
   row.append(ident((a[start:p],L,sr)));pos.append(p);start=p;L=sl
  row.append(ident((a[start:],L,((),r))));pos.append(len(a));pieces.append(row);positions.append(pos)
 for i,(a,l,r) in enumerate(orig):
  out=[];pos=[0]
  for ci,off in children[i]:
   out.extend(pieces[ci]);pos.extend(off+p for p in positions[ci][1:])
  outidx={p:j for j,p in enumerate(pos)}
  inpos={0:0,len(a):pos[-1]};inpos.update({p:2*k for k,m in enumerate(rr[i]) if m is not None for p,_,_ in [m]})
  for k,x in enumerate(pieces[i]):
   lidx=outidx[inpos[positions[i][k]]];ridx=outidx[inpos[positions[i][k+1]]];row=tuple(out[lidx:ridx]);assert row
   z=states[x];assert bytes(step(z[0],2,head(z[1]),head(z[2])))==b''.join(states[y][0] for y in row)
   assert states[row[0]][1]==tail(z[1]) and states[row[-1]][2]==tail(z[2])
   if x in edges:assert edges[x]==row,(x,edges[x],row)
   edges[x]=row
 # root reachability; all may be reachable because original states are reachable
 root=pieces[0][0];assert len(pieces[0])==1
 seen={root};order=[root]
 for x in order:
  for y in edges[x]:
   if y not in seen:seen.add(y);order.append(y)
 print('all pieces',len(states),'reachable',len(seen),'words',len(set(states[x][0] for x in seen)),'maxlen',max(len(states[x][0]) for x in seen),'total length',sum(len(states[x][0]) for x in seen),flush=True)
 new={x:i for i,x in enumerate(order)}
 result={'states':[[list(states[x][0]),states[x][1],states[x][2]] for x in order],'ordered_edges':[[new[y] for y in edges[x]] for x in order]}
 json.dump(result,open(D/'maximal_graph.json','w'),separators=(',',':'))
 return result
if __name__=='__main__':build()
