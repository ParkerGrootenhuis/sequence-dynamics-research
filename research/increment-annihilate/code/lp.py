import numpy as np, sys
from scipy.optimize import linprog
def load(f):
    rows=[l.split() for l in open(f)]
    return [(int(r[0]),r[2]) for r in rows]
def feats(s):
    v=np.zeros(100)
    a=np.frombuffer(s.encode(),dtype=np.uint8)-48
    np.add.at(v,a[:-1]*10+a[1:],1)
    return v
def build(data,thr,k=1):
    X=[];Ls=[]
    for i in range(len(data)-k):
        (n0,s0),(n1,s1)=data[i],data[i+k]
        if len(s0)>=thr:
            X.append(feats(s1)-feats(s0)); Ls.append(len(s0))
    return np.array(X),np.array(Ls)
tr=load('train.txt'); te=load('test.txt')
for thr in (420,440,460):
    for k in (1,10):   # k=1 -> F^90, k=10 -> F^900
        X,_=build(tr,thr,k)
        # variables c (100) and margin t ; maximize t s.t. X c + t <= 0 ; 0.1<=c<=10 ; t<=1
        A=np.hstack([X,np.ones((len(X),1))]); b=np.zeros(len(X))
        bounds=[(0.1,10)]*100+[(None,1)]
        res=linprog(np.r_[np.zeros(100),-1],A_ub=A,b_ub=b,bounds=bounds,method='highs')
        if res.status!=0: print(thr,k,'LP failed',res.message); continue
        c=res.x[:100]; t=res.x[100]
        Xt,_=build(te,thr,k)
        viol=(Xt@c>0).mean() if len(Xt) else float('nan')
        # compare: pure length potential
        violL=(Xt.sum(1)>=0).mean()
        print(f"F^{90*k} thr={thr}: train n={len(X)} best margin t={t:.3f}; test n={len(Xt)} violation rate {viol:.3f} (plain length: {violL:.3f})")
print("--- triples (1000 features) ---")
def feats3(s):
    v=np.zeros(1000); a=np.frombuffer(s.encode(),dtype=np.uint8).astype(int)-48
    np.add.at(v,a[:-2]*100+a[1:-1]*10+a[2:],1); return v
def build3(data,thr,k):
    X=[]
    for i in range(len(data)-k):
        (n0,s0),(n1,s1)=data[i],data[i+k]
        if len(s0)>=thr: X.append(feats3(s1)-feats3(s0))
    return np.array(X)
for thr,k in ((420,10),(440,10),(420,100)):
    X=build3(tr,thr,k)
    A=np.hstack([X,np.ones((len(X),1))])
    res=linprog(np.r_[np.zeros(1000),-1],A_ub=A,b_ub=np.zeros(len(X)),bounds=[(0.1,10)]*1000+[(None,1)],method='highs')
    c=res.x[:1000]; t=res.x[1000]; Xt=build3(te,thr,k)
    print(f"F^{90*k} thr={thr}: train n={len(X)} margin {t:.3f}; test violation {(Xt@c>0).mean():.3f}")
