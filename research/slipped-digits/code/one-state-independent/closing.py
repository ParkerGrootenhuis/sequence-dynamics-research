# My own complete closing: (1) every steady state lies in a small box around the stored state, (2) any two steady states in that box agree.
# Uses only: the starting distances, my K-tables (alltabs.py), my link tables (links15.json).  No repository code or data.
import numpy as np, sys, json, pickle, glob, re, os
from scipy.optimize import linprog
from fast import F
g0=1.2654103038071487; NM=15; TOP=NM+1
L=json.load(open('links15.json'))
TB={(n,o,i):np.array([L[str(n)][f'{o}_from_{i}'][str(j)] for j in range(len(L[str(n)][f'{o}_from_{i}']))]) for n in range(3,NM+1) for o in ('counts','digits') for i in ('counts','digits')}
class KT:
    """evaluator for one length K: averages under every admissible law of the counts, word by word (valid at every K)"""
    def __init__(s,K):
        s.K=K; f=open(f't{K}.op','rb'); k,nc,nd,nc1=[int(x) for x in np.fromfile(f,'i4',4)]; f.seek(16+8*((nc+nd)**2+nc*nc1)); x=np.fromfile(f,'f8',nc+nd); s.x1=np.fromfile(f,'f8',nc1); np.fromfile(f,'i4',nc+nd); w1=np.fromfile(f,'i4',nc1)
        W=np.unique(w1//27); s.pos=[np.searchsorted(W,(w1//3**(3-i))%3**(K-2)) for i in range(4)]; s.C2=np.bincount(s.pos[0],s.x1,len(W)); s.m=len(W)
        s.T=[pickle.load(open(fn,'rb')) for fn in sorted(glob.glob(f'gt_{K}_*.pkl'))]
        for o in s.T:
            for key,Fs in (('d',np.atleast_2d(o['d'])),('f',o['f']),('f1',o['f1']),('zc',np.atleast_2d(o['zc']))): o['_'+key]=s.prep(Fs)
    def prep(s,Fs):
        # two-sided average <= A + a/2*B for each row and each of the four window positions, and <= stored + max
        out=[]
        for f in Fs:
            r=[]
            for p in s.pos: M=np.full(s.m,-1.); np.maximum.at(M,p,f); r.append((f@s.x1+M@s.C2,(M.max()-M.min())/2))
            r.append((f@s.x1+f.max(),0.)); out.append(r)
        return np.array(out)     # rows x 5 x 2
    def two1(s,R,a): return (R[:,:,0]+min(a,2.)*R[:,:,1]).min(1).max()
    def two(s,o,key,a): R=o['_'+key]; return (R[:,:,0]+min(a,2.)*R[:,:,1]).min(1).max()
    def bounds(s,a,b,dl,mg):
        K=s.K; res={}
        for o in s.T:
            aK2=a[K-2]; up=a[K+1]; lin=min(s.two(o,'d',aK2),o['d'].max()*up); nn=min(s.two(o,'f',aK2),o['f'].max()*up); nk=min(s.two(o,'f1',aK2),o['f1'].max()*up); z=min(s.two(o,'zc',aK2),o['zcmax']*a[K])
            se=mg*(nn+o['kn']*aK2+dl*o['zd']/g0); rhs=mg*(lin+nk*b[K-1]+o['kk']*aK2*b[K-1]+dl*z/g0)+1e-9
            v=(rhs/(1-se) if se<1 else 2.) if (o['kind'],o['n'])==('b',K) else rhs+se*b[K]; res[o['kind'],o['n']]=min(v,2.,res.get((o['kind'],o['n']),2.))
        return res
def side(t,size,marg,chm):
    top=len(t)-1; best=1e9; tail=np.r_[np.cumsum(t[::-1,1])[::-1][1:],0.]; ind=[size[j]*(t[j,0]+(marg[j] if t[j,0]>0 else 0)) for j in range(top+1)]
    for J1 in range(1,top+1):
        s=size[J1]*(t[J1,2]+marg[J1])
        for J2 in range(J1,top+1):
            if J2>J1: s+=ind[J2]
            best=min(best,s+(0 if J2==top else 2*tail[J2]+size[J2]/2*(t[J2,3]+marg[J2])+chm[J2]))
    return best
def links(a,b,dl,mg):
    A=np.array([0]+[a[j] for j in range(1,NM+3)]); B=np.array([0]+[b[j] for j in range(1,NM+3)]); z=np.zeros(NM+3); Am=np.r_[0,A[:-1]]; res={}
    for n in range(5,NM+1):
        for o,k in (('counts','a'),('digits','b')): res[k,n]=min(2.,(mg*(side(TB[n,o,'counts'],A,z,z)+side(TB[n,o,'digits'],B,Am,2*Am))+dl)/(g0-dl)+1e-9)
    return res
def box(KS,mg,start=None,verbose=False):
    a={n:2. for n in range(1,40)}; b=dict(a); s=start or dict(a={1:.0112,2:.0464},b={1:.0042,2:.0083,3:.0181},dl=.00101); a.update(s['a']); b.update(s['b']); dl=s['dl']; hist=[]
    for it in range(3000):
        p=(tuple(a.values()),tuple(b.values()))
        for r in [k.bounds(a,b,dl,mg) for k in KS]+[links(a,b,dl,mg)]:
            for (k,n),v in r.items():
                q=a if k=='a' else b; q[n]=min(q[n],v)
        for n in range(38,1,-1): a[n-1]=min(a[n-1],a[n]); b[n-1]=min(b[n-1],b[n])
        dl=min(dl,mg*(.162*a[1]+.42*b[1]+a[1]*b[1])); q=(tuple(a.values()),tuple(b.values()))
        if verbose and it in (0,1,2,5,10,20,50,100,200,500): print(f'  it {it}: dlam {dl:.1e} a',' '.join(f'{a[n]:.2g}' for n in range(1,17)),'| b',' '.join(f'{b[n]:.2g}' for n in range(1,16)))
        if max(abs(x-y)/(y+1e-12) for x,y in zip(p[0]+p[1],q[0]+q[1]))<1e-6: break
    return a,b,dl,it
def two_states(KS,a,b,dl,mg):
    """Differences A_n,B_n of two steady states X,Y in the box: linear, homogeneous.  Variables A_1..A_15,B_1..B_15 <= combination + e*A_16.
       Returns the smallest c,d with A_15<=c*A_16, B_15<=d*A_16 (largest solution of a linear program: rigorous upper bound given the inequalities)."""
    iA=lambda n:n-1; iB=lambda n:NM+n-1; nv=2*NM+1; iTop=2*NM; rows=[];rhs=[]
    def var(k,n): return (iA(n) if n<=NM else iTop) if k=='A' else iB(n)
    dlam=np.zeros(nv); dlam[iA(1)]=.162+b[1]; dlam[iB(1)]=.42+a[1]     # |lam_X-lam_Y| <= .162 A1 + .42 B1 (+ box)
    for k in KS:
        K=k.K
        for o in k.T:
            r=np.zeros(nv); r[var('A',K+1)]+=mg*(o['d'].max()+o['Tmax']*b[K]); r[iB(K)]+=mg*o['Tmax']*a[K+1]
            r[var('A',K)]+=mg*dl*o['zcmax']/g0; r[iB(K)]+=mg*dl*o['zd']/g0; r+=mg*dlam*(o['zcmax']*a[K]+o['zd']*b[K])/g0
            r[iA(o['n']) if o['kind']=='a' else iB(o['n'])]-=1; rows.append(-r); rhs.append(0)      # x <= r.x   ->  -(r - e).x <= 0
    for n in range(4,NM+1):
        for o,kd in (('counts','A'),('digits','B')):
            tc,td=TB[n,o,'counts'],TB[n,o,'digits']
            for J1 in range(1,n+1):    # words of at most J1 letters together, longer ones one by one
                r=dlam.copy(); 
                for t,kk in ((tc,'A'),(td,'B')):
                    top=len(t)-1; J=min(J1,top); m=lambda j:(b[min(j+1,n)] if kk=='A' else a[max(j-1,1)])     # j counts meet at most min(j+1,n) digits (types vv,iv,vi,ii); j digits meet j-1 gap counts
                    r[var(kk,J)]+=mg*(t[J,2]+m(J))
                    for j in range(J+1,top+1):
                        if t[j,0]>0: r[var(kk,j)]+=mg*(t[j,0]+m(j))
                r/=(g0-dl); r[var(kd,n)]-=1; rows.append(-r); rhs.append(0)
    for n in range(1,NM): 
        for v in (iA,iB): r=np.zeros(nv); r[v(n)]=1; r[v(n+1)]=-1; rows.append(r); rhs.append(0)
    r=np.zeros(nv); r[iA(NM)]=1; r[iTop]=-1; rows.append(r); rhs.append(0)
    A=np.array(rows); out={}
    for name,i in [(f'A{n}',iA(n)) for n in (8,10,12,13,14,15)]+[(f'B{n}',iB(n)) for n in (8,10,12,13,14,15)]:
        c=np.zeros(nv); c[i]=-1; s=linprog(c,A_ub=A,b_ub=np.zeros(len(A)),bounds=[(0,1.)]*(2*NM)+[(1.,1.)],method='highs'); out[name]=-s.fun
    s=linprog(-dlam,A_ub=A,b_ub=np.zeros(len(A)),bounds=[(0,1.)]*(2*NM)+[(1.,1.)],method='highs'); out['dlam']=-s.fun
    return out
def tail(C,D,a,b,dl,mg,W1,D0,E0,short):
    """n>=16 at once: A_{n-1}<=C A_n, B_{n-1}<=D A_n  =>  the same with C',D'.  Worst words on known windows + distance of the laws."""
    lam=g0-dl                                                  # short: |change of growth| <= short*A_16 <= short*A_n
    w1=mg*(W1+b[15]); d0=mg*(D0+a[13]); e0=mg*(E0+b[15])
    beta=(2*(C+D)+short)/(lam-d0); C1=e0/(lam-2*(C+D)-short-w1-d0*beta); return C1,beta*C1
if __name__=='__main__':
    mg=float(sys.argv[2]) if len(sys.argv)>2 else 1.; START=pickle.load(open(f'stage1_{mg:g}.pkl','rb')); KS=[KT(int(c)) for c in sys.argv[1]]; a,b,dl,it=box(KS,mg,START)
    print(f'tables at lengths {sys.argv[1]}, every table and link number times {mg}: box after {it} rounds, |dlam| <= {dl:.2e}'); print('  a:',' '.join(f'{n}:{a[n]:.2g}' for n in range(1,17))); print('  b:',' '.join(f'{n}:{b[n]:.2g}' for n in range(1,17)))
    done=False
    if a[13]<.5 and b[15]<.5:
        t=two_states(KS,a,b,dl,mg); print('two steady states X,Y, differences relative to A_16: ',' '.join(f'{k}<={abs(v):.2g}' for k,v in t.items()))
        W1=.173295+.023911; D0=.140966; E0=.040210     # n>=16: 14 inner gaps for counts (plus the double output), 13 for digits, 14 gaps without insertion
        for C in np.arange(.02,.5,.005):
            for D in np.arange(.002,.2,.002):
                if C<t['A15'] or D<t['B15']: continue
                C1,D1=tail(C,D,a,b,dl,mg,W1,D0,E0,abs(t['dlam'])+1e-9)
                if 0<C1<=C and 0<=D1<=D: done=True; break
            if done: break
        if done: print(f'all n>=16 at once: A_(n-1)<={C:.3f}A_n and B_(n-1)<={D:.3f}A_n give the same for n+1 with {C1:.4f} and {D1:.4f}')
    print('CLOSED: any two steady states are equal' if done else 'does not close')
