from itertools import groupby, product
from math import ceil, sqrt
from pathlib import Path
import csv

def runs(seq):
    return [(v, len(list(g))) for v,g in groupby(seq)]

def step(r):
    return runs(x for i,(v,k) in enumerate(r) for x in (k+(r[i+1][0] if i+1<len(r) else 0),v))

def marked_step(r,source):
    # Source index is the emitter; mark its old value P and the preceding count C.
    out=[]
    for i,(v,k) in enumerate(r):
        out.extend(((k+(r[i+1][0] if i+1<len(r) else 0),'C' if i==source-1 else ''),(v,'P' if i==source else '')))
    return [(v,len(z:=list(g)),''.join(m for _,m in z)) for v,g in groupby(out,key=lambda p:p[0])]

def P(s):
    a,b,v,c,d=s
    return b,c+1,v,d+1,c

def C(s):
    a,b,v,c,d=s
    return b+1,a,v+1,b,c+1

def H(s):
    a,b,v,c,d=s
    return max(d-c,c-d-1)

def G(s):
    a,b,v,c,d=s
    return min(c,d)-v

def stable(s):
    a,b,v,c,d=s
    return min(a,b,c,d)>v+1 and b!=c+1 and c-d not in (0,1)

def normalized(s):
    a,b,v,c,d=s
    return stable(s) and a==c and b==d+1

r=[(1,1)]
for _ in range(14):r=step(r)
assert r[73:78]==[(8,1),(11,1),(5,1),(8,1),(10,1)]
assert stable((8,11,5,8,10))
z=marked_step(r,75); i=next(i for i,x in enumerate(z) if 'P' in x[2]);
assert [x for x,k,_ in z[i-2:i+3]]==list(P((8,11,5,8,10)))
assert z[i-3][0]==6 and z[i-2][1]==1
print('PASS exact seed and anchor at generation 15:',z[i-3:i+3])

# Test guarded one-step maps with two well-separated groups, arbitrary outside runs,
# arbitrary lengths of the small anchor and outer right run.
n=0
for v in (1,4,8):
 for A,B in ((v+5,v+15),(v+15,v+5)):
  for da,db,dc,dd in product(range(3),repeat=4):
   s=(A+da,B+db,v,A+dc,B+dd)
   a,b,v,c,d=s
   for e in (1,v,v+1):
    for ke,kd in product(range(1,4),repeat=2):
     rr=[(a+1,1),(e,ke),(a,1),(b,1),(v,1),(c,1),(d,kd),(1,1)]
     zz=marked_step(rr,4)
     for mark,fn in (('P',P),('C',C)):
      ii=next(i for i,x in enumerate(zz) if mark in x[2]); q=zz[ii-2:ii+3]
      assert tuple(x for x,k,_ in q)==fn(s)
      assert all(k==1 for x,k,_ in q[:4]) and stable(fn(s))
      assert zz[ii-3][0]<=fn(s)[2]+1
     n+=1
print('PASS anchored P,C on',n,'finite contexts')

# Validate preparation macro algebra at arbitrary normalized negative phases.
n=0
for v in (1,5,21):
 for h in range(2,100):
  for g in (3,5,20):
   d=v+g;c=d+h+1;s=(c,d+1,v,c,d)
   assert normalized(s)
   u=C(s);assert stable(u)
   p=P(u);assert stable(p)
   q=P(p);assert normalized(q) and H(q)==h+1 and G(q)==g+1
   n+=1
print('PASS preparation CPP macro on',n,'finite parameters')

# Exact path distribution: scaled martingales (multiply by 6) and gap moments.
# Full 2^T enumeration of ideal (not physical) paths to T=16.
# Also confirm every ideal path obeying the good-event bounds stays valid.
T=16;B=ceil(4*sqrt(T+1));s0=(3*B+4,7*B+10,0,3*B+4,7*B+9)
# v=0 only in ideal check; translation to v>0 preserves maps and gaps.
# Potentials multiplied by 6, so their drift per step is 3.
def potentials(s,parity):
 a,b,v,c,d=s
 U=2*a+4*c; V=4*b+2*d
 return (U,V) if not parity else (V,U)
U0,V0=potentials(s0,0)
S=[(s0,True)]; rows=[]
for t in range(T+1):
 m2x=m2y=m2u=m2v=m2birth=0;good=0
 for s,ok in S:
  a,b,v,c,d=s; x=a-c;y=b-d;U,V=potentials(s,t%2)
  m2x+=x*x;m2y+=y*y;m2u+=(U-U0-3*t)**2;m2v+=(V-V0-3*t)**2;m2birth+=(2*v-t)**2
  if ok:
   good+=1
   assert stable(s) and min(a,b,c,d)>v+1
   assert (max(a,c)+2<min(b,d) or max(b,d)+2<min(a,c))
 n=len(S)
 assert m2x<=2*n and m2y<=2*n
 assert m2u<=9*t*n and m2v<=9*t*n and m2birth<=t*n
 assert good*2>=n
 rows.append((t,n,good,m2x/n,m2y/n,m2u/(36*n),m2v/(36*n),m2birth/(4*n)))
 if t==T:break
 new=[]
 for s,ok in S:
  for q in (P(s),C(s)):
   a,b,v,c,d=q;U,V=potentials(q,(t+1)%2)
   good=ok and max(abs(a-c),abs(b-d))<=B and max(abs(U-U0-3*(t+1)),abs(V-V0-3*(t+1)))<=6*B and abs(2*v-(t+1))<=2*B
   new.append((q,good))
 S=new
with (Path(__file__).parent/'path_moments.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['t','paths','good','E_x2','E_y2','Var_potential_A','Var_potential_B','Var_centre']);w.writerows(rows)
print('PASS exact enumeration through',len(S),'ideal paths; second-moment bounds and good-event safety')
