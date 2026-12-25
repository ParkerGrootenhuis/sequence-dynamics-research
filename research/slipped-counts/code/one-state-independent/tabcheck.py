import numpy as np
def load(k):
    f=open(f't{k}.op','rb'); K,nc,nd,nc1=[int(x) for x in np.fromfile(f,'i4',4)]; N=nc+nd
    L=np.fromfile(f,'f8',N*N).reshape(N,N); E=np.fromfile(f,'f8',nc*nc1).reshape(nc,nc1); x=np.fromfile(f,'f8',N); x1=np.fromfile(f,'f8',nc1)
    wc=np.fromfile(f,'i4',nc); wd=np.fromfile(f,'i4',nd); w1=np.fromfile(f,'i4',nc1); return K,nc,nd,nc1,L,E,x,x1,wc,wd,w1
def pairs(k,nd,nc1):
    a=np.fromfile(f't{k}.pair','i4').reshape(4,nd,nc1); return a
if __name__=='__main__':
    for k in (3,4,5,6,7,8):
        K,nc,nd,nc1,L,E,x,x1,wc,wd,w1=load(k); g=L[nc:].sum(0)@x/2; A=pairs(k,nd,nc1)
        r1=np.abs(L@x+np.r_[E@x1,np.zeros(nd)]-2*g*x).sum()
        # independent check of L,E against the pair list: B(C0,V0) from the pairs
        W=np.outer(x[nc:],x1); b=np.zeros(nc+nd); np.add.at(b,A[0].ravel(),W.ravel()); np.add.at(b,nc+A[1].ravel(),W.ravel()); m=A[2]>=0; np.add.at(b,A[2][m],W[m]); np.add.at(b,nc+A[3][m],W[m])
        print(k,'growth',g,'residual of L,E',r1,' pair list reproduces the step to',np.abs(b-g*x).sum())
