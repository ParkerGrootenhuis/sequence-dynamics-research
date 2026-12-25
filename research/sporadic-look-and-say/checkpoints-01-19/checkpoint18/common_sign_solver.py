"""One degree-increasing Boolean sign-equation solver for the two repairs."""
import sys,json
from pathlib import Path
from itertools import combinations,count
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'checkpoint18'))
from puncture_exchange import grow,kernel,xor_span

def solve(n,labels,values,nonzero,max_degree=None):
    """No constant term. Find the first degree with a solution (nonzero if required).
    The degree iteration is bounded by n, the degree of all Boolean functions."""
    cols=[]
    for degree in range(1,(n if max_degree is None else max_degree)+1):
        cols+=list(combinations(range(n),degree))
        masks=[sum(1<<i for i in I) for I in cols];r=len(masks);p={}
        feasible=True
        for x,y in zip(labels,values):
            row=sum(1<<i for i,m in enumerate(masks) if x&m==m)
            rhs=y
            while row:
                j=row.bit_length()-1
                if j not in p:p[j]=(row,rhs);break
                t,u=p[j];row^=t;rhs^=u
            if row==0 and rhs:feasible=False;break
        print('degree',degree,'variables',r,'rank',len(p),'feasible',feasible,'nullity',r-len(p),flush=True)
        if not feasible:continue
        free=[i for i in range(r) if i not in p]
        if nonzero and not free and not any(values):continue
        def lift(f,hom):
            z=f
            for i,(v,b) in sorted(p.items()):
                if ((v&z).bit_count()%2) != (0 if hom else b):z|=1<<i
            return z
        particular=lift(0,False);basis=[lift(1<<i,True) for i in free]
        for x,y in zip(labels,values):
            row=sum(1<<i for i,m in enumerate(masks) if x&m==m)
            assert (row&particular).bit_count()%2==y and all((row&b).bit_count()%2==0 for b in basis)
        return degree,cols,particular,basis
    return None
def code():
    for n,d in [(7,3),(15,3),(23,7)]:
        print('code',n,d,flush=True)
        cols,_=grow(d,n,cap=float('inf'));B,r=kernel(cols);C=xor_span(B)
        xs=[i for i,v in enumerate(C) if v.bit_count()==d]
        D,I,P,K=solve(len(B),xs,[1]*len(xs),False)
        assert D==1 and not K and all((i&P).bit_count()%2==v.bit_count()%2 for i,v in enumerate(C))
        print('unique tag',hex(P),flush=True)

def lattice():
    # Recheck independent 299-row certificates; norm form is a solution on
    # all shortest lines since their physical squared norm is exactly four.
    for suff in ('','_greedy'):
        print('lattice',suff or 'cyclic',flush=True)
        data=json.loads((ROOT/'checkpoint14'/('square_witness'+suff+'.json')).read_text())
        xs=[int(x,16) for x in data['independent_shell_labels']]
        D,I,P,K=solve(24,xs,[0]*len(xs),True)
        assert D==2 and P==0 and K==[int(data['kernel'][0],16)]
        print('unique nonzero sign law',hex(K[0]),flush=True)
if __name__=='__main__':code();lattice()
