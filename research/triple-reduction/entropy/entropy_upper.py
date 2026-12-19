"""Exact upper bound in bits per run. Python 3, NumPy and SciPy.
Interior means a block has enough runs on both sides for a finite number of
backward steps. Each refinement increases the required margin by at most one.
Removing a fixed margin from each end costs only a constant factor in p(k).
No assumption on time averages or independence is used.
"""
import numpy as np
from scipy.sparse import csr_matrix

def step(w,k,d):
    # d is first digit minus one. Ternary digits encode lengths minus one.
    t=0
    carry=0
    for j in range(k):
        x=w%3+1
        digit=1+(k-1-j+d)%2
        t=t+(carry+(x==digit).astype(np.int64))*(3**j)
        carry=x==3-digit
        w=w//3
    return t

def extend(S,k):
    # Both k-1 windows of each candidate must have survived.
    n=3**(k-1)
    out=[]
    for d in (0,1):
        r=(3*S[d][:,None]+np.arange(3)).ravel()
        out.append(r[np.isin(r%n,S[1-d],kind='sort')])
    return out

def tighten(S,k):
    # Every interior window must have at least one possible parent.
    # Test overlap on k-1 letters, including the right neighbour's bit.
    n=3**k
    while True:
        B=[]
        for d in (0,1):
            w,r=S[d],S[1-d]
            base=step(w,k,d)
            keys,idx=np.unique(r//3,return_index=True)
            flags=1+(r%3==(k+d-1)%2).astype(np.uint8)
            mask=np.bitwise_or.reduceat(flags,idx)
            suffix=w%(n//3)
            pos=np.searchsorted(keys,suffix)
            bits=np.where(np.append(keys,-1)[pos]==suffix,np.append(mask,0)[pos],0)
            candidates=np.r_[base[(bits&1)!=0],base[(bits&2)!=0]+1]
            B.append(np.intersect1d(candidates,w))
        if all(len(a)==len(b) for a,b in zip(S,B)):return B
        S=B

def certify(k=18):
    S=[np.arange(3,dtype=np.int64)]*2
    for width in range(2,k+1):
        S=tighten(extend(S,width),width)
        print(width,sum(map(len,S)),flush=True)
    n=3**k
    edges=np.vstack([np.r_[S[0]//3,S[1]//3+n],
                     np.r_[S[0]%(n//3)+n,S[1]%(n//3)]])
    nodes, index=np.unique(edges,return_inverse=True)
    a,b=index.reshape(2,-1)
    A=csr_matrix((np.ones(len(a),dtype=np.int64),(a,b)),shape=(len(nodes),)*2)
    # A^2 switches back to the original parity. Seek a positive vector v
    # with 100 A^2 v <= 392 v. Verify exactly, with bounds against overflow.
    assert (A@np.ones(len(nodes),dtype=np.int64)).max()<=3
    v=np.ones(len(nodes),dtype=np.int64)*10**9
    for i in range(2000):
        assert v.min()>0 and v.max()<10**14
        y=100*(A@(A@v))
        if np.all(y<=392*v):
            print('Verified',len(nodes),'nodes',i,'steps',v.min(),v.max())
            return
        v=10**6+(10*y+3918)//3919
    raise ArithmeticError('No certificate')
if __name__=='__main__':certify()
