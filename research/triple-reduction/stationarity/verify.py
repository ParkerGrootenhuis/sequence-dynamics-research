"""Exact periodic-word calculations. No evolution of the original growing seed."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from argparse import ArgumentParser

T = (((0,1),(3,0)), ((0,0),(2,1)),
     ((3,0),(1,0)), ((2,1),(0,1)))

def transduce(w, start):
    s = start
    y = []
    q = 0
    for x in map(int,w):
        q += int(s < 2 and x == 0)
        s, b = T[s][x]
        y.append(str(b))
    return ''.join(y), s, q

def canonical(w):
    """Least period, then lexicographically least cyclic rotation (Booth)."""
    w = w[:(w+w).find(w,1)]
    n = len(w)
    s = w+w
    i,j,k = 0,1,0
    while i<n and j<n and k<n:
        if s[i+k]==s[j+k]:
            k+=1
        else:
            if s[i+k]>s[j+k]:
                i+=k+1
                if i==j: i+=1
            else:
                j+=k+1
                if i==j: j+=1
            k=0
    a=min(i,j)
    return s[a:a+n]

@lru_cache(maxsize=10000)
def kernel(w):
    """Each of the two exact, equally weighted fair-phase output necklaces."""
    z = w*2 if w.count('1')%2 or len(w)%2 else w
    out=[]
    for m in (0,1):
        _,s,_=transduce(z,2*m)
        y,s1,_=transduce(z,s)
        assert s==s1
        out.append(canonical(y))
    return tuple(out)

def p(w):
    return Q(w.count('1'),len(w))

def fair_p(w):
    return sum(map(p,kernel(w)))/2

def blocks(w,k):
    return Counter((w+w)[i:i+k] for i in range(len(w)))

def nonclosure(k):
    N=16
    while (N-4)//6 < 2*k:
        N*=4
    a=(N-4)//6
    assert a%2==0
    B,D='110','10'
    x=B*a+D+B*a+D
    y=B*(a+1)+D+B*(a-1)+D
    assert len(x)==len(y)==N
    assert blocks(x,k)==blocks(y,k)
    u,v=fair_p(x),fair_p(y)
    assert v-u==Q(3,2*N)
    return N,u,v

def edge_examples():
    B,D='010001','0101101010001'
    for w in (B,D):
        y,s,_=transduce(w,1)
        assert w.endswith('001') and y=='001'+w[:-3] and s==1
    w=B+D+D
    assert len(w)==32
    y,s,_=transduce(w,1)
    assert y=='001'+w[:-3] and s==1
    u,v='0110100011010101','1010101011010001'
    for a,b,h in ((u,v,3),(v,u,1)):
        y,s,_=transduce(a,1)
        assert s==1 and y[:h]=='0'*(h-1)+'1'
        assert (y+y)[h:h+len(a)]==b
    print('Edge invariant examples: beta=2/5 and beta=1/2; both dyadic-period signals.')

def exact_iterations(seed,n):
    D={canonical(seed):1}
    for t in range(1,n+1):
        E=defaultdict(int)
        for w,count in D.items():
            for y in kernel(w):
                E[y]+=count
        D=E
        assert sum(D.values())==1<<t
        if t in (1,2,4,8,12,16,17,n):
            avg=sum(p(w)*count for w,count in D.items())/(1<<t)
            print(seed,t,len(D),max(map(len,D)),str(avg),f'{float(avg):.12f}',flush=True)

if __name__=='__main__':
    ap=ArgumentParser()
    ap.add_argument('--depth',type=int,default=17)
    ap.add_argument('--verify-only',action='store_true')
    args=ap.parse_args()
    edge_examples()
    for k in (1,2,5,10,20,50):
        N,u,v=nonclosure(k)
        print('Nonclosure:',k,N,str(u),str(v),str(v-u))
    if not args.verify_only:
        for seed in ('0','01','001','011','00011'):
            exact_iterations(seed,args.depth)
