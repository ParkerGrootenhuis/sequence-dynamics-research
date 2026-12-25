"""Use the same sign-equation solver to recover the lattice parity kernel."""
import sys
from pathlib import Path
from itertools import product
import numpy as np
from sympy import Matrix
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'checkpoint16'))
from neighbor_completion import H_A,candidate,raw_lattice,events,select,generators,span
sys.path.insert(0,str(ROOT/'checkpoint18'))
from common_sign_solver import solve
def audit(C,kind):
    n=max(c.bit_length() for c in C)
    H,Q=H_A(C,n);G=H.T*H/2;inv=H.inv()
    # All raw coordinate norm-four vectors (physical squared norm two).
    roots=[tuple(2*(i==j) for i in range(n)) for j in range(n)]
    for c in C:
        if c.bit_count()!=4:continue
        inds=[i for i in range(n) if c>>i&1]
        for signs in product((-1,1),repeat=3):
            a=[0]*n
            for i,s in zip(inds,(*signs,1)):a[i]=s
            roots.append(tuple(a))
    labels=[]
    for a in roots:
        x=inv*Matrix(a);assert all(v.q==1 for v in x)
        labels.append(sum((int(v)%2)<<i for i,v in enumerate(x)))
    print(kind,'dimension',n,'shortest lines',len(roots),flush=True)
    answer=solve(n,labels,[1]*len(labels),False,max_degree=1)
    if answer is None:
        print('no linear character makes every shortest root odd',flush=True)
        assert n==8
        return
    D,I,P,K=answer
    choices=[P]
    for b in K:choices += [x^b for x in choices]
    Gi=np.array(G.inv(),dtype=np.int64);h=np.array(H,dtype=np.int64)
    seen=set()
    for c in choices:
        a=h@((Gi@np.array([(c>>i)&1 for i in range(n)]))%2)
        assert (a%2==1).all() and (a@a)%8==0
        flipped=a*np.where(a%4==1,1,-1)
        assert np.all((flipped-1)%4==0)
        seen.add(tuple(a))
    assert len(seen)==len(choices)
    print('root-excluding singular characters',len(seen),'all conjugate under coordinate signs',flush=True)
    HH,ap,Gnew=candidate(np.ones(n,dtype=np.int64),H)
    sys.path.insert(0,str(ROOT/'checkpoint10'))
    from greedy_bridge import shell
    _,V,*_=shell(n,C)
    Hold,*_=raw_lattice(C,V)
    assert HH==Hold
    print('recovered neighbor exact previous basis',HH.det(),'shortest shell',len(V),'shift',ap.tolist(),flush=True)
def run():
    if '--cyclic' in sys.argv:
        audit(set(span(generators(select(23)[0][0],23))),'cyclic')
    else:
        found=0
        for N,D,H,R,C in events():
            if R['extended_self_dual'] and R['extended_doubly_even']:
                audit(set(C),'length-free');found+=1
                if found==2:break
if __name__=='__main__':run()
