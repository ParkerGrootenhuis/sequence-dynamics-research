"""Exact code/geometry inputs to the rank-32 QR full-frame and centralizer proofs."""
from collections import Counter
from itertools import combinations
from math import prod
from sympy.combinatorics import Permutation,PermutationGroup
from delta import code as delta_code,basis
from difference_parity import span,generators
from code_symmetry import cyclic31,gf_pivots,permute,in_span
from saturation import incidence
import json

def main():
    cert=json.load(open('code_group_certificate.json'))
    QR=delta_code(607,16)
    RM=span(cyclic31()['cyc001'])
    # Check the two named symmetry groups through independently given standard actions.
    qr=sum(1<<((k*k)%31) for k in range(1,31))
    g=list(generators(qr,31));piv=gf_pivots(g)
    t=[(i+1)%31 for i in range(31)]+[31]
    j=[31]+[(-pow(i,-1,31))%31 for i in range(1,31)]+[0]
    for p in (t,j):
        assert all(in_span(permute(v,p),piv) for v in g)
    G=PermutationGroup([Permutation(t),Permutation(j)])
    assert G.order()==31*(31**2-1)//2==cert['groups']['delta607']['order']
    print('explicit projective generators preserved independent QR code; PSL(2,31) order',G.order(),flush=True)
    rm=[sum(1<<i for i in range(32) if i&m==m) for m in range(32) if m.bit_count()<=2]
    piv=gf_pivots(rm)
    aff=[[x^(1<<i) for x in range(32)] for i in range(5)]
    aff += [[x^((x>>j&1)<<i) for x in range(32)] for i in range(5) for j in range(5) if i!=j]
    assert all(all(in_span(permute(v,p),piv) for v in rm) for p in aff)
    assert PermutationGroup([Permutation(p) for p in aff]).order()==32*prod(32-2**i for i in range(5))==cert['groups']['cyc001']['order']
    print('explicit affine generators preserved independent RM code; AGL(5,2) order',cert['groups']['cyc001']['order'],flush=True)
    for name,C in [('QR',QR),('RM',RM)]:
        O=[b for b in C if b.bit_count()==8];q=incidence(O,32,4)
        hist=Counter()
        for b in C:
            if b.bit_count()==16:
                # any shortened codeword is 0, b, or an octad within b
                k=2+sum(o&b==o for o in O)
                assert k&(k-1)==0;hist[k]+=1
        print(name,'quad incidence',sorted(q.items()),'shortened size on 16-support',sorted(hist.items()),flush=True)
        if name=='QR':
            assert max(q)==4 and max(hist)==8
            print('QR: tetrad fibers <32 antipodal lines; all 16-support fibers <32',flush=True)
        else:assert q[7]==1240 and hist[32]==62
    # QR frame count follows from the analytic residue classification: 0 support
    # gives coordinate frame or four-coordinate tetrad; weights 8/12 impossible;
    # weight16 shortened bound; odd norm8 impossible by odd pairing argument.
    L=2**16*cert['groups']['delta607']['order']
    C=2**33*(L//2);G=3*C
    assert [L,C,G]==[975175680,4188347653454561280,12565042960363683840]
    print('unique QR norm8 frame -> Aut(lattice) order',L,flush=True)
    print('orthogonal algebra parity centralizer order',C,'generated group/normalizer order',G,'index 3',flush=True)
    print('all computational assertions passed')
if __name__=='__main__':main()
