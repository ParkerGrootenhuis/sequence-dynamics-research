"""Search for a score on stretches of three runs at alpha = 2m - 1/2, digits 1 to 3 only. Needs scipy.
  python find_scores.py M MU SECONDS METHOD      for example 1 7/5 60 highs-ds
It uses decimals: it finds scores or suggests that there are none. prove.py does the exact check, larger digits included."""
import sys,itertools,time,numpy as np
from fractions import Fraction
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
m=int(sys.argv[1]); MU=Fraction(sys.argv[2]); mn,md=MU.numerator,MU.denominator; lim=float(sys.argv[3]); meth=sys.argv[4]
R=[(x,c) for x in (1,2,3) for c in (1,2,3)]; P=[(a,b) for a in R for b in R if a[0]!=b[0]]
D=lambda p:(p[0][0],p[1][0])
def runs(w): return tuple((k,len(list(g))) for k,g in itertools.groupby(w))
E2=lambda a,b:a[0]!=1 and b[0]!=1
Ew=lambda w:any(E2(a,b) for a,b in zip(w,w[1:])) or any(r[0]!=1 and r[1]>1 for r in w)
nxt={p:[r for r in P if p[1][0]!=r[0][0]] for p in P}; DD=[d for d in itertools.product((1,2,3),repeat=2) if d[0]!=d[1]]
def seqs(k,last):          # k digit pairs, the last one ending differently from `last`
    if k==0: return [()]
    return [s+(d,) for d in DD if d[1]!=last for s in seqs(k-1,d[0])]
B={(d,c):runs((d[0],c[0],c[1],d[1])) for d in DD for c in itertools.product((1,2,3),repeat=2)}
F={};S={};ri=[];ci=[];vi=[];n=0; ix=lambda d,k:d.setdefault(k,len(d)); seen=set()
st=[(s,q) for q in P for s in seqs(m,q[0][0])]
for s in st: ix(S,s)
def put(c,u,v):
    global n
    k=(tuple(sorted((a,b) for a,b in c.items() if b)),u,v)
    for a,b in k[0]: ri.append(n);ci.append(a);vi.append(b)
    rows.append((u,v)); n+=1
rows=[]
for ds,q in st:
    full=ds+(D(q),); b=B[full[0],(q[0][1],q[1][1])]
    for r in nxt[q]:
        b2=B[full[1] if m else D(r),(r[0][1],r[1][1])]; s=b+b2[:2]; c={}
        for i in range(len(b)): k=ix(F,s[i:i+3]); c[k]=c.get(k,0)+md
        for w in ((q[0],q[1],r[0]),(q[1],r[0],r[1])): k=ix(F,w); c[k]=c.get(k,0)-mn
        put(c,S[ds,q],S[full[1:],r])
nf=len(F); u=np.array([a for a,_ in rows]);v=np.array([b for _,b in rows]); k=np.flatnonzero(u!=v)
A=coo_matrix((np.r_[vi,np.ones(len(k)),-np.ones(len(k))],(np.r_[ri,k,k],np.r_[ci,nf+u[k],nf+v[k]])),shape=(n,nf+len(S))).tocsr()
lo=np.r_[[1. if Ew(w) else 0. for w in F],np.full(len(S),-1e4)]; hi=np.r_[np.full(nf,1e3),np.full(len(S),1e4)]
t=time.time(); s=linprog(np.r_[np.ones(nf),np.zeros(len(S))],A_ub=A,b_ub=np.zeros(n),bounds=np.c_[lo,hi],method=meth,options={'time_limit':lim})
print('m',m,MU,'%.4f'%MU,'states',len(S),'rows',n,'status',s.status,s.message[:60],'%.0fs'%(time.time()-t),flush=True)
if s.status==0: print('   max weight',s.x[:nf].max())