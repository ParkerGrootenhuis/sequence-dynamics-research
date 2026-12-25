"""Exact finite witness search for projective minimum-rank tie independence.
No existing exceptional code tables. Uses the full kernel to determine
minimum support signatures, then directly verifies projective maps.
"""
from field_greedy import Field,grow
from itertools import product
from collections import defaultdict,Counter
from pathlib import Path
import json

def norm(F,x):
    return F.scale(F.inv[next(y for y in reversed(x) if y)],x)
def apply(F,M,x):
    v=(0,)*len(x)
    for a,m in zip(x,M):v=F.vsum(v,F.scale(a,m))
    return v

def options(F,H):
    r=len(H[0]) if H else 0;S=[{(0,)*r} for _ in range(options.d-1)]
    for h in H:
        for j in range(len(S)-1,0,-1):
            for a in range(1,F.q):S[j].update(F.vsum(x,F.scale(a,h)) for x in S[j-1])
    A=[F.digits(i,r) for i in range(1,F.q**r) if F.normal(F.digits(i,r)) and F.digits(i,r) not in S[-1]]
    return A or [(0,)*r+(1,)]

class Supports:
    def __init__(self,F,H):
        B,_=F.kernel(H)
        S=F.span(B);d=min(sum(x!=0 for x in w) for w in S if any(w))
        T=sorted({sum(1<<i for i,x in enumerate(w) if x) for w in S if sum(x!=0 for x in w)==d})
        self.inc=[sum((t>>i&1)<<j for j,t in enumerate(T)) for i in range(len(H))]
        self.all=(1<<len(T))-1

def findmap(F,A,B):
    n=len(A);r=len(A[0])
    X,Y=Supports(F,A),Supports(F,B)
    basis=[A.index(tuple(int(i==j) for i in range(r))) for j in range(r)]
    def verify(p):
        images=[B[p[i]] for i in basis]
        if F.rank(images)!=r:return None
        for scalars in product(range(1,F.q),repeat=r-1):
            M=[images[0]]+[F.scale(a,x) for a,x in zip(scalars,images[1:])]
            if all(norm(F,apply(F,M,a))==B[p[i]] for i,a in enumerate(A)):return M
        return None
    def split(groups,i,j):
        ans=[]
        for a,b in groups:
            c=a&X.inc[i];d=b&Y.inc[j]
            if c.bit_count()!=d.bit_count():return None
            if c:ans.append((c,d))
            if a^c:ans.append((a^c,b^d))
        return ans
    def rec(groups,pairs):
        aa=defaultdict(list);bb=defaultdict(list);U={i for i,j in pairs};V={j for i,j in pairs}
        for i in range(n):
            if i not in U:aa[tuple((a&X.inc[i]).bit_count() for a,b in groups)].append(i)
            if i not in V:bb[tuple((b&Y.inc[i]).bit_count() for a,b in groups)].append(i)
        if aa.keys()!=bb.keys() or any(len(v)!=len(bb[s]) for s,v in aa.items()):return None
        if not aa:
            p=[0]*n
            for i,j in pairs:p[i]=j
            M=verify(p)
            return (p,M) if M else None
        s=min(aa,key=lambda s:(len(aa[s]),aa[s][0]));i=aa[s][0]
        for j in bb[s]:
            g=split(groups,i,j)
            if g is not None:
                w=rec(g,pairs+[(i,j)])
                if w:return w
    groups=split([(X.all,Y.all)],n-1,n-1)
    return rec(groups,[(n-1,n-1)]) if groups is not None else None

def main():
    out={}
    for q,n,d in [(3,11,5),(4,5,3)]:
        F=Field(q);H,rows=grow(q,d,n)
        options.d=d;prefix=[];witness=0;cert=[]
        for i,row in enumerate(rows):
            r=len(prefix[0]) if prefix else 0
            opts=options(F,prefix)
            h=F.digits(row['h'],row['r'])
            assert opts[0]==h and len(opts)==row['choices']
            if len(opts)>1:
                A=prefix+[h];checks=[]
                for g in opts:
                    B=prefix+[g];ans=findmap(F,A,B)
                    assert ans is not None,(q,i+1,h,g)
                    p,M=ans;assert sorted(p)==list(range(i+1)) and p[-1]==i and F.rank(M)==r
                    assert all(norm(F,apply(F,M,a))==B[p[j]] for j,a in enumerate(A))
                    checks.append(dict(choice=g,perm=p,matrix_columns=M))
                witness+=len(opts);cert.append(dict(step=i+1,old=prefix[:],canonical=h,checks=checks))
            if row['r']>r:prefix=[a+(0,) for a in prefix]
            prefix.append(h)
            print('q',q,'step',i+1,'choices',len(opts),'equivalent',flush=True)
        assert prefix==H
        print('q',q,'all witnesses',witness,flush=True)
        out[str(q)]={'d':d,'n':n,'steps':cert,'canonical':H,'witnesses':witness}
    Path('projective_certificate.json').write_text(json.dumps(out,indent=1)+'\n')
if __name__=='__main__':main()
