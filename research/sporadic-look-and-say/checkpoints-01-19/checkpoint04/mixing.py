"""SLS04: explicitly construct a mixed Ising axis and its Miyamoto involution.
All tests are exact integer arithmetic in a rescaled, frame-adapted Pauli basis.
No Monster matrices/tables are inputs. Requires numpy, sympy (via algebra.py).
"""
from collections import Counter, defaultdict
from itertools import combinations_with_replacement
from random import Random
import numpy as np
from algebra import Algebra, A, L, T, MASK, parity
from extraspecial import gf_basis, dot

D=24
I=np.eye(D,dtype=np.int64)
def frame_adapt(B):
    frame=[p for p,v in B.shell.items() if max(map(abs,v))==4]
    U=gf_basis(frame)
    assert len(frame)==552 and len(U)==12
    S={0}
    for p in U:S|={p^q for q in S}
    assert len(S)==4096
    assert all(not parity((p&MASK)&(p>>12)) for p in S)
    assert {p for p in B.shell if p in S}==set(frame)
    # Projection onto original X labels is an isomorphism in the SLS03 basis.
    graph={p&MASK:p>>12 for p in S}
    assert len(graph)==4096
    def encode(p):
        a,b=p&MASK,p>>12
        return (b^graph[a])|(a<<12)
    def phase(a):
        # product of the U_i in increasing i order vs the unsigned Q_{U_a}
        return sum(parity(graph[1<<i]&((1<<12)-1)&a&~((1<<(i+1))-1))
                   for i in range(12) if a>>i&1)%2
    phases=[phase(a) for a in range(4096)]
    signs={p:(-1 if phases[p&MASK]^parity((encode(p)&MASK)&(p&MASK)) else 1)
           for p in B.shell}
    rng=Random(4)
    for _ in range(2000):
        p,q=rng.randrange(1<<24),rng.randrange(1<<24)
        def f(p):
            a=p&MASK
            return phases[a]^parity((encode(p)&MASK)&a)
        assert f(p)^f(q)^f(p^q)==parity((p>>12)&(q&MASK))^parity((encode(p)>>12)&(encode(q)&MASK))
    # s=4096^(-1/2) sum_a (-1)^phase(a)|a> is the common + vector.
    for i in range(12):
        assert all(phases[x]^phases[x^(1<<i)]==parity(graph[1<<i]&x) for x in range(4096))
    shell0=B.shell
    B.shell={encode(p):v for p,v in shell0.items()}
    B.byshift=defaultdict(list)
    for p in B.shell:B.byshift[p&MASK].append(p)
    B.keys=[A(i,j) for i,j in combinations_with_replacement(range(24),2)]+[L(p) for p in B.shell]+[T(i,x) for i in range(24) for x in range(4096)]
    print('frame subspace dimension',len(U),'shell lines',len(frame),'projection rank',len(gf_basis(graph)),flush=True)
    print('U graph columns (original X_i -> Z)',[hex(graph[1<<i]) for i in range(12)],flush=True)
    print('original ground vector signs',Counter(phases),'norm denominator 64',flush=True)
    return encode,signs,phases

def scaled_prod(B,k,l):
    """64 times product in basis A,E,R= sqrt(2)T; T key now denotes R."""
    d=B.prod(k,l)
    if k[0]==l[0]==2:return {p:2*v for p,v in d.items()}
    return d

def axis128(B,i=0):
    e={A(j,j):1+8*(i==j) for j in range(24)}
    for p in B.byshift[0]:e[L(p)]=-3 if B.shell[p][i] else 1
    e[T(i,0)]=32
    return e

def weight(B,k):return 2 if k[0]==2 else B.weight(k)

def raw_column(B,e,k):
    d=defaultdict(int)
    for j,c in e.items():
        for l,b in scaled_prod(B,j,k).items():d[l]+=c*b
    return {l:v for l,v in d.items() if v}

