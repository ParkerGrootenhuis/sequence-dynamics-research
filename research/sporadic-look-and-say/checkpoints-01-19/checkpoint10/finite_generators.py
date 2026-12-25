"""Six compact executable generator descriptors for the Monster-compatible action.
Recipe uses geometry and Clifford intertwining, not product tables.
Identification uses the standard Co0 generation and Monster 2B maximality theorems.
"""
import sys,json
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'checkpoint04'))
from direct_triality import Algebra,frame_adapt,MASK
from lifts import inverse,xor_map,lift,onvec
from extraspecial import gf_basis,mul
from lattice_rewrite import sextet,transform
from algebra import canon
import numpy as np
from sympy.combinatorics import Permutation,PermutationGroup
sys.path.insert(0,str(ROOT/'checkpoint07'))
# prior code_symmetry imports already-loaded difference_parity (same functions)
from code_symmetry import Code,automorphisms,permute
from random import Random

def descriptor(B,F,fn,name,encode):
    # F maps original packed labels (before Walsh coordinate swap) -> adapted labels.
    hcols=[F(B.label(fn(tuple(map(int,B.H[:,i]))))) for i in range(24)]
    old=[F(c) for c in B.cols]
    inv=inverse(old);J=[xor_map(hcols,x) for x in inv]
    gens=[(0,v&MASK,v>>12) for v in J]
    for i,g in enumerate(gens):
        assert mul(g,g)==(0,0,0)
        for j,h in enumerate(gens):
            gh=mul(g,h);hg=mul(h,g)
            assert gh[1:]==hg[1:] and (gh[0]^hg[0])==(abs(i-j)==12)
    for p,w in B.shell.items():assert B.shell[xor_map(J,p)]==canon(fn(w))
    # Unique common + eigenspace by trace projector; integer vector representative.
    for x in range(4096):
        v=np.zeros(4096,dtype=np.int64);v[x]=1
        for g in gens[12:]:
            v+=onvec(g,v)
            if not np.any(v):break
        if np.any(v):break
    assert np.any(v)
    v//=np.gcd.reduce(np.abs(v));norm=int(v@v)
    assert all(np.array_equal(onvec(g,v),v) for g in gens[12:])
    # No dense spin matrix: U|x> = Q_lift(X_x) v/sqrt(norm).
    # Orthogonality/intertwining follows from the extraspecial generator relations.
    M=[list(fn(tuple(2*int(j==i) for j in range(24)))) for i in range(24)]
    assert np.array_equal(np.array(M)@np.array(M).T,4*np.eye(24,dtype=int))
    print(name,'Pauli generator images',gens,'first column norm',norm,'support',np.count_nonzero(v),'all shell lines checked',flush=True)
    return dict(name=name,twice_matrix_columns=M,residue_images=J,pauli_images=gens,ground_norm=norm,ground_support=[(int(i),int(v[i])) for i in np.flatnonzero(v)])

def main(B=None,output="six_generators.json",cyclic=True,adapted=None):
    if B is None:B=Algebra()
    F,signs,phases=frame_adapt(B) if adapted is None else adapted
    assert not any(phases) and all(s==1 or s==-1 for s in signs.values())
    basis=gf_basis(B.C);C=Code('generated original binary Golay',basis,24)
    cert=automorphisms(C);assert cert['order']==244823040
    candidates=cert['witnesses'][:];R=Random(2026);R.shuffle(candidates)
    first=[list(range(1,23))+[0,23]] if cyclic else candidates
    for cyc in first:
        assert C.verify(C,cyc)
        for p in candidates:
            G=PermutationGroup([Permutation(cyc),Permutation(p)])
            if G.order()==cert['order']:break
        else:continue
        break
    else:raise AssertionError('need more than two permutation generators')
    assert C.verify(C,p)
    print('two coordinate permutations generate exact order',G.order(),cyc,p,flush=True)
    # Orbit of one octad under G spans the complete code.
    o=min(c for c in B.C if c.bit_count()==8)
    O={o};todo=[o]
    while todo:
        v=todo.pop()
        for g in (cyc,p):
            w=permute(v,g)
            if w not in O:O.add(w);todo.append(w)
    assert len(O)==759 and len(gf_basis(O))==12
    print('sign octad',hex(o),'orbit',len(O),'span rank',len(gf_basis(O)),flush=True)
    def pf(g):
        inv=[g.index(i) for i in range(24)]
        return lambda v:tuple(v[j] for j in inv)
    tetrads=sextet(B.C)
    funcs=[('cycle',pf(cyc)),('permutation',pf(p)),('octad sign',lambda v:tuple((-1 if o>>i&1 else 1)*x for i,x in enumerate(v))),('sextet',lambda v:transform(v,tetrads))]
    descs=[descriptor(B,F,f,name,F) for name,f in funcs]
    # One Pauli seed plus its conjugates under the four compatible lifts.
    # Track independent residues and short words; central sign is a commutator.
    seed=1
    independent=[seed];words=[[]];i=0
    while i<len(independent):
        v=independent[i]
        for j,D in enumerate(descs):
            y=xor_map(D['residue_images'],v)
            if len(gf_basis(independent+[y]))>len(independent):
                independent.append(y);words.append(words[i]+[j])
                if len(independent)==24:break
        if len(independent)==24:break
        i+=1
    assert len(independent)==24
    assert any((((u&MASK)&(v>>12)).bit_count()+((v&MASK)&(u>>12)).bit_count())%2 for u in independent for v in independent)
    print('single Pauli conjugate basis rank',len(independent),'depth max',max(map(len,words)),flush=True)
    Path(ROOT/'checkpoint10'/output).write_text(json.dumps(dict(coordinate_order=cert['order'],coordinate_permutations=[cyc,p],sign_octad=o,sign_orbit_size=len(O),sextet=sextet(B.C),lifts=descs,pauli_seed=seed,pauli_residue_basis=independent,conjugation_words=words,mixing='direct_triality.Triality(B).sparse; divide coefficients by 8'),indent=2)+'\n')
    print('six compact generator descriptors complete',flush=True)
if __name__=='__main__':main()
