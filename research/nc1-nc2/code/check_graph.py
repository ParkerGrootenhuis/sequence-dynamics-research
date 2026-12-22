from pathlib import Path
from collections import Counter
import json
from grammar import Grammar
from cuts import cert
from census import onecert
D=Path(__file__).parent
for s in (1,2):
 lib=json.load(open(D/f'library{s}.json'))
 for l,r,p in lib:
  z=onecert(l,tuple(r),len(p)) if s==1 else cert(tuple(l),tuple(r),2,len(p))
  assert z==[tuple(x) for x in p]
 d=json.load(open(D/f'graph{s}.json'));states=[(bytes(a),tuple(l),tuple(r)) for a,l,r in d['states']];ids={z:i for i,z in enumerate(states)}
 assert len(ids)==len(states) and states[0]==(b'\x01',(0,),(0,))
 g=Grammar(s);seen={0};todo=[0]
 while todo:
  i=todo.pop();row=Counter(ids[x] for x in g.advance(states[i]));assert row=={int(j):c for j,c in d['edges'][i].items()}
  for j in row:
   if j not in seen:seen.add(j);todo.append(j)
 assert len(seen)==len(states)
 print('PASS',s,'certificates',len(lib),'all reachable rows',len(seen))
