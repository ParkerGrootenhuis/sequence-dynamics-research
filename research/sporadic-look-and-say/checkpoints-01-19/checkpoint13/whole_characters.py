"""Fourth-degree scalar reciprocity on ENTIRE character spaces, no coordinate patch.

Use common zero-character sector and three dimension-24 nonzero characters.
Derive necessary moment equations symbolically; exact array checks use actual
shell and frame residue labels. No local or global exchange matrix is input.
"""
import sys
from pathlib import Path
from itertools import combinations
from sympy import symbols, Rational as Q, factor, expand, solve
import numpy as np
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'checkpoint12'))
from local_reciprocity import Model, Algebra,frame_adapt,MASK,eps
s,a,c,d,k,t=symbols('s a c d k t');ell=24*c+4*d
def check_geometry(B):
    M=Model(B);N=24
    arr=np.array([B.shell[M.odd[i]] for i in range(N)],np.int64)
    # Choose signs of representatives merely for geometric comparison.
    for i in range(N):
        if arr[i,i]>0:arr[i]*=-1
    assert np.array_equal(arr,np.ones((N,N),np.int64)-4*np.eye(N,dtype=np.int64))
    assert np.array_equal(arr.T@arr,16*np.eye(N,dtype=np.int64)+16*np.ones((N,N),np.int64))
    for (i,j,sg),p in M.frame.items():
        v=B.shell[p];assert v[i]*v[j]==16*sg and sum(x!=0 for x in v)==2
        assert eps(p>>12,1)==-sg
    for i,j in combinations(range(N),2):assert M.odd[i]^M.odd[j]==M.frame[i,j,-1]
    # Each triangle of coordinate pairs yields four Cocycle-positive shell
    # triples; product of frame signs is -1.
    for i,j,l in combinations(range(N),3):
        for u in (-1,1):
            for v in (-1,1):
                p,q=M.frame[i,j,u],M.frame[j,l,v]
                assert p^q==M.frame[i,l,-u*v] and p&MASK==q&MASK==0
    # Compute cross tensor from actual v_i and Pauli phases at normalized
    # compatible branches. F is the cubic on the norm-sqrt(2) basis.
    # For c=1/8,d=-1/4, T=16 F=4 delta_jk - v_ij v_ik.
    # Check labels of mixed interactions, including both spin sectors.
    assert all((p&MASK)==1 and eps(p>>12,1)==1 for p in M.odd.values())
    T=4*np.broadcast_to(np.eye(N,dtype=np.int64),(N,N,N))-arr[:,:,None]*arr[:,None,:]
    i,j,l=np.indices(T.shape)
    exp=np.where((i==j)&(j==l),-5,np.where((i==j)|(j==l)|(i==l),3,-1))
    assert np.array_equal(T,exp)
    print('whole K-patch dimensions',300+len(M.frame),len(M.odd),24,24,flush=True)
    print('all reference shell triangles',4*2024,'verified in raw labels',flush=True)
    return M,T
