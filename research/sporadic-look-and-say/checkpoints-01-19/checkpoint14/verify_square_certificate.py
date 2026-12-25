"""Independent small verification: 299 explicit lattice vectors per code.

No full shell enumeration, spin construction, or quadratic kernel solver.
The lattice index 2^36 and congruence characterization are inherited from SLS02.
"""
import sys,json
from pathlib import Path
from itertools import combinations
from sympy import Matrix
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'checkpoint03'))
from lattice_rewrite import in_lattice
from difference_parity import select,generators,span

def check(greedy):
    if greedy:
        sys.path.insert(0,str(ROOT/'checkpoint10'))
        from greedy_bridge import discover
        _,C=discover()
    else:
        C=span(generators(select(23)[0][0],23))
    data=json.loads((Path(__file__).parent/('square_witness_greedy.json' if greedy else 'square_witness.json')).read_text())
    H=Matrix(data['raw_hnf']);assert abs(H.det())==2**36
    assert all(in_lattice(tuple(map(int,H[:,i])),C) for i in range(24))
    inv=H.inv();G=H.T*H/8
    variables=[(i,) for i in range(24)]+list(combinations(range(24),2))
    assert list(map(tuple,data['variable_order']))==variables
    # Rank by forward elimination on columns (different ordering than generator).
    rows=[]
    for v,label in zip(data['integer_shortest_vectors'],data['independent_shell_labels']):
        assert in_lattice(v,C) and sum(x*x for x in v)==32
        t=inv*Matrix(v);assert all(x.q==1 for x in t)
        x=sum((int(a)%2)<<i for i,a in enumerate(t))
        assert x==int(label,16)
        rows.append(sum((int(all(x>>i&1 for i in ids)))<<j for j,ids in enumerate(variables)))
    assert len(rows)==len(data['integer_shortest_vectors'])==len(data['independent_shell_labels'])==299
    q=sum((int(G[i,i])//2%2 if len(ids)==1 else int(G[i,ids[1]])%2)<<j for j,ids in enumerate(variables) for i in [ids[0]])
    assert q!=0 and data['kernel']==[hex(q)] and all((r&q).bit_count()%2==0 for r in rows)
    k=0
    for j in range(300):
        a=next((i for i in range(k,len(rows)) if rows[i]>>j&1),None)
        if a is None:continue
        rows[k],rows[a]=rows[a],rows[k]
        for i in range(k+1,len(rows)):
            if rows[i]>>j&1:rows[i]^=rows[k]
        k+=1
    assert k==299
    print('299 independent reversible shortest-vector tests verified; norm form spans kernel; full shell enumeration unnecessary',flush=True)
if __name__=='__main__':check('--greedy' in sys.argv)
