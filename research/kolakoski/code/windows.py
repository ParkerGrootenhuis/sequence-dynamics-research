"""Search using HiGHS. All saved claims are checked separately by certify.py."""
import numpy as np
import scipy.sparse as sp
from scipy.optimize import linprog
from certify import graph, test, maxima
import json
def run(n):
    dest,rows=graph(n)
    N=2**n
    src=np.arange(2*N)//2
    flow=sp.coo_matrix((np.repeat([1,-1],2*N),(np.r_[src,dest],np.tile(np.arange(2*N),2))),shape=(N,2*N)).tocsr()
    eq=sp.vstack([flow[:-1],np.ones((1,2*N))]).tocsr()
    eq=sp.hstack([eq,sp.csr_matrix((N,1))])
    b=maxima()
    for mode in (0,1):
        hi=1000
        for width in (2,3,4,6,8,10,12):
            if width>n:break
            lo=0
            def solve(c):
                v=[];sc=[]
                for i in range(n-width+1,n+1):
                    d,l=rows[i];x=b[i if mode else n]
                    scale=1000*x.numerator*1.5**i
                    v.append((c*x.numerator*np.array(l)-1000*x.denominator*np.array(d))/scale)
                    sc.append(scale)
                res=linprog(np.r_[np.zeros(2*N),-1],sp.csr_matrix(np.c_[np.array(v),np.ones(width)]),np.zeros(width),eq,np.r_[np.zeros(N-1),1],bounds=[(0,None)]*(2*N)+[(None,None)],method='highs-ds')
                assert res.success
                if res.fun>0:
                    return {'dual':np.rint(-res.ineqlin.marginals/np.array(sc)*1e16).astype(int).tolist()}
                edge={j:round(float(y)*10**13) for j,y in enumerate(res.x[:-1]) if y>1e-10}
                cyc=[]
                while edge:
                    seq=[];vis={};u=next(iter(edge))//2
                    while u not in vis:
                        j=2*u+(2*u not in edge)
                        if j not in edge:break
                        vis[u]=len(seq);seq.append(j);u=dest[j]
                    if u in vis:
                        s=seq[vis[u]:];z=min(edge[e] for e in s)
                        cyc.append([z,u,''.join(str(e%2+1) for e in s)])
                        for e in s:
                            edge[e]-=z
                            if not edge[e]:del edge[e]
                    else:del edge[seq[-1]]
                return {'cycles':cyc}
            while hi-lo>1:
                m=(lo+hi)//2
                if 'dual' in solve(m):hi=m
                else:lo=m
            record=[n,mode,width,lo,solve(lo),solve(hi)]
            test(record)
            print(json.dumps(record),flush=True)
if __name__=='__main__':run(12)