def derive():
    ell0=symbols('ell0')
    eq=16*s*s*276-4*ell0**2*276
    roots=solve(eq,ell0);print('two trace-norm roots ell',roots,flush=True)
    # Hilbert-Schmidt norm of W0 x channel x channel tensor:
    NE=8+184*s**2+276*k**2
    NR=8+Q(299,2)*a**2+552*(12*c**2+4*c*d+8*d**2)
    # F raw tensor reduced Gram diag common; E and V offdiag values:
    ge=4*(24*c**2+8*c*d+4*d**2);gv=8*(2*c*d+4*d**2)
    candidates=[]
    for el in roots:
        # off-channel norm and cross-trace equations
        op=[el*k,2*s*a,-4*el*d]
        # compare equal squares, and equal cyclic cross contractions.
        # ell != 0, s !=0, branches with a=0 will fail NE==NR.
        print('ell',el,'a=0 shell action norm gap',
              factor((NE-NR).subs({a:0,k:0,d:0,c:el/24})),flush=True)
        eqs=[expand(op[0]**2-op[1]**2),expand(op[2]**2-op[1]**2),
              expand(op[0]**2-op[1]*op[2])]
        for sol in solve(eqs,(d,k),dict=True):
            cs=expand((el-4*sol[d])/24)
            z={d:sol[d],k:sol[k],c:cs}
            nm=factor((NE-NR).subs(z))
            assert factor(nm-138*(s*s-a*a))==0
            for av in solve(nm,a):
                branch={a:av,d:expand(sol[d].subs(a,av)),k:expand(sol[k].subs(a,av)),c:expand(cs.subs(a,av))}
                pure=factor((ge**2-gv**2).subs(branch))
                print('norm branch',branch,'reduced cross Gram gap',pure,flush=True)
                if pure!=0:continue
                # Signed triangle relation remains; the direct cross
                # contraction distinguishes it below. Zero-character pure
                # cubic condition: (4s)^3 t = (2ell)^3 k.
                branch[t]=expand((el/(2*s))**3*branch[k])
                candidates.append(branch)
    assert len(candidates)==4,candidates
    return candidates
def cross_test(T,branches):
    N=24
    # G contracts over the untouched channel. F raw=T/16; all normalized
    # basis contractions have an additional common 1/8.
    G=np.einsum('acn,bdn->abcd',T,T,optimize=True)
    def con(U,V):
        i,j=np.nonzero(U);k,l=np.nonzero(V)
        return int(np.sum(G[i[:,None],j[:,None],k[None,:],l[None,:]]*U[i,j][:,None]*V[k,l][None,:]))
    # scaled metric contraction: multiply by 2/w (w=2 on D,frame; X=1).
    ev_zero=vw_zero=0
    for i in range(N):
        mat=np.eye(N,dtype=np.int64);mat[i,i]=9
        ev_zero+=con(mat,mat);vw_zero+=con(mat,mat)
    fm_ev=fm_vw=fp_vw=0
    for i,j in combinations(range(N),2):
        U=np.eye(N,dtype=np.int64);U[i,i]=U[j,j]=-3
        V=np.zeros((N,N),np.int64);V[i,j]=V[j,i]=4
        ev_zero+=2*con(U,V);vw_zero+=2*con(V,V)
        S=np.zeros((N,N),np.int64);S[i,j]=S[j,i]=8
        F=np.eye(N,dtype=np.int64);F[i,i]=F[j,j]=-3;F[i,j]=F[j,i]=4
        P=F.copy();P[i,j]=P[j,i]=-4
        fm_ev+=con(S,F);fm_vw+=con(F,F);fp_vw+=con(-P,P)
    den=16**2*8**2*2*8
    true_ev=Q(ev_zero+fm_ev,den);true_vw=Q(vw_zero+fm_vw+fp_vw,den)
    wrong_ev=Q(ev_zero-fm_ev,den)
    assert true_ev==true_vw and wrong_ev!=true_vw
    print('cross contractions normalized good EV,VW',true_ev,true_vw,flush=True)
    print('cross contractions wrong sign EV,VW',wrong_ev,true_vw,'gap',wrong_ev-true_vw,flush=True)
    good=[]
    for z in branches:
        eta=expand(8*z[c]/s)
        if expand(z[k]-eta*s)==0:good.append(tuple(expand(v.subs(z)) for v in (s,a,c,d,k,t)))
    assert set(good)=={(s,s,s/8,-s/4,s,s),(s,s,-s/8,s/4,-s,s)}
    print('all admissible whole-character moment branches',good,flush=True)
def audit(B):
    M,T=check_geometry(B)
    branches=derive()
    cross_test(T,branches)
if __name__=='__main__':
    if '--greedy' in sys.argv:
        sys.path.insert(0,str(ROOT/'checkpoint10'))
        from greedy_bridge import discover,shell,algebra
        N,C=discover();data=shell(N,C);algebra.build=lambda:data
    B=Algebra();frame_adapt(B);audit(B)
