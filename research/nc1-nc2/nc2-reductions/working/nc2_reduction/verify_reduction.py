from anticipate import *
from collections import deque
import csv

def load(name):
 d=json.load(open(D/name));S=[(bytes(a),signal(*l),signal(*r)) for a,l,r in d['states']];E=d['ordered_edges'];return S,E

def verify(S,E):
 assert len(set(S))==len(S) and S[0]==(b'\x01',((),(0,)),((),(0,)))
 seen={0};todo=[0];pairs=set()
 for i in todo:
  a,l,r=S[i];row=E[i];assert row
  assert bytes(step(a,2,head(l),head(r)))==b''.join(S[j][0] for j in row)
  assert S[row[0]][1]==tail(l) and S[row[-1]][2]==tail(r)
  pairs.update(zip(row,row[1:]))
  for j in row:
   if j not in seen:seen.add(j);todo.append(j)
 assert len(seen)==len(S)
 # Inductive closure of every adjacent pair; including all seams between distinct offspring lists.
 pairq=list(pairs);rr=[runs(a) for a,l,r in S]
 for i,j in pairq:
  a,l,r=S[i];b,L,R=S[j]
  assert a[-1]!=b[0] and head(r)==rr[j][0][1] and head(L)==rr[i][-1][1],(i,j)
  pair=(E[i][-1],E[j][0])
  if pair not in pairs:pairs.add(pair);pairq.append(pair)
 print('VERIFIED',len(S),'ordered rows',len(pairs),'adjacency pairs')
 # exact population counts and literal words (first 24 iterations)
 ref={int(row[0]):int(row[1]) for row in list(csv.reader(open(D/'neighbour_count_poly/population2.csv')))[1:]}
 c=Counter({0:1});word=[0];literal=(1,)
 for t in range(201):
  N=sum(len(S[i][0])*k for i,k in c.items());assert N==ref[t],(t,N,ref[t])
  if t<=24:
   assert bytes(literal)==b''.join(S[i][0] for i in word)
   if t<24:literal=step(literal,2);word=[j for i in word for j in E[i]]
  c2=Counter()
  for i,k in c.items():
   for j in E[i]:c2[j]+=k
  c=c2
 print('VERIFIED populations 0..200, exact words 0..24')

def quotient(S,E,ordered=False):
 def ids(ks):
  d={};return [d.setdefault(k,len(d)) for k in ks]
 w=[a if ordered else len(a) for a,l,r in S];p=ids(w);trace=[len(set(p))]
 while True:
  if ordered:q=ids((w[i],tuple(p[j] for j in row)) for i,row in enumerate(E))
  else:q=ids((w[i],tuple(sorted(Counter(p[j] for j in row).items()))) for i,row in enumerate(E))
  trace.append(len(set(q)))
  if q==p:break
  p=q
 print('ordered word quotient' if ordered else 'population quotient',trace)
 rep={}
 for i,j in enumerate(p):rep.setdefault(j,i)
 # canonical BFS mapping from root (already class zero).
 d={'class_of_state':p,'representatives':[rep[i] for i in range(len(rep))],'weights':[len(S[rep[i]][0]) for i in range(len(rep))]}
 if ordered:
  d['words']=[list(S[rep[i]][0]) for i in range(len(rep))];d['ordered_edges']=[[p[j] for j in E[rep[i]]] for i in range(len(rep))]
 else:d['edges']=[dict(Counter(p[j] for j in E[rep[i]])) for i in range(len(rep))]
 return d
if __name__=='__main__':
 for name in ('backward_graph.json','maximal_graph.json'):
  print(name,flush=True);S,E=load(name);verify(S,E)
  for ordered in (False,True):
   q=quotient(S,E,ordered);json.dump(q,open(D/(name[:-5]+('_word_quotient' if ordered else '_population_quotient')+'.json'),'w'),separators=(',',':'))
