"""Exact design automorphism groups and projective monomial lifts."""
import sys,json
from pathlib import Path
from itertools import permutations,product
from field_greedy import Field,grow,audit
from projective_certificate import norm,apply
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'checkpoint07'))
from code_symmetry import automorphisms,permute

class Design:
    def __init__(self,n,blocks):
        self.n=n;self.blocks=set(blocks);L=sorted(blocks)
        self.inc=[sum((w>>i&1)<<j for j,w in enumerate(L)) for i in range(n)]
        self.all=(1<<len(L))-1;self.invariant=(n,len(L))
    def verify(self,B,p):
        return {permute(w,p) for w in self.blocks}==B.blocks

def matrices(F,H,p,frob=False):
    r=len(H[0]);B=[tuple(F.power(x,2) for x in h) for h in H] if frob else H
    inds=[B.index(tuple(int(i==j) for i in range(r))) for j in range(r)]
    imgs=[norm(F,H[p[i]]) for i in inds]
    if F.rank(imgs)!=r:return []
    O=[]
    for s in product(range(1,F.q),repeat=r-1):
        M=[imgs[0]]+[F.scale(a,v) for a,v in zip(s,imgs[1:])]
        if all(norm(F,apply(F,M,h))==norm(F,H[p[i]]) for i,h in enumerate(B)):O.append(M)
    return O

def run(q,d,n,form):
    F=Field(q);H,_=grow(q,d,n);a=audit(q,H)[form];E=a['generator'];N=n+1
    words=F.span(E);wmin=a['distance']
    blocks={sum(1<<i for i,x in enumerate(w) if x) for w in words if sum(x!=0 for x in w)==wmin}
    D=Design(N,blocks);G=automorphisms(D)
    # E^T is a parity check in the Euclidean case. In the Hermitian
    # case conjugate E^T so the usual linear dot product sees the kernel.
    J=list(zip(*E))
    if form=='hermitian':J=[tuple(F.power(x,2) for x in h) for h in J]
    ker=matrices(F,J,tuple(range(N)));assert len(ker)==1
    lifts=[]
    for p in G['witnesses']:
        M=matrices(F,J,p)
        lifts.append({'p':p,'matrix':M})
    print('q',q,'design order',G['order'],'all generating permutations lift linearly',all(x['matrix'] for x in lifts),'projective identity lifts',len(ker),flush=True)
    if q==3:
        assert G['order']==95040 and all(x['matrix'] for x in lifts)
        print('full monomial linear group order',G['order']*(q-1),flush=True)
    else:
        # Only 720 permutations; count projective linear and Frobenius lifts.
        lin=sem=0
        for p in permutations(range(N)):
            lin+=bool(matrices(F,J,p));sem+=bool(matrices(F,J,p,True))
        assert lin==sem==360 and G['order']==720
        print('linear projective permutations',lin,'Frobenius projective permutations',sem,'linear monomial group',3*lin,'semilinear group',3*(lin+sem),flush=True)
    return dict(design=G,monomial_lifts=lifts)
if __name__=='__main__':
    d={'ternary':run(3,5,11,'euclidean'),'quaternary':run(4,3,5,'hermitian')}
    Path('exceptional_symmetry.json').write_text(json.dumps(d,indent=1)+'\n')
