"""Every steady state of the limit rule grows by a factor between 1.2644 and 1.2662. Proof by boxes; see ../TRAPPED.md.

  python3 limit_trap.py          coarse boxes: growth between 1.2630 and 1.2670 (seconds)
  python3 limit_trap.py fine     fine boxes:   growth between 1.2644 and 1.2662 (about a minute)

Floating point is used only to guess (an approximate inverse, linear-programming multipliers). Every exclusion is then
confirmed in ball arithmetic (python-flint), so rounding errors are included. Written for this repository.
"""
import sys,time
from multiprocessing import Pool
import numpy as np,slip_limit as sl
from flint import arb,arb_mat,ctx,fmpq
from scipy.optimize import linprog
ctx.prec=80
Z=arb(0)
def hull(a,b):return arb(a).union(arb(b))
def ball(lo,hi):return arb((lo+hi)/2,(hi-lo)/2).union(arb(lo)).union(arb(hi))
# ---- combinatorics (exact integers)
W3=[tuple(map(int,w)) for w in sl.digit_words(3)];W2=[tuple(map(int,w)) for w in sl.digit_words(2)]
c4=np.arange(81)[:,None]//sl.code(4)%3;ci,vi,a,b=sl.transitions(c4,3)
G=np.zeros((27,81,12),int);np.add.at(G,(a,ci,vi),1)
k=(c4[ci][:,0]==0)&(c4[ci][:,3]==0);TV=np.zeros((12,12,9),int);np.add.at(TV,(b[k],vi[k],c4[ci][k][:,1]*3+c4[ci][k][:,2]),1)
# the new digit words must not depend on the two outer counts: verify, since TV uses only one choice of them
for o1 in range(3):
    for o2 in range(3):
        kk=(c4[ci][:,0]==o1)&(c4[ci][:,3]==o2);T=np.zeros((12,12,9),int);np.add.at(T,(b[kk],vi[kk],c4[ci][kk][:,1]*3+c4[ci][kk][:,2]),1);assert (T==TV).all()
