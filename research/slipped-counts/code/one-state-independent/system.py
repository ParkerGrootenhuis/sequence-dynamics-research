# Full system for K<=Kmax: every target a_n (n<K), b_n (n<=K) at every K, iterated to the fixed point.
import numpy as np, sys, time, pickle, os
from part3 import T
from multiprocessing import Pool
g0=1.2654103038071
class Tab:
    """tables of one (K, target); f,F1 are kept as functions of the count word so that averages can be re-evaluated"""
    pass
def build(args):
    K,kind,n,mu=args; fn=f'tab_{K}_{kind}{n}_{mu:g}.pkl'
    if os.path.exists(fn): return pickle.load(open(fn,'rb'))
    global CUR
    if 'CUR' not in globals() or CUR.K!=K: CUR=T(K); CUR.split_setup()
    t=CUR; P=t.target(kind,n); M,d,Z=t.choose(P,mu); o=Tab(); o.K,o.kind,o.n,o.mu=K,kind,n,mu; o.d=d; m=t.m2
    f=[];kn=0;F1={};F0={}
    for tt,xs,ys,MM in t.blocks():
        X=[[t.Tcol(Z,MM[a][b]) for b in range(2)] for a in range(2)]; mm=(X[0][0]+X[0][1]+X[1][0]+X[1][1])/4; al=[(X[a][0]+X[a][1])/2-mm for a in range(2)]; be=[(X[0][b]+X[1][b])/2-mm for b in range(2)]; alt=(X[0][0]-X[0][1]-X[1][0]+X[1][1])/4
        def proj(Y): c=(Y*t.w)@t.U; co=c@t.V; return Y-(c@t.U.T)/t.w, sum(co[:,i*m:(i+1)*m] for i in range(4))
        r,g=proj(alt); f.append(np.abs(r).sum(0)); kn=max(kn,np.abs(g-np.median(g,axis=1,keepdims=True)).sum(0).max())
        for a in range(2):
            key=xs[a]*3**(K-2)+tt; r,g=proj(al[a]+mm/2); F1[key]=F1.get(key,0)+r; F0[key]=F0.get(key,0)+g
        for b in range(2):
            key=tt*3+ys[b]; r,g=proj(be[b]+mm/2); F1[key]=F1.get(key,0)+r; F0[key]=F0.get(key,0)+g
    o.f=np.array(f); mean=sum(F1.values())/len(F1); o.F1=np.array([np.abs(v-mean).sum(0) for v in F1.values()]); me0=sum(F0.values())/len(F0); o.kn=kn; o.kk=max(np.abs((v-me0)-np.median(v-me0,axis=1,keepdims=True)).sum(0).max() for v in F0.values())
    zc=np.abs(Z[:,:t.nc]).sum(0); o.zc=zc[t.pre]; o.zcmax=zc.max(); o.zd=np.abs(Z[:,t.nc:]).sum(0).max(); pickle.dump(o,open(fn,'wb')); return o
LP={}
def lpT(K):
    if K not in LP: LP[K]=T(K)
    return LP[K]
def supmax(t,Fs,a):
    """max over rows f of (E_C0 f + sup_C E_C f), pruned with a cheap upper bound"""
    m=len(t.w2); x1=t.x1; ub=[]
    for f in Fs:
        best=1e9
        for pos in range(4):
            F=np.full(m,-1.); np.maximum.at(F,t.npos[pos],f); best=min(best,F@t.C2+a/2*(F.max()-F.min()))
        ub.append(f@x1+min(best,f.max()))
    ub=np.array(ub); top=0
    for i in np.argsort(-ub):
        if ub[i]<=top: break
        top=max(top,Fs[i]@x1+t.sup(Fs[i],a))
    return top
def evaluate(args):
    o,a2=args; t=lpT(o.K); a2=min(a2,1.999); o2=dict(K=o.K,kind=o.kind,n=o.n,mu=o.mu,lin=t.two(o.d,a2),dmax=o.d.max(),nn=supmax(t,o.f,a2),nk=supmax(t,o.F1,a2),kn=o.kn,kk=o.kk,zavg=t.two(o.zc,a2),zcmax=o.zcmax,zd=o.zd,nnmax=o.f.max(),nkmax=o.F1.max(),a2=a2); return o2
def bound(r,a,b,dl,mg):
    K=r['K']; aK2,aK1,aK,bK,bK1=a[K-2],a[K+1],a[K],b[K],b[K-1]; lin=min(r['lin'],r['dmax']*aK1); nn=min(r['nn'],r['nnmax']*aK1); nk=min(r['nk'],r['nkmax']*aK1); z=min(r['zavg'],r['zcmax']*aK)
    self_=mg*(nn+r['kn']*aK2+dl*r['zd']/g0); rhs=mg*(lin+nk*bK1+r['kk']*aK2*bK1+dl*z/g0)+1e-9
    return (rhs/(1-self_) if self_<1 else 2) if (r['kind']=='b' and r['n']==K) else rhs+self_*bK
if __name__=='__main__':
    Kmax=int(sys.argv[1]); mg=float(sys.argv[2]) if len(sys.argv)>2 else 1.; rounds=int(sys.argv[3]) if len(sys.argv)>3 else 8
    a={n:2. for n in range(1,40)}; b={n:2. for n in range(1,40)}; a.update({1:.0112,2:.0464}); b.update({1:.0042,2:.0083,3:.0181}); dl=.00101
    jobs=[(K,kd,n,mu) for K in range(4,Kmax+1) for kd in 'ab' for n in range(1,K+(kd=='b')) for mu in ((1e-2,1e-3) if K<7 else (1e-3,))]
    with Pool(2) as pool:
        t0=time.time(); tabs=pool.map(build,jobs,chunksize=4); print('tables built',len(tabs),f'{time.time()-t0:.0f}s',flush=True)
        for rd in range(rounds):
            ev=pool.map(evaluate,[(o,a[o.K-2]) for o in tabs],chunksize=2); old=(dict(a),dict(b))
            for it in range(200):
                p=(dict(a),dict(b),dl)
                for r in ev:
                    v=bound(r,a,b,dl,mg)
                    if r['kind']=='a': a[r['n']]=min(a[r['n']],v)
                    else: b[r['n']]=min(b[r['n']],v)
                for n in range(30,1,-1): a[n-1]=min(a[n-1],a[n]); b[n-1]=min(b[n-1],b[n])
                dl=min(dl,.162*a[1]+.42*b[1]+a[1]*b[1])
                if (a,b,dl)==p: break
            print(f'round {rd+1} ({time.time()-t0:.0f}s)  dlam {dl:.2e}  a:',' '.join(f'{n}:{a[n]:.5f}' for n in range(1,Kmax+1)),'  b:',' '.join(f'{n}:{b[n]:.5f}' for n in range(1,Kmax+1)),flush=True)
            if all(abs(old[0][n]-a[n])<1e-7 and abs(old[1][n]-b[n])<1e-7 for n in a): break