def walsh_coefficients(B,e,special):
    # Fourier transform over the maximal singular subgroup: odd-odd block of 64*N.
    W=np.zeros((4096,D,D),dtype=np.int64)
    for p in B.byshift[0]:
        v=np.array(B.shell[p],dtype=np.int64)
        W[p>>12]=e[L(p)]*(8*I-2*np.outer(v,v))
    h=1
    while h<4096:
        V=W.reshape(-1,2,h,D,D)
        l=V[:,0].copy();r=V[:,1].copy();V[:,0]=l+r;V[:,1]=l-r
        h*=2
    diag=np.diag([5+8*(j==special) for j in range(D)])*64
    W+=diag
    return W

def block(B,e,W,x,special=0):
    """Return the character block of N=128*ad_e, via direct product formulas."""
    aa=[A(i,j) for i,j in combinations_with_replacement(range(D),2)] if x==0 else []
    pp=sorted(B.byshift[x])
    kk=aa+[L(p) for p in pp]+[T(i,x) for i in range(D)]
    a=len(aa);m=len(pp);n=a+m+D
    pos={k:i for i,k in enumerate(kk)}
    mat=np.zeros((n,n),dtype=np.int64) # 64*N initially
    vv=np.array([B.shell[p] for p in pp],dtype=np.int64).reshape(-1,D)
    mat[-D:,-D:]=W[x]
    # E -> E: diagonal from diagonal A; other entries from frame lines.
    vals=np.array([p>>12 for p in pp],dtype=np.int64)
    co=np.zeros(4096,dtype=np.int64)
    for p in B.byshift[0]:co[p>>12]=64*e[L(p)]*(-1 if parity((p>>12)&x) else 1)
    C=co[vals[:,None]^vals[None,:]]
    C*=np.abs(vv@vv.T)==16
    np.fill_diagonal(C,64*(4+vv[:,special]**2))
    mat[a:a+m,a:a+m]=C
    # E -> R from the axis's single odd component; reciprocal by metric.
    C=np.array([(-1 if parity((p>>12)&0) else 1)*(8*I[:,special]-2*v*v[special])*32 for p,v in zip(pp,vv)],dtype=np.int64).reshape(-1,D).T
    mat[-D:,a:a+m]=C
    mat[a:a+m,-D:]=C.T # both weights 2
    if x==0:
        # A columns, including E and odd components; fill transposes by invariance.
        wt=np.array([weight(B,k) for k in kk],dtype=np.int64)
        for j,k in enumerate(aa):
            for l,c in raw_column(B,e,k).items():
                i=pos[l];mat[i,j]=c
                assert c*wt[i]%wt[j]==0
                mat[j,i]=c*wt[i]//wt[j]
    assert not np.any(mat%64), (x, np.unique(mat%64))
    return kk,mat//64

def components(M):
    adj=M!=0
    remaining=set(range(len(M)))
    while remaining:
        i=remaining.pop();todo=[i];comp=[i]
        while todo:
            i=todo.pop()
            for k in np.flatnonzero(adj[i]):
                k=int(k)
                if k in remaining:remaining.remove(k);todo.append(k);comp.append(k)
        yield sorted(comp)

def tau_block(B,e,W,x):
    """Return keys, integer numerator and common denominator for exact tau."""
    keys,N=block(B,e,W,x)
    Id=np.eye(len(keys),dtype=np.int64)
    den=8*(8-64)*(8-256)
    P=N@(N-64*Id)@(N-256*Id)
    num=den*Id-2*P
    import math
    g=math.gcd(den,int(np.gcd.reduce(num.ravel())))
    return keys,num//g,den//g

