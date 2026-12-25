import json,numpy as np,random,collections as C,sys,time
from pathlib import Path
from sympy import Matrix, ilcm
from scipy.sparse import csr_matrix
D=Path(__file__).parent;p=json.load(open(D.parent/'nc2_next/positive_tail_population.json'));A=[{int(j):k for j,k in r.items()} for r in p['edges']];n=len(A);w=np.array(p['weights'],dtype=np.int64);s=np.array([p['initial'].get(str(i),0) for i in range(n)],dtype=np.int64);v=np.array(json.load(open(D/'eigenvectors.json'))['right_1'],dtype=np.int64);z=np.array(json.load(open(D/'cubic_vectors.json')),dtype=np.int64);u=z[:,:n];zv=z[:,n:];V=[v[i]-int(s@v[i])*v[0] for i in range(1,4)]
# s u0=-1, s v0=0; s u1=0, s v1=1
assert (s@u[0],s@zv[0],s@u[1],s@zv[1])==(-1,0,0,1)
for i in range(2,6):V.append(u[i]+int(s@u[i])*u[0]-int(s@zv[i])*u[1])
omit=int(sys.argv[1]);V.pop(omit);X=np.array(V,dtype=np.int64).T
edges=[(i,j,k) for i,r in enumerate(A) for j,k in r.items()];xx,yy,vv=zip(*edges);M=csr_matrix((np.array(vv,dtype=np.int64),(xx,yy)),shape=(n,n));assert np.all(s@X==0);assert np.all(s@(M@X)==0);assert np.all(s@(M@(M@X))==0);assert np.array_equal(M@X[:,:2],X[:,:2]);assert np.all(M@(M@X[:,2:])+M@X[:,2:]+X[:,2:]==0)
# exact independence via existence of a nonzero integer minor; random choices prioritize small outgoing supports.
patterns=C.defaultdict(list)
for i,row in enumerate(X):
 if np.any(row):patterns[tuple(map(int,row))].append(i)
print('nonzero rows',sum(map(len,patterns.values())),'patterns',len(patterns),flush=True)
reps=[min(r,key=lambda i:(len(A[i]),w[i],i)) for r in patterns.values()]
rng=random.Random(1907);best=None;count=0;pos=0;seen=set();start=time.time()
for trial in range(300):
 # select seven linearly independent rows, with preference for small degree
 order=reps.copy();rng.shuffle(order)
 if trial%3==0:order.sort(key=lambda i:len(A[i])+rng.randrange(12))
 if trial==0:order=sorted(reps,key=lambda i:(len(A[i]),w[i]))
 P=[];B=[]
 for i in order:
  x=X[i].astype(float);y=x.copy()
  for b in B:y-=b*np.dot(y,b)
  norm=np.linalg.norm(y)
  if norm>1e-7:P.append(i);B.append(y/norm)
  if len(P)==6:break
 if len(P)<6:continue
 P=sorted(P);key=tuple(P)
 if key in seen:continue
 seen.add(key);xp=Matrix(X[P].tolist());det=int(xp.det())
 if det==0:continue
 count+=1;R=np.array([i for i in range(n) if i not in P]);inv=xp.inv();den=int(ilcm(*[a.q for a in inv]));K=-X[R]@np.array((inv*den).tolist(),dtype=np.int64);assert np.array_equal(K@X[P],-den*X[R]);
 # only columns touched by pivot rows can change
 js=sorted(set(j for i in P for j in A[i] if j not in P));AP=M[P,:][:,js].toarray();orig=M[R,:][:,js].toarray();Z=den*orig+K@AP;W=den*w[R]+K@w[P];neg=int(np.sum(Z<0));badw=int(np.sum(W<=0));score=(neg+badw,neg,badw,int(np.sum(np.minimum(Z,0)*-1)))
 if best is None or score<best[0]:
  best=(score,P,R,K,W,den);print('best',trial,'score',score,'pivots',P,flush=True)
 if not neg and not badw:pos+=1;break
print('tested nonsingular minors',count,'positive',pos,'seconds',time.time()-start,flush=True)
score,P,R,K,W,den=best;B=(den*M[R,:][:,R]+csr_matrix(K)@M[P,:][:,R]).tocsr();B.eliminate_zeros();out=[{int(j):int(k) for j,k in zip(B.indices[B.indptr[i]:B.indptr[i+1]],B.data[B.indptr[i]:B.indptr[i+1]])} for i in range(len(R))];
# verify all trajectory identities, using integer arithmetic within safe int64 coefficient bounds
L=csr_matrix((n-6,n),dtype=np.int64).tolil();L[:,R]=csr_matrix(den*np.eye(n-6,dtype=np.int64));L[:,P]=K;L=L.tocsr();assert np.array_equal(s[R]@L,den*s);assert np.array_equal(L@w,W);assert ((den*(L@M)-B@L).nnz==0);print('signed quotient exact intertwining',len(R),'negative entries',sum(k<0 for row in out for k in row.values()),'nonpositive weights',sum(W<=0),flush=True)
json.dump(dict(edges=out,weights=W.tolist(),initial={i:int(v) for i,v in enumerate(s[R]) if v},start_generation=p['start_generation'],pivots=P,retained=R.tolist(),relations=X.T.tolist(),lift=K.tolist(),tested_nonsingular_minors=count,denominator=den,score=list(score)),open(D/f'six_quotient_{omit}.json','w'),separators=(',',':'))
