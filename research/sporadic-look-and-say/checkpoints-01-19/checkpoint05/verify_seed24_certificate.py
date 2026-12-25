"""Fast independent verification of the compressed 24-to-37 seed witness.
Python standard library only; no search, NumPy, or imported lattice/group tables.
"""
import json
from math import prod
from collections import Counter
from pathlib import Path
from difference_parity import select,generators,span
from lattice_rewrite import odd,in_lattice,norm,diff

def verify_integer_det(rows):
    # Fraction-free Bareiss determinant, with pivot swaps.
    a=[list(map(int,row)) for row in rows];n=len(a);sign=1;prev=1
    for k in range(n-1):
        if not a[k][k]:
            i=next((i for i in range(k+1,n) if a[i][k]),None)
            if i is None:return 0
            a[k],a[i]=a[i],a[k];sign=-sign
        p=a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                v=p*a[i][j]-a[i][k]*a[k][j]
                assert v%prev==0
                a[i][j]=v//prev
        for i in range(k+1,n):a[i][k]=0
        prev=p
    return sign*a[-1][-1]

def main():
    cert=json.loads(Path(__file__).with_name('seed24_certificate.json').read_text())
    C=span(generators(select(23)[0][0],23))
    assert len(C)==4096 and min(c.bit_count() for c in C if c)==8
    seed=[tuple(v) for v in cert['seed']]
    assert len(seed)==24 and len(set(seed))==24
    assert all(len(v)==24 and norm(v)==32 and in_lattice(v,C) for v in seed)
    det=abs(verify_integer_det(seed));assert det==2**36
    pop=seed[:];depth=[0]*len(pop);seen=set(pop)
    for step in cert['steps']:
        u,w=step
        assert 0<=u<len(pop) and 0<=w<len(pop)
        v=diff(pop[u],pop[w])
        assert norm(v)==32 and in_lattice(v,C) and v not in seen
        pop.append(v);seen.add(v);depth.append(1+max(depth[u],depth[w]))
    d=cert['target_description'];c=d['codeword'];bs=d['octads'];pos=d['outside_indices']
    assert c in C and len(bs)==len(pos)==12
    assert all(b in C and b.bit_count()==8 for b in bs) and span(bs)==C
    assert all(0<=i<24 and not (b>>i&1) for b,i in zip(bs,pos))
    b=d['inside_octad'];i=d['inside_index'];assert b in bs and 0<=i<24 and b>>i&1
    target={odd(j,c) for j in range(24)}|{odd(j,c^a) for a,j in zip(bs,pos)}|{odd(i,c^b)}
    ids=cert['target_indices'];assert len(ids)==37 and len(set(ids))==37 and all(0<=i<len(pop) for i in ids)
    assert {pop[i] for i in ids}==target and len(target)==37
    print('seed determinant',det,'verified difference steps',len(cert['steps']))
    print('target sign codeword',hex(c),'target size',len(target),'depth',max(depth[i] for i in ids))
    print('depth histogram of certificate',sorted(Counter(depth).items()))
    print('certificate complete; by the 37-seed theorem and rank lower bound the exact minimum is 24')
if __name__=='__main__':main()
