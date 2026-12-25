"""How far any steady state can be from the stored one on very short words. See ../ONE_STATE.md, part 1.

  LADDER_DIR=DIR python3 one_state_start.py       a minute on two cores; needs DIR/state (ladder_laws.py)
Repeats the fine box search of limit_trap.py and encloses the shares in every box that is left, in ball arithmetic. Written for this repository.
"""
import sys
import limit_trap as T
from limit_trap import *
import ladder_laws as LW
def enclose(box):
    """Balls containing the shares of 1 and 2 counts and of 1, 2, 3 digits of every steady state in the box."""
    S=ball(*box[0]);L_=ball(*box[1]);e=L_-1;r=pre(S,e)
    if r is None:return None
    L,p,q,x,y=r;J=ball(*box[2]);r1,r2=p[0]-x,p[1]-y
    m12,m13,m23,j=(r1+r2-S)/2,(r1+S-r2)/2,(r2+S-r1)/2,J/2
    C=[x,m12+j,m13-j,m12-j,y,m23+j,m13+j,m23-j,Z]
    if any(t<0 for t in C):return None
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
    if any(t<0 for t in V):return None
    V=[hull(max(t.lower(),Z),min(t.upper(),u.upper())) for t,u in zip(V,Vb)]
    return dict(a1=p,a2=C,b1=q,b2=v2,b3=V)
REF=dict(a1=LW.counts(1),a2=LW.counts(2),b1=LW.digits(1),b2=LW.digits(2)[(sl.digit_words(2)*sl.code(2)).sum(1)],b3=LW.digits(3)[(sl.digit_words(3)*sl.code(3)).sum(1)])
USED=dict(a1=.012,a2=.049,b1=.005,b2=.011,b3=.019)      # the values one_state.py starts from
def dist(box):
    r=enclose(box)
    return None if r is None else {k:float(sum((abs(x-arb(float(y))) for x,y in zip(r[k],REF[k])),Z).upper()) for k in REF}
if __name__=='__main__':
    with Pool() as P:
        first=search(P,[((0.,1.),(1.02,2.))],1.6e-3,'curve and pairs:');cells=search(P,[(x[0],x[1],(-.5,.5)) for x in first],6e-5,'four counts in a row:');D=[d for d in P.map(dist,cells,chunksize=50) if d]
    m={k:max(d[k] for d in D) for k in REF};ok=all(m[k]<USED[k] for k in m);print({k:round(x,5) for k,x in m.items()});print('START CONFIRMED' if ok else 'start too small');sys.exit(not ok)