c3=np.arange(27)[:,None]//sl.code(3)%3;c2i,v2i,a2,b2=sl.transitions(c3,2);G2=np.zeros((9,27,6),int);np.add.at(G2,(a2,c2i,v2i),1)
Gl=[(int(x),int(y),int(z),int(G[x,y,z])) for x,y,z in zip(*np.nonzero(G))]
Tl=[(int(x),int(y),int(z),int(TV[x,y,z])) for x,y,z in zip(*np.nonzero(TV))]
G2l=[(int(x),int(y),int(z),int(G2[x,y,z])) for x,y,z in zip(*np.nonzero(G2))]
pre2=[W2.index(w[:2]) for w in W3];marg=np.array([[float(pre2[j]==i) for j in range(12)] for i in range(6)])
m1=np.zeros((27,81));m1[np.arange(81)//3,np.arange(81)]=1;m2=np.zeros((27,81));m2[np.arange(81)%27,np.arange(81)]=1
m2c=np.zeros((9,81));m2c[np.arange(81)//9,np.arange(81)]=1;m1c=np.zeros((3,81));m1c[np.arange(81)//27,np.arange(81)]=1
lo=lambda x:float(x.lower())-1e-15*(1+abs(float(x.lower())));hi=lambda x:float(x.upper())+1e-15*(1+abs(float(x.upper())))
def pos(x):  # intersect a ball with x >= 0 ; None if empty
    if x<0:return None
    return x if x>=0 else hull(0,x.upper()) if not x.lower()>=0 else x
def shares(S,e):
    """S share of 3, e = growth-1 > 0. Returns p,q,x,y as balls or None if impossible. Works for e -> 0 if p stay away from 0."""
    L=1+e;p=[2-2/L+S,2/L-1-2*S,S]
    if any(t<0 for t in p):return None
    return L,p
def curveval(S,e):
    """F by a second-order Taylor form around the centre (tighter than plain evaluation)."""
    def F(s,l):return l**3*(l-1)**2+8*l*l*s**3+20*l*l*s*s+8*l*l*s-24*l*s*s-24*l*s+16*s
    L=1+e;s,l=arb(S.mid()),arb(L.mid())
    ds=24*L*L*S*S+40*L*L*S+8*L*L-48*L*S-24*L+16;dl=5*L**4-8*L**3+3*L*L+16*L*S**3+40*L*S*S+16*L*S-24*S*S-24*S
    return F(s,l)+ds*(S-s)+dl*(L-l)
def clampq(p,e):  # q=p/(e+2p), increasing in p, decreasing in e, for p>=0,e>0
    plo,phi=max(p.lower(),Z),p.upper();el,eh=e.lower(),e.upper()
    a=(plo/(eh+2*plo)).lower() if plo>0 else Z
    return hull(a,(phi/(el+2*phi)).upper())
def pre(S,e):
    if not curveval(S,e).overlaps(Z):return None
    r=shares(S,e)
    if r is None:return None
    L,p=r;q=[clampq(t,e) for t in p]
    if any(t>fmpq(1,2) for t in q) or not (q[0]+q[1]+q[2]).overlaps(arb(1)):return None
    x=(L*S*(1-2*q[1])+e*q[1])/(q[0]+e*q[1]);y=e*(x-1)+2*L*S
    if x<0 or y<0 or x>p[0] or y>p[1]:return None
    return L,p,q,x,y
def cell(box):
    """True only if no steady state has (share of 3, growth[, c12-c21]) in the box."""
    S=ball(*box[0]);L_=ball(*box[1]);e=L_-1;r=pre(S,e)
    if r is None:return True
    if len(box)==2:return False
    L,p,q,x,y=r;J=ball(*box[2]);r1,r2=p[0]-x,p[1]-y
    m12,m13,m23,j=(r1+r2-S)/2,(r1+S-r2)/2,(r2+S-r1)/2,J/2
    C=[x,m12+j,m13-j,m12-j,y,m23+j,m13+j,m23-j,Z]
    if any(t<0 for t in C):return True
    C=[hull(max(t.lower(),Z),max(t.upper(),Z)) for t in C]
    v2=[(1-2*q[3-d-f])/2 for d,f in W2];v2=[hull(max(t.lower(),Z),t.upper()) for t in v2]
    # digit triples: solve approximately, then enclose
    cc=np.array([float(t.mid()) for t in C]);lc=float(L.mid());v2c=np.array([float(t.mid()) for t in v2])
    P=np.linalg.pinv(np.vstack([TV@cc/lc-np.eye(12),marg]));Vh=P@np.r_[np.zeros(12),v2c]
    # true V satisfies M V - V = 0 and marg V = v2, and 0<=V<=v2(prefix). With E = P*St - 1:  V = P*(St V) - E V
    lcb=arb(lc);ccb=[arb(float(t)) for t in cc]
    Mh=[[Z]*12 for _ in range(12)];dM=[[Z]*12 for _ in range(12)]
    for r_,c_,z_,n_ in Tl:
        Mh[r_][c_]+=n_*ccb[z_]/lcb;dM[r_][c_]+=n_*(ccb[z_]/lcb-C[z_]/L)
    Vb=[hull(0,v2[pre2[i]].upper()) for i in range(12)]
    # St V, using M_true V = V : (Mh-1)V = (Mh-M_true)V
    s1=[sum((dM[i][j_]*Vb[j_] for j_ in range(12)),Z) for i in range(12)]+list(v2)
    Pm=arb_mat([[arb(float(t)) for t in row] for row in P])
    St=arb_mat([[Mh[i][j_]-(1 if i==j_ else 0) for j_ in range(12)] for i in range(12)]+[[arb(int(t)) for t in row] for row in marg])
    E=Pm*St-arb_mat([[arb(int(i==j_)) for j_ in range(12)] for i in range(12)])
    V=Pm*arb_mat([[t] for t in s1])-E*arb_mat([[t] for t in Vb])
    V=[V[i,0] for i in range(12)]
    if any(t<0 for t in V):return True
    V=[hull(max(t.lower(),Z),min(t.upper(),u.upper())) for t,u in zip(V,Vb)]
    # linear programme in the 81 shares of four counts in a row
    Vl=np.array([lo(t) for t in V]).clip(0);Vu=np.array([hi(t) for t in V]);Ll,Lu=lo(L),hi(L)
    ub=[G@Vl-Lu*m1,Ll*m1-G@Vu,m2c,-m2c,m1c,-m1c];Cl=[lo(t) for t in C];Cu=[hi(t) for t in C];pl=[lo(t) for t in p];pu=[hi(t) for t in p]
    v2l=np.array([lo(t) for t in v2]).clip(0);v2u=np.array([hi(t) for t in v2])
    ub+=[(G2@v2l)@m1-Lu*m2c,Ll*m2c-(G2@v2u)@m1]
    ub=np.vstack(ub);rh=np.r_[np.zeros(54),Cu,-np.array(Cl),pu,-np.array(pl),np.zeros(18)]
    eq=np.vstack([m1-m2,np.ones((1,81))]);re=np.r_[np.zeros(27),1.];c=np.zeros(82);c[-1]=1
    r=linprog(c,A_ub=np.hstack([ub,-np.ones((len(ub),1))]),b_ub=rh,A_eq=np.hstack([eq,np.zeros((28,1))]),b_eq=re,bounds=[(0,1)]*81+[(-1,1)],method='highs')
    if r.status!=0 or r.fun<1e-8:return False
    y1=[arb(float(max(-t,0))) for t in r.ineqlin.marginals];y2=[arb(float(t)) for t in r.eqlin.marginals]
    # Certificate: for a real state X>=0 each row satisfies (row)X <= rh and eq X = re. Take y1>=0 and y2 any.
    # g := sum y1*(row) - sum y2*eq_row  (vector on X). If g*X > sum y1*rh - sum y2*re for all 0<=X<=1, contradiction.
    g=[Z]*81
    YG=y1[:27];YH=y1[27:54]
    w1={}
    for r_,c_,v_,n_ in Gl:g[c_]+=n_*V[v_]*(YG[r_]-YH[r_])   # uses the true V in its ball: row differences are exact identities
    Lb=L
    for i in range(81):g[i]+=Lb*(YH[i//3]-YG[i//3])
    # rows 0..53 encode  B(C4,V3)-L*C3 = 0, so any sign is allowed and the right side is 0
    Y2=[y1[54+i]-y1[63+i] for i in range(9)];Y1=[y1[72+i]-y1[75+i] for i in range(3)];YA=[y1[78+i]-y1[87+i] for i in range(9)]
    for i in range(81):g[i]+=Y2[i//9]+Y1[i//27]-Lb*YA[i//9]
    t27=[Z]*27
    for r_,c_,v_,n_ in G2l:t27[c_]+=n_*v2[v_]*YA[r_]
    for i in range(81):g[i]+=t27[i//3]-(y2[i//3]-y2[i%27]+y2[27])
    rhs=sum((Y2[i]*C[i] for i in range(9)),Z)+sum((Y1[i]*p[i] for i in range(3)),Z)-y2[27]
    low=sum((min(t.lower(),Z) for t in g),Z)   # g*X >= low for 0<=X<=1
    return bool(low>rhs)
def split(box,W=(1,1,.5)):
    i=max(range(len(box)),key=lambda i:(box[i][1]-box[i][0])*W[i]);m=(box[i][0]+box[i][1])/2
    A,B=list(box),list(box);A[i]=(box[i][0],m);B[i]=(m,box[i][1]);return tuple(A),tuple(B)
def size(box,W=(1,1,.5)):return max((b_-a_)*w for (a_,b_),w in zip(box,W))
def work(b):return b,cell(b)
def search(P,todo,width,label):
    left=[];n=0
    while todo:
        nx=[]
        for bx,bad in P.imap_unordered(work,todo,chunksize=8):
            n+=1
            if bad:continue
            if size(bx)<width:left.append(bx)
            else:nx+=list(split(bx))
        todo=nx
    print(label,'boxes tested',n,'left',len(left),flush=True);return left
# ---- growth between 1 and 1.02: charts in which every expression stays finite at growth 1
def chartA(E_,T_):  # share of 3 = e*t, 0<=t<=4
    e,t=ball(*E_),ball(*T_);L=1+e
    def G(e,t):
        L=1+e;return L**3+8*L*L*e*t**3+(20*L*L-24*L)*t*t+8*(L-2)*t
    if not G(e,t).overlaps(Z):return True
    p2=2/L-1-2*e*t
    if p2<0:return True
    if not p2>0:return False
    r=2/L+t;q1=r/(1+2*r);q2=clampq(p2,e) if e>0 else p2/(e+2*p2)
    x=(L*e*t*(1-2*q2)+e*q2)/(q1+e*q2)
    return bool(x-1+2*L*t<0)          # c22/e
def chartB(U_,S_):  # e = u*s, u<=1/4
    u,s=ball(*U_),ball(*S_);e=u*s
    if e>arb('0.02'):return True
    if s*(1+8*u)>fmpq(1,2) or s>fmpq(249,500):return True      # chart C: 1/2-s <= 8e, or s > 0.498
    L=1+e
    if not (L**3*u*u+8*L*L*s+20*L*L-24*L+8*(L-2)*u).overlaps(Z):return True
    p2=2/L-1-2*s
    if p2<0:return True
    p1=s*(2*u/L+1)
    if not p1>0:return False
    q1=p1/(e+2*p1);P2=hull(0,p2.upper())
    # q2 in [0,1/2]
    q2=hull(0,fmpq(1,2));x=(L*s*(1-2*q2)+e*q2)/(q1+e*q2)
    # c11 is monotone in q2; use the exact relation 1-2q2 = e/(e+2p2) when p2 is bounded away from 0
    return bool(x>p1)
def chartC(E_,R_):  # share of 3 = 1/2 - e*r, 0<=r<=8
    e,r=ball(*E_),ball(*R_);L=1+e;s=arb('0.5')-e*r
    if not (L**3*e+s*s*(24*L-8*L*L*r)+8*(L-2)*s).overlaps(Z):return True      # curve / e
    w=2*r-2/L                                                                  # share of 2, divided by e
    if w<0:return True
    w=hull(max(w.lower(),Z),w.upper());q2=hull((w.lower()/(1+2*w.lower())).lower(),(w.upper()/(1+2*w.upper())).upper())
    p1=2*e/L+s;q1=p1/(e+2*p1);x=(L*s*(1-2*q2)+e*q2)/(q1+e*q2)
    return bool(x>p1)
def chartC2(E_,S_):  # 1/2-s > 8e : curve/e = L^3 e + s^2(24L-8L^2 r) + 8(L-2)s with r>8 is below its value at r=8
    e,s=ball(*E_),ball(*S_);L=1+e
    return bool(L**3*e+s*s*(24*L-64*L*L)+8*(L-2)*s<0)
def run(f,box,name):
    todo=[box];n=0;worst=1
    while todo:
        nx=[]
        for b_ in todo:
            n+=1
            if f(*b_):continue
            assert size(b_,(1,1))>1e-5,(name,b_);nx+=list(split(b_,(1,1)))
        todo=nx
    print(name,'excluded with',n,'boxes')
def corner():
    run(chartA,((0.,.0201),(0.,4.)),'corner, small share of 3:')
    run(chartB,((0.,.25),(0.,.5)),'corner, large share of 3:')
    run(chartC,((0.,.0201),(0.,8.)),'corner, share of 3 near one half:')
    run(chartC2,((0.,.0201),(.49,.5)),'corner, remaining strip:')
def controls():
    """States that satisfy every equation used must never be excluded: the K-window models for K>=4."""
    for K in(4,5,6):
        C,V,g=sl.steady(K);s=float(C.reshape(3,-1).sum(1)[2])
        assert not any(cell(((s-r,s+r),(g-r,g+r),(-r,r))) for r in(1e-3,1e-5,1e-7)),'a valid state was excluded'
    print('controls: valid states survive at every box size')
if __name__=='__main__':
    fine=len(sys.argv)>1 and sys.argv[1]=='fine';t0=time.time()
    controls();corner()
    with Pool() as P:
        st0=search(P,[((0.,1.),(1.02,2.))],1.6e-3,'curve and pairs:')
        print('  growth between %.4f and %.4f'%(min(x[1][0] for x in st0)-5e-5,max(x[1][1] for x in st0)+5e-5))
        st1=search(P,[(x[0],x[1],(-.5,.5)) for x in st0],6e-5 if fine else 1e-3,'four counts in a row:')
    lo_,hi_=min(x[1][0] for x in st1),max(x[1][1] for x in st1)
    print('  share of 3 between %.4f and %.4f, |c12-c21| at most %.4f'%(min(x[0][0] for x in st1)-5e-5,max(x[0][1] for x in st1)+5e-5,max(max(-x[2][0],x[2][1]) for x in st1)+5e-5))
    L,H=(1.2644,1.2662) if fine else (1.2630,1.2670)
    ok=L<lo_ and hi_<H
    print('PROVED: every steady state grows by a factor between %.4f and %.4f'%(L,H) if ok else 'FAILED: boxes reach from %.6f to %.6f'%(lo_,hi_),'(%d s)'%(time.time()-t0))
    sys.exit(not ok)
