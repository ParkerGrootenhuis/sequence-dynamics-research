"""Search for all-length multiset collisions in the remaining plateau orbits.
Finite candidate search, exact per-label isometry certificates for successes.
"""
from pathlib import Path
from itertools import combinations_with_replacement
from collections import deque,Counter
import json,sys,math
import numpy as np
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form
S=Path(__file__).parent;R=S.parent
sys.path[:0]=[str(R/'checkpoint20'),str(R/'checkpoint19'),str(S)]
from geometry_collisions import native
from all_contexts import spans
from companion_balance import code
from compound import pivots
arr,labels,G,J,den,m,label,det=native(4,3,5)
field,BB,CC=code(4,3,5);bits2=lambda b:tuple(v for x in b for v in (x&1,x>>1))
gs=[bits2(field.scale(a,b)) for b in BB for a in (1,2)]
H=hermite_normal_form(Matrix.hstack(2*Matrix.eye(12),Matrix(gs).T));Hi=H.inv()
P=Hi*Matrix(arr.T.tolist());assert all(x.q==1 for x in P)
L=np.array(P.T,np.int64);n=len(L)
D=json.loads((S/'reflection_bound.json').read_text());spaces={int(k,16):np.array(v,np.int64) for k,v in D['spaces'].items()}
Gm=Matrix(G.tolist());I=np.eye(12,dtype=np.int64);Id=Matrix.eye(12)
W=np.kron(np.eye(6,dtype=np.int64),np.array([[0,-1],[1,-1]],np.int64))
Q=L[:,:,None]*L[:,None,:]
bits=(np.arange(4096,dtype=np.int64)[:,None]>>np.arange(12))&1;pbits=1<<np.arange(12)
ref=[]
for i,v in enumerate(arr):
    B=Hi*Matrix(np.array([v,W@v]).T.tolist())
    T=Id-2*B*(B.T*Gm*B).inv()*B.T*Gm
    if all(x.q==1 for x in T):
        T=np.array(T,np.int64)
        assert np.array_equal(T.T@G@T,G) and np.array_equal(T@T,I)
        ref.append(T)
ref=np.unique(np.array(ref),axis=0);print('unique verified reflections',len(ref),flush=True)
gen=np.array(D['generators'],np.int64)
# Add all verified reflections and global isometries.
def maps(g):return np.array(((bits[None,:,:]@g.transpose(0,2,1))%2)@pbits,np.uint16)
refmap=maps(ref)
ij=list(combinations_with_replacement(range(12),2));ix=np.array([i for i,j in ij]);jx=np.array([j for i,j in ij])
def certify(a,b,F):
    A=Q[a].sum(axis=0);B=Q[b].sum(axis=0)
    if np.array_equal(A,B):return None
    X=ref@A@ref.transpose(0,2,1)
    eq=np.flatnonzero(np.all(X==B,axis=(1,2)))
    if len(eq)==0:return None
    T0=ref[eq[0]];tmap=refmap[eq[0]]
    stab=ref[np.all(X==A,axis=(1,2))]
    auto=gen[np.all(gen@A@gen.transpose(0,2,1)==A,axis=(1,2))]
    stabs=np.concatenate([stab,auto,T0@ref[eq]],axis=0)
    assert np.all(stabs@A@stabs.transpose(0,2,1)==A)
    if not len(stabs):return None
    ds=maps(stabs);out={};bad=0
    for x in sorted(F):
        target=int(tmap[x])
        if target==x:out[x]=T0;continue
        reps={x:I};todo=deque([x])
        while todo and target not in reps:
            u=todo.popleft()
            for T,d in zip(stabs,ds):
                v=int(d[u])
                if v not in reps:reps[v]=T@reps[u];todo.append(v)
        if target not in reps:return None
        T=T0@reps[target]
        assert np.array_equal(T@A@T.T,B) and int(((T@bits[x])%2)@pbits)==x
        out[x]=T
    return out

def measurement(F):
    P=np.vstack([spaces[x] for x in sorted(F)])
    P=P[pivots(P)];A=np.zeros((len(P),12,12),np.int64)
    A[:,ix,jx]=P;A[:,jx,ix]=P
    C=G@A@G
    return np.einsum('ij,kjl,il->ik',L,C,L)

def pairs(A,k):
    # k=1,2,3 with repetition, homomorphic 64bit hash.
    t=np.random.default_rng(21+k).integers(0,2**64,size=A.shape[1],dtype=np.uint64)
    h=A.astype(np.uint64)@t;count=math.comb(n+k-1,k)
    v=np.empty(count,np.uint64);codes=np.empty(count,np.uint32)
    if k==1:v[:]=h;codes[:]=np.arange(n)
    if k==2:
        a,b=np.triu_indices(n);v[:]=h[a]+h[b];codes[:]=a*n+b
    if k==3:
        j0=0
        for i in range(n):
            a,b=np.triu_indices(n-i);a+=i;b+=i;j1=j0+len(a)
            v[j0:j1]=h[i]+h[a]+h[b];codes[j0:j1]=i*n*n+a*n+b;j0=j1
    order=np.argsort(v);v=v[order]
    indices=np.flatnonzero(v[1:]==v[:-1]);print('k',k,'adjacent hashed candidates',len(indices),flush=True)
    # Try all same-signature pairs within each short hash run. In long
    # runs sample adjacent and first/last; not an exhaustive isometry search.
    def decode(c):return np.array([(int(c)//n**i)%n for i in reversed(range(k))])
    for i in indices:
        a,b=decode(codes[order[i]]),decode(codes[order[i+1]])
        if np.array_equal(A[a].sum(axis=0),A[b].sum(axis=0)):yield a,b
res=[]
for rec in D['context_orbits']:
    if not rec['plateau'] or rec['shortest'] in (12,30):continue
    B=[int(x,16) for x in rec['basis']];F=set(spans(B));A=measurement(F);found=False
    print('testing orbit',rec['shortest'],rec['size'],'rank',rec['rank'],flush=True)
    for k in (1,2,3):
        tested=0
        for a,b in pairs(A,k):
            if np.array_equal(Q[a].sum(axis=0),Q[b].sum(axis=0)):continue
            c=certify(a,b,F);tested+=1
            if c is not None:
                print('SUCCESS',a.tolist(),b.tolist(),'size',k,'tested',tested,'certs',len(c),flush=True)
                res.append(dict(orbit=rec,indices=[a.tolist(),b.tolist()],certificates={hex(x):T.tolist() for x,T in sorted(c.items())}))
                found=True;break
            if tested>=1500:break
        print('k',k,'tested tensor-different candidates',tested,'success',found,flush=True)
        if found:break
    if not found:print('no certificate found within candidate cap',flush=True)
    (S/'nonlinear_search.json').write_text(json.dumps(res,separators=(',',':'))+'\n')
