import numpy as np
from itertools import combinations
from collections import Counter
import drift, json
from pathlib import Path
D=Path(__file__).resolve().parent
def matrix(s):
    return np.array([[2 if i==j else -int(max(i,j)-min(i,j)==3 or i*j==0 and max(i,j)<=3) for i in s] for j in s],dtype=np.int64)
def ranktest():
    from fractions import Fraction
    for k in range(1,10):
        for s in combinations(range(12),k):
            a=matrix(s)
            seen={0}
            for _ in range(k):
                seen.update(j for j in range(k) if any(a[i,j]<0 for i in tuple(seen)))
            if len(seen)!=k:continue
            b=[list(map(Fraction,row)) for row in a.tolist()]
            for i in range(k):
                p=next((r for r in range(i,k) if b[r][i]),None)
                if p is None:
                    yield s
                    break
                b[i],b[p]=b[p],b[i]
                for r in range(i+1,k):
                    m=b[r][i]/b[i][i]
                    b[r]=[x-m*y for x,y in zip(b[r],b[i])]
def solve(A,w):
    n=len(A)
    I=np.eye(n,dtype=np.int64)
    M=I.copy()
    for i in w:M-=M[:,[i]]*A[i]
    # Object arithmetic for powers makes any overflow impossible.
    X=I.astype(object)
    for k in range(1,61):
        X=X@M
        H=X-I
        if not np.any(A@H):
            from math import gcd
            return k,gcd(*H.flat),tuple(H[-1])
    raise ValueError('bound exceeded')
def orbit(f):
    C=matrix(range(7))[:-1,:-1]
    todo=[f];seen={f}
    while todo:
        x=todo.pop()
        for i in range(6):
            y=tuple(int(a-x[i]*b) for a,b in zip(x,C[i]))
            if y not in seen:seen.add(y);todo.append(y)
    return seen
def signature(s,w):
    k,g,f=solve(matrix(s),w)
    return k,g,f
if __name__=='__main__':
    S=list(ranktest())
    assert S==[s for s,A in drift.supports(12)]
    f0=signature(S[0],(0,1,4,0,2,5,0,3,6))[2]
    target=orbit(f0[:-1])
    assert len(target)==216
    target|={tuple(-x for x in t) for t in target}
    stats={};winners=[]
    for s in S:
        A=matrix(s)
        for length in range(len(s),10):
            results=Counter()
            for w in drift.words(A.tolist(),length):
                k,g,f=solve(A,w)
                results[k,g]+=1
                if g>1:
                    assert s==S[0] and f[:-1] in target and k==10 and length==9
                    winners.append(w)
            stats[str((s,length))]={str(key):value for key,value in sorted(results.items())}
            print(s,length,stats[str((s,length))])
    assert next(drift.candidates(12))==(winners[0],10)
    assert len(winners)==384
    print('first',winners[0],'all',len(winners),'same orbit up to sign as spider')
    (D/'search.json').write_text(json.dumps(dict(census=stats,winners=winners),indent=1)+'\n')
