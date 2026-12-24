"""Norms of all partial sums S_k = E + AE + ... + A^k E, for the existence proof. See ../PROVEN_DIGITS.md, "Short words".

  LADDER_DIR=DIR python3 ladder_sums.py start BASE        S_k for k=0..16 and their limit into DIR/sums (BASE 9: 16 GB on disk, 15 min)
                 python3 ladder_sums.py onto BASE N ROUNDS     norms of everything they feed into words of length N (ROUNDS of balancing, 0 = none)
                 python3 ladder_sums.py near STATE15      how far the 14-place state in DIR is from the 15-place state
Adds its results to DIR/exist.json. Proof: start 9; onto 9 10 8; onto 9 11 1; onto 9 12 0. Written for this repository.
"""
import json,os,sys,time
import numpy as np,scipy.sparse as sp,scipy.linalg as sla
import ladder_laws as LW
KM=16;OUT=os.path.join(LW.DIR,'exist.json');D=os.path.join(LW.DIR,'sums')
def save(**new):
    o=json.load(open(OUT)) if os.path.exists(OUT) else {}
    for k,v in new.items():o[k]=v
    json.dump(o,open(OUT,'w'),indent=1)
def conditions(words,n):
    """S: real differences d obey S d = 0 (first n-1 letters and last n-1 letters have the same law; the total is 0)."""
    nd=np.unique(np.r_[words//3,words%3**(n-1)]);p=np.searchsorted(nd,words//3);q=np.searchsorted(nd,words%3**(n-1));k=len(words);r=np.arange(k);m=len(nd)
    return sp.csr_matrix((np.r_[np.ones(k),-np.ones(k),np.ones(k)],(np.r_[p,q,np.full(k,m)],np.r_[r,r,r])),(m+1,k))
def columns(get,rows,S,w,chunk=1500):
    """Column sums of |X-HS| for the matrix with row chunks get(i,j); H is the weighted least squares choice, or 0 without weights."""
    cs=np.zeros(S.shape[1])
    if w is not None:G=((S.multiply(w))@S.T).toarray();G[np.arange(len(G)),np.arange(len(G))]+=1e-9;cf=sla.cho_factor(G,overwrite_a=True)
    for i in range(0,rows,chunk):
        X=get(i,min(rows,i+chunk))
        if w is not None:X=X-(S.T@sla.cho_solve(cf,S@(X*w).T)).T
        cs+=np.abs(X).sum(0)
    return cs
def start(base):
    from limit_ladder import build,one
    t=time.time();A,E,c_,v_,L,lost,t0,t1=build(base);N=c_+v_;os.makedirs(D,exist_ok=True);R=E.copy();T=E;np.save(D+'/S0.npy',R)
    for k in range(1,KM+1):T=A@T;R+=T;np.save(D+'/S%d.npy'%k,R)
    lim=np.linalg.solve(np.eye(N)-A,E);np.save(D+'/Sinf.npy',lim);P=A.copy();pn=[1.,one(P)]
    while pn[-1]>=.5 and len(pn)<60:P=P@A;pn.append(one(P))
    S=conditions(t1,base+1);w=np.ones(len(t1));res={}
    for k in range(KM+1):
        Z=np.load(D+'/S%d.npy'%k,mmap_mode='r');x=columns(lambda i,j:np.array(Z[i:j]),c_,S,w).max();y=columns(lambda i,j:np.array(Z[c_+i:c_+j]),v_,S,w).max();res[k]=[float(x),float(y)]
    tail=float(columns(lambda i,j:lim[i:j]-Z[i:j],N,S,w).max())
    save(powers=[float(x) for x in pn],short=res,tail=tail);print('partial sums stored, largest',np.max(list(res.values()),0),'tail',tail,round(time.time()-t))
def onto(base,n,rounds):
    from limit_ladder import build,possible,sl
    from ladder_feed import F_sparse
    t=time.time();A,E,c_,v_,L,lost,t0,t1=build(base);del A,E;wl=(sl.digit_words(base)*sl.code(base)).sum(1)
    s1=possible(n+1);sC=np.unique(np.r_[s1//3,s1%3**n]);M,mass,nC,nVn=F_sparse(n,base,sC,t0,wl);X=np.r_[LW.counts(n)[sC],LW.digits(n)[(sl.digit_words(n)*sl.code(n)).sum(1)]];S=conditions(t1,base+1);res={}
    def getter(k,o):
        Z=np.load(D+'/S%s.npy'%k);mr=mass@Z;return lambda i,j:M[o+i:o+j]@Z-np.outer(X[o+i:o+j],mr)
    for name,o,rows in(('counts',0,nC),('digits',nC,nVn)):
        g=getter('inf',o);w=np.ones(len(t1)) if rounds else None;best=(np.inf,w)
        for _ in range(max(1,rounds)):
            cs=columns(g,rows,S,w)
            if cs.max()<best[0]:best=(cs.max(),None if w is None else w.copy())
            if rounds:w=w*(cs/cs.max()+1e-9);w/=w.mean()
        r={'inf':float(best[0])}
        for k in range(KM+1):r[k]=float(columns(getter(k,o),rows,S,best[1]).max())
        res[name]=r;print('onto',n,name,'largest %.4f, limit %.4f'%(max(r.values()),r['inf']),round(time.time()-t),flush=True)
    save(**{'onto%d'%n:res})
def near(other):
    def load(f):
        b=open(f,'rb').read();k=int(np.frombuffer(b,np.int32,1)[0]);return k,np.frombuffer(b,float,3**k,4),np.frombuffer(b,float,3*2**(k-1),4+8*3**k)
    (k,c,v),(K,C,V)=load(os.path.join(LW.DIR,'state')),load(other)
    save(near=dict(counts={m:float(abs(c.reshape(3**m,-1).sum(1)-C.reshape(3**m,-1).sum(1)).sum()) for m in range(9,k)},digits={m:float(abs(v.reshape(3*2**(m-1),-1).sum(1)-V.reshape(3*2**(m-1),-1).sum(1)).sum()) for m in range(9,k+1)}))
if __name__=='__main__':
    a=sys.argv[2:]
    {'start':lambda:start(int(a[0])),'onto':lambda:onto(*map(int,a)),'near':lambda:near(a[0])}[sys.argv[1]]()
