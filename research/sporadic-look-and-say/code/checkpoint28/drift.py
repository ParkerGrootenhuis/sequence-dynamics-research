"""Search connected supports. All transformations use exact integers."""
from itertools import combinations
from math import gcd

def det(A):
    if not A:return 1
    return sum((-1)**i*x*det([r[:i]+r[i+1:] for r in A[1:]]) for i,x in enumerate(A[0]) if x)

def supports(n):
    for k in range(1,n+1):
        for s in combinations(range(n),k):
            if any(max(0,j-3) not in s for j in s[1:]):continue
            A=[[2 if i==j else -int(min(i,j)==max(0,max(i,j)-3)) for j in s] for i in s]
            if not det(A):yield s,A

def words(A,length):
    def walk(w,left):
        if len(left)>length-len(w):return
        if len(w)==length:
            yield w
            return
        for i in range(len(A)):
            for j in reversed(w):
                if A[i][j]<0:break
                if i<=j:break
            else:
                yield from walk(w+(i,),left-{i})
                continue
            if A[i][j]<0:yield from walk(w+(i,),left-{i})
    yield from walk((),set(range(len(A))))

def drift(A,w):
    n=len(A)
    I=[[int(i==j) for i in range(n)] for j in range(n)]
    B=I[:]
    k=0
    while True:
        k+=1
        for i in reversed(w):
            B[i]=[sum(col[j] for j,a in enumerate(A[i]) if a<0)-col[i] for col in zip(*B)]
        dif=[[a-b for a,b in zip(row,base)] for row,base in zip(B,I)]
        if all(2*dif[i][j]==sum(dif[t][j] for t,a in enumerate(A[i]) if a<0) for i in range(n) for j in range(n)):
            return k,gcd(*(x for row in dif for x in row)),tuple(dif[-1])

def candidates(n):
    cases=list(supports(n))
    for length in range(1,n+1):
        for s,A in cases:
            for w in words(A,length):
                k,g,f=drift(A,w)
                if g>1:yield tuple(s[i] for i in w),k

def build():
    n=12
    w,k=next(candidates(n))
    extra=tuple((-1)**t*x for t,x in enumerate(w*k) if x)
    return n-1,[((i,-j) if i else (-j,))*(2+(i==max(0,j-3))) for j in range(1,n) for i in range(j)]+[extra],None

result=build()
