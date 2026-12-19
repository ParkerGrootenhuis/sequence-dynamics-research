"""Look for label-dependent automorphisms giving exactly equal multisets,
not just equal sums, at every possible norm."""
from pathlib import Path
from itertools import combinations,permutations,product
from collections import deque,Counter
import sys,json
import numpy as np
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form
R=Path(__file__).resolve().parents[1];S=Path(__file__).parent
sys.path[:0]=[str(R/'checkpoint20'),str(R/'checkpoint19'),str(S)]
from geometry_collisions import native,catalog,independent_w
from all_contexts import spans
from companion_balance import code
arr,labels,G,J,den,m,label,det=native(4,3,5)
cls,_=catalog(arr,labels,J);w=min(cls);F=np.array(sorted(cls[w]),np.int64)
half={label((a+sg*b)//2) for a,b in combinations(F,2) for sg in (-1,1)}
B=independent_w(w,half);V=set(spans(B))
rec=json.loads((S/'triple_pooled.json').read_text())
a,b=np.array(rec['indices']);A=arr[a].T@arr[a];D=arr[b].T@arr[b]
field,BB,CC=code(4,3,5);bits=lambda b:tuple(v for x in b for v in (x&1,x>>1))
gs=[bits(field.scale(a,b)) for b in BB for a in (1,2)]
H=np.array(hermite_normal_form(Matrix.hstack(2*Matrix.eye(12),Matrix(gs).T)),np.int64)
def fix(T,x):return label(T@H@((x>>np.arange(12))&1))==x
T0=None;cert={}
for k in range(64):
    T=np.diag(np.repeat([(-1)**((k>>i)&1) for i in range(6)],2)).astype(np.int64)
    if np.array_equal(T@A@T.T,D):
        T0=T
        for x in V:
            if x not in cert and fix(T,x):cert[x]=T
print('direct sign-change certificates',len(cert),'of',len(V),'T0 exists',T0 is not None,flush=True)
# Search verified monomial group stabilizer of the triple tensor. For
# every candidate S fixing A, T0 S maps A to D. Instead of enumerating
# all elements, construct all monomial permutations/phases that map the
# diagonal 2x2 blocks of A to those of D, then test full equality.
O=np.array([[0,-1],[1,-1]],np.int64);Id=np.eye(2,dtype=np.int64);conj=np.array([[1,-1],[0,-1]],np.int64)
units=[Id,O,O@O,-Id,-O,-O@O]
C=set(CC);Ctab=np.array([0,1,3,2]);mult=np.array([[field.mul(a,b) for b in range(4)] for a in range(4)])
C0=np.array(BB,np.int64)
Ablocks=[A[2*i:2*i+2,2*i:2*i+2] for i in range(6)]
Dblocks=[D[2*i:2*i+2,2*i:2*i+2] for i in range(6)]
tested=0;ok=0;iso=[]
for s in (0,1):
    UU=[U@(conj if s else Id) for U in units]
    choices={(i,j):[k for k,U in enumerate(UU) if np.array_equal(U@Ablocks[j]@U.T,Dblocks[i])] for i in range(6) for j in range(6)}
    for perm in permutations(range(6)):
        if any(not choices[i,j] for i,j in enumerate(perm)):continue
        for picks in product(*(choices[i,j] for i,j in enumerate(perm))):
            T=np.zeros((12,12),np.int64)
            for i,j in enumerate(perm):T[2*i:2*i+2,2*j:2*j+2]=UU[picks[i]]
            if not np.array_equal(T@A@T.T,D):continue
            tested+=1
            phase=np.array([k%3+1 for k in picks])
            X=C0[:,perm];X=Ctab[X] if s else X
            if any(tuple(x) not in C for x in mult[phase[None,:],X]):continue
            ok+=1;iso.append(T)
            assert np.array_equal(T.T@J@T,J)
            for x in V:
                if x not in cert and fix(T,x):cert[x]=T
print('monomial tensor-isomorphisms',tested,'lattice isomorphisms',ok,'all-norm multiset certificates',len(cert),'of',len(V),flush=True)
print('unresolved residues',list(map(hex,sorted(V-cert.keys()))),flush=True)
# Supplement monomial tensor stabilizers with all complex-line reflections
# that preserve A. Use only directly verified lattice isometries.
Hm=Matrix(H.tolist());Hi=Hm.inv();JL=Matrix(J.tolist());Id12=np.eye(12,dtype=np.int64)
AL=np.array(Hi*Matrix(A.tolist())*Hi.T,np.int64)
DL=np.array(Hi*Matrix(D.tolist())*Hi.T,np.int64)
T0L=np.array(Hi*Matrix(T0.tolist())*Hm,np.int64)
assert np.array_equal(T0L@AL@T0L.T,DL) and np.array_equal(T0L@T0L,Id12)
stabs=[T0L@np.array(Hi*Matrix(T.tolist())*Hm,np.int64) for T in iso]
W=np.kron(np.eye(6,dtype=np.int64),O);ct=0
for v in arr:
    M=Matrix(np.array([v,W@v]).T.tolist());P=M*(M.T*JL*M).inv()*M.T*JL
    T=Hi*(Matrix.eye(12)-2*P)*Hm
    if not all(x.q==1 for x in T):continue
    T=np.array(T,np.int64)
    if np.array_equal(T@AL@T.T,AL):
        assert np.array_equal(T.T@G@T,G);stabs.append(T);ct+=1
print('reflections fixing the triple tensor',ct,'total stabilizer generators',len(stabs),flush=True)
L=np.arange(4096,dtype=np.int64);bits=(L[:,None]>>np.arange(12))&1
def act(T,x):return int(((T@bits[x])%2)@(1<<np.arange(12)))
maps=np.array(((bits[None,:,:]@np.array(stabs).transpose(0,2,1))%2)@(1<<np.arange(12)),np.uint16)
out={}
for x in sorted(V):
    target=act(T0L,x);reps={x:Id12};queue=deque([x])
    while queue and target not in reps:
        a=queue.popleft()
        for T,d in zip(stabs,maps):
            b=int(d[a])
            if b not in reps:reps[b]=T@reps[a];queue.append(b)
    if target not in reps:continue
    T=T0L@reps[target]
    assert act(T,x)==x and np.array_equal(T@AL@T.T,DL) and np.array_equal(T.T@G@T,G)
    out[x]=T
print('full all-norm multiset certifications using reflection stabilizers',len(out),'of',len(V),'missing',list(map(hex,sorted(V-out.keys()))),flush=True)
(S/'multiset_reflection.json').write_text(json.dumps(dict(indices=rec['indices'],basis=list(map(hex,B)),certificates={hex(x):T.tolist() for x,T in sorted(out.items())}),indent=2)+'\n')
(S/'multiset_symmetry.json').write_text(json.dumps(dict(indices=rec['indices'],basis=list(map(hex,B)),certificates={hex(x):T.tolist() for x,T in sorted(cert.items())}),indent=2)+'\n')

# Classify every singular label under the same triple-tensor stabilizer.
from all_contexts import contexts,hyperbolic,plateau
from linear_context import full_rank
all_singular={0}|set(map(int,labels))|set(cls)
unseen=set(all_singular);Wset=set();global_reps={};orb_counter=Counter()
for start in sorted(all_singular):
    if start not in unseen:continue
    reps={start:Id12};queue=deque([start]);unseen.remove(start)
    while queue:
        a=queue.popleft()
        for T,d in zip(stabs,maps):
            b=int(d[a])
            if b not in reps:
                reps[b]=T@reps[a];queue.append(b);unseen.remove(b)
    for x,Tx in reps.items():
        y=act(T0L,x)
        if y in reps:
            Wset.add(x)
            Ty=reps[y]
            # inverse via exact lattice isometry metric
            Tin=np.array(Matrix(Tx.tolist()).inv(),np.int64)
            T=T0L@Ty@Tin
            assert act(T,x)==x and np.array_equal(T@AL@T.T,DL) and np.array_equal(T.T@G@T,G)
            global_reps[x]=T
    orb_counter[len(reps)]+=1
assert not unseen and V<=Wset
print('singular labels with exact all-norm nonlinear collision',len(Wset),'of',len(all_singular),'stabilizer orbit size histogram',orb_counter,flush=True)
X,Y,co,iv=hyperbolic(G);Wok=np.zeros(4096,bool);Wok[list(Wset)]=True
pairs=(bits@G@bits[labels].T)%2
Dref=json.loads((S/'reflection_bound.json').read_text())
spaces={int(k,16):np.array(v,np.int64) for k,v in Dref['spaces'].items()}
hist=Counter();certs={}
for _,B in contexts(6):
    F=iv[spans(B)]
    if not np.all(Wok[F]):continue
    B=list(map(int,iv[list(B)]));counts=np.bincount(pairs[B].T@(1<<np.arange(6)),minlength=64)
    pp=plateau(counts)
    # use exact full rank bound only for first witness of a type
    shortest=int(np.count_nonzero(np.isin(labels,F)))
    # distinguish the 0-probe orbit by actual multiset separation in the
    # first two norm levels if needed.
    if shortest==0 or shortest==18:
        key=(shortest,pp,full_rank(np.vstack([spaces[int(x)] for x in F])))
    else:key=(shortest,pp)
    hist[key]+=1
    if key not in certs:
        certs[key]=dict(basis=list(map(hex,B)),certificates={hex(int(x)):global_reps[int(x)].tolist() for x in F})
print('contexts admitting this particular all-norm triple collision',sum(hist.values()),hist,flush=True)
(S/'multiset_orbits.json').write_text(json.dumps([dict(type=str(k),count=hist[k],**v) for k,v in certs.items()],separators=(',',':'))+'\n')
