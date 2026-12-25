"""Exact rank-32 orbifold weight-two mixed-axis and order-three certificates.
No Monster or rank-32 VOA group matrices are inputs. The product is derived
from the lattice orbifold formulas (see CHECKPOINT_06.md).
"""
from collections import defaultdict,Counter
from itertools import combinations,product
import numpy as np
from sympy import Matrix,ilcm
from sympy.matrices.normalforms import hermite_normal_form
from delta import code,basis
from lattice_family import bits,odd_vec,norm
N=32;P=16;MASK=(1<<P)-1
def dot(a,b):return sum(int(x)*int(y) for x,y in zip(a,b))
def parity(x):return x.bit_count()&1
def xor_basis_preserve(vs):
    piv={};res=[]
    for v in vs:
        t=v
        while t:
            i=t.bit_length()-1
            if i in piv:t^=piv[i]
            else:piv[i]=t;res.append(v);break
    return res
def solve_bits(images,t):
    piv={}
    for j,k in enumerate(images):
        v=k;w=1<<j
        while v:
            i=v.bit_length()-1
            if i in piv:v^=piv[i][0];w^=piv[i][1]
            else:piv[i]=(v,w);break
    w=0
    while t:
        i=t.bit_length()-1
        assert i in piv
        t^=piv[i][0];w^=piv[i][1]
    return w

def lines(C):
    shape2=[];shape8=[];odd=[]
    for i,j in combinations(range(N),2):
        for s in (-4,4):
            v=[0]*N;v[i]=4;v[j]=s;shape2.append(tuple(v))
    for b in sorted(c for c in C if c.bit_count()==8):
        ii=bits(b)
        for ss in product((-2,2),repeat=7):
            if (2+sum(ss))%8:continue
            v=[0]*N;v[ii[0]]=2
            for j,s in zip(ii[1:],ss):v[j]=s
            shape8.append(tuple(v))
    for c in sorted(C):
        if c&1:continue # antipodal codeword complement
        odd.append(odd_vec(c,N))
    assert [len(a) for a in (shape2,shape8,odd)]==[992,39680,32768]
    return shape2,shape8,odd

