"""Defect diagnostics without imposing balance; alternate-field geometry."""
from field_greedy import Field,grow,complete,audit
from itertools import product
from collections import Counter
from pathlib import Path
import json

def main():
    out={}
    for q,n in [(2,32),(3,14),(4,22),(5,32),(7,9)]:
        F=Field(q);H,rows=grow(q,3,n)
        result=[]
        for row in rows:
            s=row['n']
            if not row['perfect'] or row['k']<=1:continue
            C=H[:s]
            B,r=F.kernel(C)
            fs=[]
            for h in [False,True] if q==4 else [False]:
                G,rk,V=complete(F,B,h)
                fs.append({'hermitian':h,'rank':rk,'one_coordinate_solutions':len(V),'balanced':2*len(B)==s+1,'already_self_dual':rk==0 and 2*len(B)==s})
            print('Hamming q',q,'n',s,'r',r,'k',len(B),'forms',fs,flush=True)
            result.append({'n':s,'r':r,'k':len(B),'forms':fs})
        out[str(q)]=result
    # The nontrivial ternary 4-code is already self-dual.
    H,_=grow(3,3,4);F=Field(3);B,r=F.kernel(H)
    assert F.rank([[F.dot(x,y) for y in B] for x in B])==0
    W=Counter(sum(x!=0 for x in w) for w in F.span(B));assert W=={0:1,3:8}
    print('ternary rank-0 branch weight enumerator',dict(W),'Construction A min norm 1, 8 vectors',flush=True)
    # All coordinate gauges for the quaternary Hamming prefix: invariant
    # Hermitian product succeeds, Euclidean product may depend on gauge.
    H,_=grow(4,3,5);F=Field(4);gauges=Counter()
    for lam in product(range(1,4),repeat=5):
        A=[F.scale(a,h) for a,h in zip(lam,H)]
        B,_=F.kernel(A)
        G,e,ev=complete(F,B,False);J,h,hv=complete(F,B,True)
        gauges[e,len(ev),h,len(hv)]+=1
    print('quaternary all 3^5 gauge choices (Euclidean rank/extensions, Hermitian rank/extensions)',gauges,flush=True)
    out['gf4_gauges']={str(k):v for k,v in gauges.items()}
    # The lattice norm counts follow from residue min shapes.
    T,_=grow(3,5,11);a=audit(3,T)['euclidean'];assert a['weights'][6]==264
    print('ternary Golay real Construction A: rank12 det1 min norm2 kissing',a['weights'][6],flush=True)
    Q,_=grow(4,3,5);a=audit(4,Q)['hermitian'];assert a['weights'][4]==45
    print('quaternary hexacode Eisenstein lift: rank12 determinant',3**6,'min norm4 kissing',a['weights'][4]*2**4+6*6,flush=True)
    Path('reciprocity_controls.json').write_text(json.dumps(out,indent=2)+'\n')
    print('all assertions passed')
if __name__=='__main__':main()
