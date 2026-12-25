"""End-to-end bridge: from unbounded SLS08 search to shell and direct mixing.
No cyclic generator or target length is supplied to the discovery algorithm.
A cyclic coordinate normalization is computed only if needed for frame formula.
"""
from pathlib import Path
import sys,json
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'checkpoint08'))
from discover import events
from greedy_syndrome import kernel
from itertools import combinations,product
sys.path.insert(0,str(ROOT/'checkpoint04'))
import algebra
from direct_triality import Triality,frame_adapt
from mixing import axis128,walsh_coefficients,tau_block
import numpy as np
def discover():
    for N,D,H,R,C in events():
        if R['extended_self_dual'] and R['extended_doubly_even'] and not any(c.bit_count()==4 for c in C) and (N+8*(N%16!=0))//8>2:
            print('first rootless balanced perfect extension, N',N,'distance',D,'code dimension',R['k'],flush=True)
            return N,set(C)
def shell(N,C):
    O={tuple((-3 if j==i else 1)*(-1 if c>>j&1 else 1) for j in range(N)) for i in range(N) for c in C}
    E2=set();E8=set();d=min(c.bit_count() for c in C if c)
    for i,j in combinations(range(N),2):
        for a,b in product((-4,4),repeat=2):
            w=[0]*N;w[i]=a;w[j]=b;E2.add(tuple(w))
    for c in C:
        if c.bit_count()!=d:continue
        J=[j for j in range(N) if c>>j&1]
        for signs in product((-2,2),repeat=d):
            if sum(signs)%8:continue
            w=[0]*N
            for i,x in zip(J,signs):w[i]=x
            E8.add(tuple(w))
    print('direct shell sizes',len(O),len(E2),len(E8),flush=True)
    from lattice_rewrite import in_lattice
    V=O|E2|E8;assert all(in_lattice(v,C) and sum(x*x for x in v)==32 for v in V)
    return C,V,O,E2,E8

def main():
    N,C=discover();data=shell(N,C)
    algebra.build=lambda:data
    B=algebra.Algebra();adapted=frame_adapt(B)
    S=Triality(B);e=axis128(B);W=walsh_coefficients(B,e,0)
    for x in range(4096):
        k,M=S.block(x);j,Q,d=tau_block(B,e,W,x)
        assert k==j and np.array_equal(M*d,Q*8),(x,k[:1],d)
        if x%1024==0:print('raw greedy-coordinate mixing check',x,flush=True)
    print('raw greedy coordinate bridge succeeded without cyclic relabeling',flush=True)
    from finite_generators import main as generators
    generators(B,output='six_generators_greedy.json',cyclic=False,adapted=adapted)
if __name__=='__main__':main()