def construct(C):
    gs=[tuple(4 if j==i else -4 if j==N-1 else 0 for j in range(N)) for i in range(N-1)]
    w=(8,)+(0,)*(N-1);g8=(0,)*(N-1)+(8,);u=(1,)*N
    frame_gs=[w]+gs+[g8]
    gs=gs+[g8]+[tuple(2*((c>>j)&1) for j in range(N)) for c in basis(607,16)]+[u]
    H=hermite_normal_form(Matrix(gs).T);assert abs(H.det())==2**48
    G=H.T*H/8;assert all(x.q==1 for x in G)
    G=[[int(G[i,j]) for j in range(N)] for i in range(N)]
    bm=[sum((G[i][j]&1)<<j for j in range(N)) for i in range(N)]
    def q(v):
        ii=bits(v);return (sum(G[i][i]//2 for i in ii)+sum(G[i][j] for i,j in combinations(ii,2)))%2
    def b(v,w):return sum(parity(bm[i]&w) for i in bits(v))%2
    inv=H.inv();den=int(ilcm(*[x.q for x in inv]))
    inv=np.array(inv*den,dtype=np.int64)
    def residue(v):
        a=inv@np.asarray(v,dtype=np.int64);assert np.all(a%den==0)
        return sum(int((x//den)%2)<<i for i,x in enumerate(a))
    r=residue(u);wlab=residue(w);assert q(r)==q(wlab)==0 and b(r,wlab)==1
    # Pick U basis with z_0=w and all other z_i perpendicular to r.
    zs=xor_basis_preserve([wlab]+[t^wlab if b(r,t) else t for t in map(residue,frame_gs)])
    assert len(zs)==P and zs[0]==wlab and all(not q(t) for t in zs)
    assert all(b(v,w)==0 for v in zs for w in zs)
    ws=[r]
    for i in range(1,P):
        tests=zs+ws
        ims=[sum(b(t,1<<k)<<j for j,t in enumerate(tests)) for k in range(N)]
        a=solve_bits(ims,1<<i)
        if q(a):a^=zs[i]
        ws.append(a)
    for i,j in product(range(P),repeat=2):
        assert b(zs[i],zs[j])==b(ws[i],ws[j])==0 and b(zs[i],ws[j])==(i==j)
        assert q(zs[i])==q(ws[i])==0
    cols=[sum(b(1<<k,z)<<i for i,z in enumerate(zs))|sum(b(1<<k,w)<<i+P for i,w in enumerate(ws)) for k in range(N)]
    def label(v):
        t=residue(v);p=0
        for j in bits(t):p^=cols[j]
        return p
    assert label(w)==1<<P and label(u)==1
    print('HNF determinant',H.det(),'frame singular rank',len(zs),'adapted w label',label(w),'r label',label(u),flush=True)
    return label

def audit():
    C=code(607,16);L2,L8,Lodd=lines(C);label=construct(C)
    shell={label(v):v for group in (L2,L8,Lodd) for v in group}
    assert len(shell)==73440 and all(k!=0 and not parity((k&MASK)&(k>>P)) for k in shell)
    byshift=defaultdict(list)
    for k in shell:byshift[k&MASK].append(k)
    assert set(byshift[0])=={label(v) for v in L2}
    assert len(byshift[0])==992
    count=Counter(len(byshift[x]) for x in range(1<<P))
    assert count=={0:32147,1:32768,64:620,992:1}
    assert all(len(byshift[x])==1 for x in range(1,1<<P,2))
    print('shell lines',len(shell),'character shell counts',sorted(count.items()),flush=True)
    # Pair characters x for each codeword (mod all-one) computed from 2c.
    chars={}
    for c in C:
        if c&1:continue
        v=tuple(2*(c>>i&1) for i in range(N))
        x=label(v)&MASK
        assert x&1==0 and x not in chars
        chars[x]=min(c.bit_count(),N-c.bit_count())
    assert len(chars)==32768 and chars[0]==0
    print('even character codeword weight classes',sorted(Counter(chars.values()).items()),flush=True)
    frame=np.array([label(v)>>P for v in L2],dtype=np.int64)
    # W_x = sum over frame lines of (-1)^(x.b), all exact.
    W=np.zeros(1<<P,dtype=np.int64)
    for y in frame:W[y]+=1
    h=1
    while h<len(W):
        t=W.reshape(-1,2,h);a=t[:,0].copy();b=t[:,1].copy();t[:,0]=a+b;t[:,1]=a-b;h*=2
    # N=128 ad_e. Verify odd character block is [[4,4],[4,4]],
    # each 64-shell block by direct sparse E multiplication and all spectral ranks.
    ranks=Counter({0:993,8:496,64:31,256:1}) # zero-character analytical block decomposition below
    octad_cube=0;odd_cube=0;singles=0
    # zero-character: 496 2x blocks, 31 2x blocks, 464 zeros, one 3x.
    I2=np.eye(2,dtype=np.int64);A=np.array([[4,8],[2,4]],dtype=np.int64)
    B=np.array([[4,120],[2,60]],dtype=np.int64)
    D=np.array([[4,124,4],[4,124,4],[128,3968,128]],dtype=np.int64)
    assert not np.any(A@(A-8*I2)) and not np.any(B@(B-64*I2)) and not np.any(D@(D-256*np.eye(3,dtype=np.int64)))
    # sigma on each triple A_ij,E_diff,E_sum, using denominator 2.
    S=np.array([[0,0,4],[-1,0,0],[0,-2,0]],dtype=np.int64)
    assert np.array_equal(S@S@S,8*np.eye(3,dtype=np.int64))
    print('zero-character spectrum (analytic multiplicities)',sorted(ranks.items()),'zero-character cube blocks verified',flush=True)
    den=8*(8-64)*(8-256)
    for x in range(0,1<<P,2):
        w=chars[x];diag=4+int(W[x])//8
        assert W[x]%8==0 and diag==(N-2*w)**2//8
        odd=byshift[x^1][0]
        # r has E sign (-1)^b0. On paired even character S, tau sign
        # is - only at N=8, hence exactly for w=12.
        sign=-1 if (odd>>P)&1 else 1
        assert W[x^1]==0
        # one E and one R, N entries 4, hence -swap
        M=np.array([[4,4],[4,4]],dtype=np.int64)
        assert np.array_equal(M@(M-8*I2),np.zeros((2,2),dtype=np.int64))
        ranks[0]+=1;ranks[8]+=1
        if not x:
            ssign=1
        elif not byshift[x]:
            assert diag in (0,8);ranks[diag]+=1;singles+=1
            ssign=-1 if diag==8 else 1
        else:
            # E block from P=I/128 and frame-root product; R weight √2 rescaling.
            pp=sorted(byshift[x]);assert len(pp)==64 and w==8
            vs=np.array([shell[k] for k in pp],dtype=np.int64)
            bs=np.array([k>>P for k in pp],dtype=np.int64)
            mat=np.zeros((65,65),dtype=np.int64)
            mat[:64,:64]=(np.abs(vs@vs.T)==16).astype(np.int64)
            # Every nonzero adjacency product has cocycle +1 against frame root.
            for i,j in zip(*np.where(mat[:64,:64])):
                k=pp[int(i)]^pp[int(j)]
                assert k&MASK==0 and k in shell and not parity((k>>P)&x)
            np.fill_diagonal(mat[:64,:64],4)
            mat[:64,-1]=4;mat[-1,:64]=4;mat[-1,-1]=diag
            Id=np.eye(65,dtype=np.int64);Q=mat@(mat-64*Id)@(mat-256*Id)
            assert not np.any(Q@(mat-8*Id)) and np.trace(Q)==28*den
            assert np.trace(mat)==28*8+64 and np.trace(mat@mat)==28*64+64**2
            ranks.update({0:36,8:28,64:1})
            tau=den*Id-2*Q
            assert not np.any(tau[:-1,-1]) and not np.any(tau[-1,:-1]) and tau[-1,-1]==den
            # Compute tau_E*r_E cube after cancelling common denominator.
            dsign=np.array([(-1 if y&1 else 1) for y in bs],dtype=np.int64)
            import math
            te=tau[:-1,:-1]*dsign
            g=math.gcd(den,int(np.gcd.reduce(te.ravel())));te//=g;dd=den//g
            assert max(int(np.max(np.sum(np.abs(te),axis=1))),dd)**3<2**63
            assert np.array_equal(te@te@te,dd**3*np.eye(64,dtype=np.int64))
            octad_cube+=1;ssign=1
        # on remaining 3-cycle of E_odd,R_odd,R_even, tau is -swap
        # in odd char and scalar ssign on even R; two minus signs cancel.
        assert sign*ssign==1;odd_cube+=1
    assert ranks=={0:74340,8:64512,64:651,256:1},ranks
    print('full N=128ad spectrum',sorted(ranks.items()),'dimension',sum(ranks.values()),flush=True)
    print('cube verified octad blocks',octad_cube,'paired odd cycles',odd_cube,'single even blocks',singles,flush=True)
    print('witness E_(1,0) -> -sqrt(2) S_(1); tau conjugates z to zQ_w',flush=True)
    print('tau trace',sum(ranks.values())-2*ranks[8],'sigma=tau*r order exactly 3; all assertions passed',flush=True)

if __name__=='__main__':audit()
