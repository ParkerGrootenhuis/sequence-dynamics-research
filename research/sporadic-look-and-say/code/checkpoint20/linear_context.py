"""Stronger completeness: a context must linearly resolve all quadratic descriptions.
Check actual projector span, and pooled probe ranks for representative contexts.
"""
import json,sys
from pathlib import Path
from itertools import combinations_with_replacement
from collections import Counter
import numpy as np
from sympy import Matrix
from sympy.polys.matrices import DomainMatrix
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'checkpoint19'))
from geometry_collisions import native,build_data,raw_lattice,catalog,independent_w
from all_contexts import spans

def projectors(A):
    n=A.shape[1];ij=list(combinations_with_replacement(range(n),2))
    return np.column_stack([A[:,i]*A[:,j] for i,j in ij])

def rank_mod(A,p=101):
    piv={}
    for a in A:
        row=a.copy()%p
        for j,v in sorted(piv.items()):
            if row[j]:row=(row-row[j]*v)%p
        nz=np.flatnonzero(row)
        if len(nz):
            j=int(nz[0]);piv[j]=(row*pow(int(row[j]),-1,p))%p
    return len(piv)

def full_rank(A):
    r=rank_mod(A)
    if r==A.shape[1] or r==min(A.shape):return r
    exact=DomainMatrix.from_Matrix(Matrix(A.tolist())).rank()
    assert exact>=r
    return exact

def companions():
    for args in [(2,3,7),(3,3,4),(3,5,11),(4,3,5)]:
        arr,labels,G,J,den,m,label,det=native(*args)
        rank=full_rank(projectors(arr));n=len(G)
        print('branch',args,'quadratic rank',rank,'ambient maximum',n*(n+1)//2,'max commuting scalar channels if nondegenerate sign law',1<<(n//2),flush=True)
        if args==(4,3,5):
            assert rank==78
            records=json.loads((Path(__file__).parent/'all_contexts.json').read_text())
            D,_=catalog(arr,labels,J)
            assert not set(map(int,labels))&set(D) and len(labels)+len(D)==2**(n-1)+2**(n//2-1)-1
            print('all nonzero singular residues represented by shortest or first-collision lines',len(labels)+len(D),flush=True)
            pool={w:projectors(np.array(sorted(F),np.int64)).sum(axis=0) for w,F in D.items()}
            SS=projectors(arr)
            for rec in records['rows']:
                B=[int(x,16) for x in rec['witness']];V=set(spans(B))
                probes=SS[[int(l) in V for l in labels]]
                extra=[pool[w] for w in V if w in pool]
                M=np.concatenate([probes,np.array(extra,np.int64)],axis=0)
                assert len(M)<=63
                r=full_rank(M)
                print('K12 stratum witness',rec['probes'],'shortest',len(extra),'pooled longer','rank',r,'unresolved quadratic directions',rank-r,flush=True)
def leech(greedy):
    C,V,*_=build_data(greedy);H,G,arr,labels,label=raw_lattice(C,V);n=len(G)
    records=json.loads((ROOT/'checkpoint19'/('frames_greedy.json' if greedy else 'frames.json')).read_text())
    for rec in records:
        F=np.array(rec['frame'],np.int64)
        from itertools import combinations
        P=np.array([(a+sg*b)//2 for a,b in combinations(F,2) for sg in (-1,1)],np.int64)
        r=rank_mod(projectors(P))
        assert r==n*(n+1)//2
        print('Leech context',rec['w'],'probe quadratic rank',r,'total scalar channels',1<<(n//2),flush=True)
if __name__=='__main__':
    if '--leech' in sys.argv:leech('--greedy' in sys.argv)
    else:companions()
