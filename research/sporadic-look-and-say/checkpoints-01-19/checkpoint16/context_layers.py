"""Derive the first nonconstant even moment and the complete sign-context separation.
The primitive polynomial and multiplicative context families are inputs, not outputs.
"""
import sys,json
from pathlib import Path
from itertools import combinations_with_replacement
import numpy as np
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'checkpoint14'))
from square_laws import raw_lattice,build_data,rank
from sector_forcing import crosses

def sparse(h):
    # Mere existential triple coverage does NOT force a full new type.
    x0=1;d=h-1;lo=d//2;hi=d-lo
    new=1<<h
    U=[i<<1 for i in range(1<<lo)]
    W=[(i<<(1+lo))^x0 for i in range(1<<hi)]
    T={new^x for x in U+W}
    A={x for x in range(1<<h) if x&1}
    assert {x^y for x in U for y in W}==A
    assert len(T)==2**lo+2**hi
    assert all(any((t^a) in T for t in T) for a in A)
    assert any((t^a) not in T for t in T for a in A)
    print('existential-only sparse completion',len(T),'versus all-context completion',1<<h,flush=True)

def audit(greedy):
    C,V,*_=build_data(greedy)
    H,G,arr,labels,label=raw_lattice(C,V);n=len(G)
    # Degree0 oriented averages are all constant; degree1 exactly zero.
    # Degree2 context probe any shortest line. Choose one measured full cross.
    # In raw coordinates coordinate half sums and differences are already in
    # the measured shell; they are a convenient spanning subset, not a sector.
    tests=arr[np.max(np.abs(arr),axis=1)==4]
    ij=list(combinations_with_replacement(range(n),2))
    M=np.array([[int(v[i])*int(v[j]) for i,j in ij] for v in tests],np.int64)
    prime=101;p={};witness=[]
    for row,v in zip(M,tests):
        r=row.copy()%prime
        for i,old in sorted(p.items()):
            r=(r-r[i]*old)%prime
        nz=np.flatnonzero(r)
        if len(nz):
            j=int(nz[0]);p[j]=r*pow(int(r[j]),-1,prime)%prime
            witness.append(v.tolist())
    assert len(p)==len(ij)
    # Over real numbers full rank follows from a nonzero minor mod prime.
    # Context inner products of projectors are squared dot products.
    # Equal signatures imply equal projectors, hence equal unoriented lines.
    print('orientation-averaged degree ranks',[(0,1),(1,0),(2,len(p))],
          'quadratic probe count',len(tests),'independent probes',len(witness),flush=True)
    # Sign evaluation at each lattice basis residue gives a separating context.
    L=(labels[:,None]>>np.arange(n,dtype=np.int64))%2
    G2=G%2
    assert rank([sum(int(b)<<j for j,b in enumerate(row)) for row in G2])==n
    signatures=((L@G2)%2)@(1<<np.arange(n,dtype=np.int64))
    counts=[len(np.unique(signatures&((1<<i)-1))) for i in range(n+1)]
    assert counts[-1]==len(arr) and len(set(map(int,signatures)))==len(arr)
    print('progressive sign-context signatures',counts,flush=True)
    print('whole sign function space:',len(arr),'distinct characters; exact Fourier orthogonality by cancellation',flush=True)
    w,F=next(crosses(arr,label));sparse(len(F))
    path=Path(__file__).parent/('context_witness_greedy.json' if greedy else 'context_witness.json')
    path.write_text(json.dumps(dict(prime=prime,rank=len(p),shortest_raw_probes=witness,sign_signature_counts=counts),indent=2)+'\n')
if __name__=='__main__':audit('--greedy' in sys.argv)
