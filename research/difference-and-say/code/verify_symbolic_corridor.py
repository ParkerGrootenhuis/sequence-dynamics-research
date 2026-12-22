"""Verify the coverage of the inherited finite abstract exploration and
illustrate the exact corridor recurrence. Infinite-time proof in START_HERE.
"""
import json,sys,itertools
from pathlib import Path
from collections import Counter
D=Path(__file__).resolve().parent;sys.path.insert(0,str(D/'prior/core'))
from grammar_reference import find,findlong
from verify_permanent_anchor import Q,TABLE,classify

def tup(x):return tuple(tup(y) for y in x) if isinstance(x,list) else x
def evolve(r,w,z):
 a=[]
 for i,(v,k) in enumerate(r):
  f=1+abs(k-v)
  if i or f==v:a.append(f)
  a.append(v)
 if z!=w:a.append(z)
 return tuple((v,len(list(g))) for v,g in itertools.groupby(a))
def inert(s):
 r,e,w,(p,c)=s
 return len(r)==1 and not e and set(p+c)<={r[0][0],w}
def cut(r):
 out=[];last=0
 for j in range(1,len(r)):
  p=find(r[j:j+24])
  if not p and len(r)>36:p=findlong(r[j:j+64])
  if p:out.append((r[last:j],False,r[j][0],p));last=j
 return r[last:],out

def verify_frontier():
 G=json.load(open(D/'continuation/graph.json'));S=tup(G['states']);R=G['rows'];rev=[[] for s in S]
 for i,row in enumerate(R):
  for j in row:rev[j].append(i)
 front=[i for i in range(len(R),len(S)) if not inert(S[i])];assert len(front)==1
 anc=set(front);q=list(anc)
 for i in q:
  for j in rev[i]:
   if j not in anc:anc.add(j);q.append(j)
 safe=set(S)-{S[i] for i in anc}
 X=json.load(open(D/'rightmost3_explore.json'));A=tup(X['states']);rows=X['rows'];ids={s:i for i,s in enumerate(A)}
 E=set(tup(X['unseen_emissions']));new=set(tup(json.load(open(D/'emission_extension_complete.json'))['states']))
 assert all(s in safe or inert(s) or s in new for s in E)
 s=S[front[0]];assert A[0]==(s[0][:-1],classify(s))
 observed=set();max_em=0
 for i,row in enumerate(rows):
  r,m=A[i];z=1+abs(Q[m][0]-3);rr,em=cut(evolve(r,3,z));max_em=max(max_em,len(em))
  observed.update(s for s in em if s not in safe)
  ms={v[0] for (mm,zz),v in TABLE.items() if mm==m}
  assert set(row)=={ids[rr,m2] for m2 in ms},(i,row)
 assert observed==E
 assert len(rows)==1566 and len(A)==1568
 print('PASS',len(rows),'abstract rows verified; all',len(E),'new emissions covered; max emissions per step',max_em)
 print('Unexpanded abstract states:',[(i,len(r),m) for i,(r,m) in enumerate(A) if i>=len(rows)])

def pair(b):return ((1,2-b),(2,2+b))
def Dword(x):return tuple(a^b for a,b in zip(x,x[1:]))
def verify_corridor():
 # Exact two-step recurrence, including last pair driven by variable X, fixed 2.
 for b,c in itertools.product((0,1),repeat=2):
  r=pair(b)+pair(c);o=evolve(r,1,2);oo=evolve(o,1,2)
  assert oo[:2]==pair(b^c)
 for b,a in itertools.product((0,1),repeat=2):
  assert evolve(evolve(pair(b),1,2-a),1,2)==pair(b^a)
 # Exhaustive finite examples of affine solution space / exact D^m output.
 # Mathematical proof is independent of these finite regression tests.
 total=0
 for m in range(1,6):
  for a in itertools.product((0,1),repeat=4):
   for b in itertools.product((0,1),repeat=m):
    initial=b;y=[]
    for t in range(32):
     y.append(b[0]);b=tuple(x^z for x,z in zip(b,b[1:]+(a[t%4],)))
    d=tuple(y)
    for i in range(m):
     assert d[0]==initial[i];d=Dword(d)
    assert d==tuple(a[t%4] for t in range(len(d)))
    total+=1
 print('PASS corridor local identities and',total,'finite affine recurrence regression tests')
if __name__=='__main__':verify_frontier();verify_corridor()