def apply_tau(B,e,W,vector):
    """Apply tau to a sparse rational vector in the adapted A,E,R basis."""
    from fractions import Fraction
    groups=defaultdict(dict)
    for k,c in vector.items():
        x=0 if k[0]==0 else k[1]&MASK if k[0]==1 else k[2]
        groups[x][k]=Fraction(c)
    result={}
    for x,v in groups.items():
        keys,num,den=tau_block(B,e,W,x)
        pos={k:i for i,k in enumerate(keys)}
        out=defaultdict(Fraction)
        for k,c in v.items():
            for i in np.flatnonzero(num[:,pos[k]]):
                out[keys[int(i)]]+=c*Fraction(int(num[i,pos[k]]),den)
        result.update({k:c for k,c in out.items() if c})
    return result

def apply_r(vector):
    """Apply the compatible extraspecial r=X_1 (bit zero), adapted basis."""
    out={}
    for k,c in vector.items():
        if k[0]==1:c*=(-1 if (k[1]>>12)&1 else 1)
        elif k[0]==2:k=T(k[1],k[2]^1)
        if c:out[k]=c
    return out

def apply_sigma(B,e,W,vector):
    """Order-three mixing transformation sigma=tau*r (rightmost acts first)."""
    return apply_tau(B,e,W,apply_r(vector))


