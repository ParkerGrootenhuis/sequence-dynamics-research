"""What short words feed into long ones, with the short ones eliminated exactly. See ../LADDER.md, part "Rungs 10 to 13".

  LADDER_DIR=DIR python3 ladder_feed.py ROUNDS BASE n [n ...]     proof: 8 9 10 , then 1 9 11 12 13 (an hour in all, 5 GB)
Writes DIR/feedBASE_ROUNDS.json. Everything that reaches words of length n from words of length <= BASE, as an operator on
differences of words of BASE+1 counts, and the largest column after a balance correction. Written for this repository.
"""
import os,sys,time
from limit_ladder import *
import scipy.sparse as sp,scipy.linalg as sla
def F_sparse(n,base,sC,sl_,wl):
    # brute force over count words of length base+1 (possible) and digit words of length base+1: enough to see every event that needs <= base places of one row,
    # because such an event needs at most base+1 places of the other
    m=base+1;L=LW.GROWTH;Cp=LW.counts(m);W=sl.digit_words(m);wk=(W*sl.code(m)).sum(1);Vp=LW.digits(m)[wk];nV=len(W)
    s1=possible(m);c=s1[:,None]//sl.code(m)%3;vl=np.searchsorted(wl,wk//3);cl=np.searchsorted(sl_,s1//3);cs_=np.searchsorted(sl_,s1%3**(m-1));nCl=len(sl_)
    repc=np.zeros(len(s1),bool);repc[np.unique(cl,return_index=True)[1]]=True;reps=np.zeros(len(s1),bool);reps[np.unique(cs_,return_index=True)[1]]=True;repv=np.zeros(nV,bool);repv[np.unique(vl,return_index=True)[1]]=True
    nC=len(sC);wn=(sl.digit_words(n)*sl.code(n)).sum(1);nVn=len(wn);shape=(nC+nVn,nCl+len(wl));M=sp.csr_matrix(shape);mass=np.zeros(nCl+len(wl))
    pn=sl.code(n)
    for a0 in range(0,len(c),max(1,400000//nV)):
        part=c[a0:a0+max(1,400000//nV)];cc=np.repeat(part,nV,0);vv=np.tile(W,(len(part),1));N=len(cc);r=np.arange(N);ci0=a0+r//nV;vi0=r%nV;D=[];I=[];J=[]
        for ins in(0,1):
            size=np.zeros(N,int);kc=np.zeros(N,np.int64);kd=np.zeros(N,np.int64);nc_=np.zeros(N,int);ng=np.zeros(N,int);nd=np.zeros(N,int);ok=np.ones(N,bool)
            for j in range(m):
                if not(ins and j==0):
                    if j+1==m:
                        q=size<n;kd[q]+=vv[q,j]*pn[size[q]];size+=q;h=q&(size==n);ng[h]=j;nd[h]=99;nc_[h]=99
                    if j+1<m:                       # the run of v_j needs c_j and c_(j+1)
                        x=(cc[:,j]==vv[:,j]).astype(int)+(cc[:,j+1]==vv[:,j]);q=size<n
                        kc[q]+=x[q]*pn[size[q]];kd[q]+=vv[q,j]*pn[size[q]];size+=q;h=q&(size==n);nc_[h]=j+2-ins;ng[h]=j;nd[h]=j+1
                if j+1<m:
                    e=(cc[:,j+1]!=vv[:,j])&(cc[:,j+1]!=vv[:,j+1])
                    if ins and j==0:ok=e.copy()
                    q=e&(size<n);kd[q]+=cc[q,j+1]*pn[size[q]];size+=q;h=q&(size==n);nc_[h]=j+2-ins;ng[h]=j+1;nd[h]=j+2
            done=ok&(size==n)
            a=np.searchsorted(sC,kc).clip(max=nC-1);good=done&(sC[a]==kc);b=nC+np.searchsorted(wn,kd).clip(max=nVn-1)
            # exact places used: counts c_ins..; digits out never use the outer two counts. Differences are stationary, so a word may be read at any place.
            use,rp=(cs_,reps) if ins else (cl,repc)
            q=good&(nc_<=base)&rp[ci0];D.append(Vp[vi0[q]]/L);I.append(a[q]);J.append(use[ci0[q]])
            q=done&(ng<=base)&reps[ci0];D.append(Vp[vi0[q]]/L);I.append(b[q]);J.append(cs_[ci0[q]])
            for t,g in((a,good),(b,done)):
                q=g&(nd<=base)&repv[vi0];D.append(Cp[s1][ci0[q]]/L);I.append(t[q]);J.append(nCl+vl[vi0[q]])
            q=ok&repc[ci0];mass+=np.bincount(cl[ci0[q]],Vp[vi0[q]]/L,len(mass));q=ok&repv[vi0];mass+=np.bincount(nCl+vl[vi0[q]],Cp[s1][ci0[q]]/L,len(mass))
        M=M+sp.csr_matrix((np.concatenate(D),(np.concatenate(I),np.concatenate(J))),shape)
    return M,mass,nC,nVn
def bal_rows(get,rows,words,n,ITER,chunk=1500):
    """max column l1 norm of a matrix given by row chunks get(i,j), after the best balance correction found"""
    nd=np.unique(np.r_[words//3,words%3**(n-1)]);p=np.searchsorted(nd,words//3);q=np.searchsorted(nd,words%3**(n-1));k1=len(words);r=np.arange(k1);m=len(nd)
    S=sp.csr_matrix((np.r_[np.ones(k1),-np.ones(k1),np.ones(k1)],(np.r_[p,q,np.full(k1,m)],np.r_[r,r,r])),(m+1,k1));w=np.ones(k1);best=1e9;raw=np.zeros(k1);hist=[]
    for it in range(ITER):
        G=((S.multiply(w))@S.T).toarray();G[np.arange(m+1),np.arange(m+1)]+=1e-9;cf=sla.cho_factor(G,overwrite_a=True);cs=np.zeros(k1)
        for i in range(0,rows,chunk):
            X=get(i,min(rows,i+chunk));
            if it==0:raw+=np.abs(X).sum(0)
            H=sla.cho_solve(cf,S@(X*w).T).T;cs+=np.abs(X-(S.T@H.T).T).sum(0)
        best=min(best,cs.max());hist.append(round(cs.max(),3));w*=cs/cs.max()+1e-9;w/=w.mean()
    return raw.max(),best,hist
if __name__=='__main__':
    import json
    ITER=int(sys.argv[1]);base=int(sys.argv[2]);t=time.time()
    A,E,c_,v_,L,lost,t0,t1=build(base);N=c_+v_;nA,nE=one(A),one(E)
    A*=-1;A[np.arange(N),np.arange(N)]+=1                       # M = 1 - A
    Q=np.linalg.inv(A);nQ=one(Q);F=Q@A;F[np.arange(N),np.arange(N)]-=1;eps=one(F)+gam(N+2)*nQ*(1+nA)*1.01;del F
    R=Q@E;Res=A@R;Res-=E;res=one(Res)+gam(N+2)*(1+nA)*one(R)*1.01;inv=nQ*1.0001/(1-eps);nR=one(R);del Res,A,Q,E
    out=dict(base=base,inv=inv,res=res,eps=eps,nA=nA,nE=nE,nR=nR,rung_counts=float(np.abs(R[:c_]).sum(0).max()),rung_digits=float(np.abs(R[c_:]).sum(0).max()),lost=float(lost),feed={})
    print({k:v for k,v in out.items()},round(time.time()-t),flush=True);wl=(sl.digit_words(base)*sl.code(base)).sum(1)
    # lengths below the base: |difference at length m| in units of the difference of base+1 counts
    for m in range(3,base+1):
        ix=np.unique(t0//3**(base-m),return_inverse=True)[1];iv=np.unique(wl//3**(base-m),return_inverse=True)[1]
        Pc=sp.csr_matrix((np.ones(c_),(ix,np.arange(c_))))@R[:c_];Pv=sp.csr_matrix((np.ones(v_),(iv,np.arange(v_))))@R[c_:]
        x=bal_rows(lambda i,j:Pc[i:j],Pc.shape[0],t1,base+1,4)[1];y=bal_rows(lambda i,j:Pv[i:j],Pv.shape[0],t1,base+1,4)[1];out.setdefault('short',{})[m]=(x,y)
    print('shorter lengths',{m:(round(x,3),round(y,3)) for m,(x,y) in out['short'].items()},round(time.time()-t),flush=True)
    for n in map(int,sys.argv[3:]):
        s1=possible(n+1);sC=np.unique(np.r_[s1//3,s1%3**n]);M,mass,nC,nVn=F_sparse(n,base,sC,t0,wl)
        X=np.r_[LW.counts(n)[sC],LW.digits(n)[(sl.digit_words(n)*sl.code(n)).sum(1)]];mr=mass@R
        g=lambda i,j:M[i:j]@R-np.outer(X[i:j],mr);o=lambda i,j:M[nC+i:nC+j]@R-np.outer(X[nC+i:nC+j],mr)
        fc,fv=float(np.asarray(M[:nC].sum(0)).max()+abs(mass).max()*1.001),float(np.asarray(M[nC:].sum(0)).max()+abs(mass).max()*1.001)
        x=bal_rows(g,nC,t1,base+1,ITER);y=bal_rows(o,nVn,t1,base+1,ITER);out['feed'][n]=dict(counts=x[1],digits=y[1],raw=(x[0],y[0]),normC=fc,normV=fv)
        print('base',base,'onto',n,out['feed'][n],round(time.time()-t),flush=True);json.dump(out,open(os.path.join(LW.DIR,'feed%d_%d.json'%(base,ITER)),'w'))
