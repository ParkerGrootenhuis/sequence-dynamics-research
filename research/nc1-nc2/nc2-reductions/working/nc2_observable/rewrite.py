import json,random,math,itertools,collections as C,sys
from pathlib import Path
D=Path(__file__).parent;p=json.load(open(D.parent/'nc2_next/positive_tail_population.json'));A=[{int(j):k for j,k in r.items()} for r in p['edges']];n=len(A);w=p['weights'];s=[p['initial'].get(str(i),0) for i in range(n)]
e=json.load(open(D/'eigenvectors.json'));xs=e['right_0'];v=e['right_1'];xs.append([a-b for a,b in zip(v[0],v[1])]);xs.append([a+b for a,b in zip(v[2],v[3])]);assert all(sum(a*b for a,b in zip(s,x))==0 for x in xs);assert all(all(sum(k*x[j] for j,k in r.items())==0 for i,r in enumerate(A)) for x in xs[:34]);assert all(all(sum(k*x[j] for j,k in r.items())==x[i] for i,r in enumerate(A)) for x in xs[34:]);
# Combine pairs of short null directions; retain sparse representatives.
X=[{i:k for i,k in enumerate(x) if k} for x in xs];V=[];seen=set()
for i,x in enumerate(X):
 for y,sign in [(None,0)]+[(y,sg) for y in X[i+1:] for sg in (-1,1) if len(x)+len(y)<=36]:
  z=dict(x)
  if y:
   for k,c in y.items():z[k]=z.get(k,0)+sign*c
  z={i:k for i,k in z.items() if k};g=math.gcd(*z.values());z={i:k//g for i,k in z.items()};key=tuple(sorted(z.items()));key=min(key,tuple((i,-k) for i,k in key))
  if key not in seen:seen.add(key);V.append(dict(key))
print('directions',len(V),flush=True)
T=[{} for _ in A]
for i,r in enumerate(A):
 for j,k in r.items():T[j][i]=k
log=[];rng=random.Random(139)
for run in range(6):
 cnt=0;saved=0
 rng.shuffle(V)
 for x in V:
  for sign in (-1,1):
   neg={i:-sign*k for i,k in x.items() if sign*k<0};pos={i:sign*k for i,k in x.items() if sign*k>0};i0=min(neg,key=lambda i:len(A[i]));js=list(A[i0]);
   for j in js:
    c=min(A[i].get(j,0)//k for i,k in neg.items())
    if not c:continue
    # positive additions, negative subtractions; maximize sparsity gains
    old=sum(j in A[i] for i in x);new=sum(A[i].get(j,0)+sign*c*k>0 for i,k in x.items());
    if new>=old:continue
    for i,k in x.items():
     m=A[i].get(j,0)+sign*c*k;assert m>=0
     if m:A[i][j]=m
     else:A[i].pop(j,None)
    log.append(dict(col=j,scale=sign*c,direction=x));cnt+=1;saved+=old-new
 print('pass',run,'updates',cnt,'edges saved',saved,'edges',sum(map(len,A)),flush=True)
 if not cnt:break
json.dump(dict(edges=A,weights=w,initial=p['initial'],start_generation=p['start_generation'],updates=log),open(D/'rewritten.json','w'),separators=(',',':'))