def audit():
    B=Algebra();encode,signs,phases=frame_adapt(B)
    e=axis128(B);W=walsh_coefficients(B,e,0)
    print('axis scaled 128 supports',Counter(k[0] for k in e),'norm',sum(weight(B,k)*v*v for k,v in e.items())/128**2,flush=True)
    assert sum(weight(B,k)*v*v for k,v in e.items())==4096
    kk,M=block(B,e,W,0);vec=np.array([e.get(k,0) for k in kk]);assert np.array_equal(M@vec,256*vec)
    # raw direct multiplication of every member of the frame block is not needed:
    # the formulas for each entry are exact, and these independent raw columns catch coding errors.
    rng=Random(20261217);counts=Counter();dims=Counter();traces=Counter();witness=None;checks=0;swap_blocks=0
    frame_w=encode(B.label((8,)+(0,)*23));assert frame_w&MASK==0
    print('norm-eight frame residue in adapted coordinates',hex(frame_w),flush=True)
    samples={0,1,2,3}|set(rng.sample(range(4096),64))
    assert frame_w==1<<12 # permits pairing x with x xor 1 below
    saved_even=None;cube_pairs=0;denoms=Counter()
    for x in range(4096):
        keys,N=block(B,e,W,x)
        counts[len(keys)]+=1
        swaps=parity((frame_w>>12)&x);swap_blocks+=swaps
        wt=np.array([weight(B,k) for k in keys])
        assert np.array_equal(wt[:,None]*N,N.T*wt[None,:])
        if x in samples:
            for j in rng.sample(range(len(keys)),min(5,len(keys))):
                assert raw_column(B,e,keys[j])=={k:int(v)*64 for k,v in zip(keys,N[:,j]) if v}
                checks+=1
        # Exact polynomial + projector ranks; componentwise products avoid large sparse work.
        num=np.zeros_like(N)
        for c in components(N):
            J=N[np.ix_(c,c)];n=len(c);dims[n]+=1
            Id=np.eye(n,dtype=np.int64)
            # Conservative bound ensures no possible int64 overflow in fourth power.
            r=int(np.max(np.sum(np.abs(J),axis=1)))
            assert (r+256)**4<2**63
            P=J@(J-64*Id)@(J-256*Id)
            assert not np.any(P@(J-8*Id))
            # P / (8*(8-64)*(8-256)) is the spectral projector for eigenvalue 8.
            den=8*(8-64)*(8-256)
            assert np.trace(P)%den==0
            m8=int(np.trace(P)//den)
            # symmetric under weighted form, polynomial has distinct roots;
            # use trace and trace-square to recover all other multiplicities.
            t=int(np.trace(J))-8*m8;t2=int(np.trace(J@J))-64*m8
            assert (t2-64*t)%(256*(256-64))==0
            m256=(t2-64*t)//(256*(256-64))
            assert (t-256*m256)%64==0
            m64=(t-256*m256)//64
            m0=n-m8-m64-m256
            assert min(m0,m8,m64,m256)>=0
            for ev,m in [(0,m0),(8,m8),(64,m64),(256,m256)]:traces[ev]+=m
            # Check conjugation tau*z*tau = z*q_frame. On each character,
            # q_frame acts by (-1)^swaps, so tau must preserve or swap parity.
            tau_num=den*Id-2*P
            num[np.ix_(c,c)]=tau_num
            odd=np.array([keys[k][0]==2 for k in c])
            assert not np.any(tau_num[(odd[:,None]^odd[None,:])!=bool(swaps)])
            # Nonzero cross-sector entry in projector proves tau does not commute with z.
            if witness is None:
                for j in range(n):
                    if keys[c[j]][0]==2:continue
                    for i in range(n):
                        if keys[c[i]][0]==2 and P[i,j]:
                            witness=(x,keys[c[j]],keys[c[i]],int(-2*P[i,j]),den)
                            break
                    if witness is not None:break
            # Check that projector columns give an involution (follows from polynomial).
            # Exact tau = I - 2P/den, using rational arithmetic.
        # r = X_1 (adapted X bit zero) fixes even labels with sign
        # (-1)^(b&1) and shifts every R character x by 1.
        # sigma = tau r: on even-parity character E parts it acts within
        # the same block; the remaining three 24D spaces form a cycle.
        import math
        g=math.gcd(den,int(np.gcd.reduce(num.ravel())))
        Z=num//g;d=den//g;denoms[d]+=1
        m=len(keys)-D
        sign=np.array([(-1 if k[0]==1 and ((k[1]>>12)&1) else 1) for k in keys[:m]],dtype=np.int64)
        if not swaps:
            C=Z[:m,:m]*sign
            if m:
                rmax=int(np.max(np.sum(np.abs(C),axis=1)))
                assert max(rmax,d)**3<2**63
                assert np.array_equal(C@C@C,d**3*np.eye(m,dtype=np.int64))
            saved_even=(Z[-D:,-D:],d)
        else:
            assert saved_even is not None and m==D
            Y,dy=saved_even;X=Z[-D:,:m]*sign;F=Z[:m,-D:]
            rmax=max(int(np.max(np.sum(np.abs(H),axis=1))) for H in (X,Y,F))
            assert max(rmax,d,dy)**3<2**63
            assert np.array_equal(F@Y@X,d*d*dy*np.eye(D,dtype=np.int64))
            cube_pairs+=1;saved_even=None
    assert cube_pairs==2048
    print('tau block common denominators',sorted(denoms.items()),flush=True)
    print('order-three sigma=tau*r cube checked on all',cube_pairs,'paired character blocks',flush=True)
    assert traces=={0:96256,8:96256,64:4371,256:1},traces
    assert witness is not None
    from fractions import Fraction
    x,k,l,num,den=witness
    print('full character block sizes',sorted(counts.items()),flush=True)
    print('connected component sizes',sorted(dims.items()),flush=True)
    print('spectrum of 128 ad_e',sorted(traces.items()),'raw column checks',checks,flush=True)
    print('cross-sector witness character',x,'input',k,'output',l,'tau coefficient',Fraction(num,den),flush=True)
    print('witness lattice representative',B.shell[k[1]],flush=True)
    assert apply_tau(B,e,W,{k:1})=={l:-1}
    v={k:1};assert apply_sigma(B,e,W,apply_sigma(B,e,W,apply_sigma(B,e,W,v)))==v
    print('sparse action API witness and cube passed',flush=True)
    print('full character blocks swapping parity',swap_blocks,'preserving parity',4096-swap_blocks,flush=True)
    print('tau z tau = z q_frame; trace tau',196884-2*traces[8],'all assertions passed',flush=True)

if __name__=='__main__':audit()
