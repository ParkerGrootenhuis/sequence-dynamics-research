"""A true steady state next to the computed one, and only one: the closing step. See ../PROVEN_DIGITS.md.   python3 ladder_exist.py [search]

Reads ../data/ladder: exist.json (ladder_sums.py, steady_check.cpp, steady_long.cpp), feed.json, links_counts, links_digits (see ladder_close.py).
Unknowns are a_n (words of n counts) and b_n (n digits), n = 10..16. Written for this repository."""
import json,os,sys
import numpy as np
DATA=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data','ladder');rd=lambda f:open(os.path.join(DATA,f))
P,F=json.load(rd('exist.json')),json.load(rd('feed.json'))
g,q,h,U1,U2={},{},{},{},{}
for f in('links_counts','links_digits'):
    for l in rd(f):
        t=l.split()
        if t[0]=='C':g.setdefault(int(t[1]),{})[int(t[2])]=float(t[3]);q.setdefault(int(t[1]),{})[int(t[2])]=float(t[4])
        elif t[0]=='V':h.setdefault(int(t[1]),{})[int(t[2])]=float(t[3])
        else:(U1 if t[0]=='U1' else U2)[int(t[1])]=float(t[2])
GROWTH=1.265410303807134;FIRST,TOP=10,16;S=TOP-FIRST+1
OWN=2e-12                                   # |T(X0)-X0| on words of 15 letters
s=P['state15'];assert sum(s['change'])+250*sum(s['stationary'])+s['terms']*5.5e-20*10+1e-13<OWN       # the 250: PROVEN_DIGITS.md, "The computed state, made exact"
pn=P['powers'];assert pn[-1]<1
POWERS=sum(pn[:-1])/(1-pn[-1])*1.001        # sum of the norms of all powers of A
TAIL=P['tail']*(1+max(pn)*1.001)*1.01       # |S_k-S_16| for all k>16
WC,WV=.17,.43                               # |change of growth| <= WC*a_1+WV*b_1: ranges of the shares of single digits (0.162) and counts (0.420)
near=lambda kind,n:max(v for k,v in P['near'][kind].items() if int(k)<=max(n,9))+1e-12      # 14-place state (used for the links) to 15-place state
a=lambda n:n-FIRST
b=lambda n:n-FIRST+S
def system(RC,RD,limit_only=False):
    """x <= Mx+k for the differences x of two states in the box (radii RC, RD). limit_only: both are steady (theta=1)."""
    rc=lambda n:RC[max(n,FIRST)]/2+near('counts',n)            # the average of the two states, from the stored numbers
    rv=lambda n:RD[max(n,FIRST)]/2+near('digits',n)
    rl=2*WC*rc(10)+2*WV*rv(10)+1e-10;lam=GROWTH-rl;eta=max(rc(10),rv(10))
    gA=(12*eta+rl*F['nA'])/lam+1e-9;gE=(12*eta+rl*F['nE'])/lam+1e-9     # change of A and E
    raw=max(x+y for x,y in P['short'].values())+2*TAIL
    rho=POWERS*(gA*raw+gE)/(1-POWERS*gA);assert POWERS*gA<1               # change of the eliminated short words
    s9=[max(v[i] for v in P['short'].values())+TAIL+rho for i in(0,1)]
    def sums(n,kind):
        v=P['onto%d'%n][kind];norm=F['feed'][str(n)]['normC' if kind=='counts' else 'normV'];r=(rc if kind=='counts' else rv)(n)
        x=min(v['inf'],F['feed'][str(n)][kind]) if limit_only else max(v.values())+norm*TAIL
        return x+norm*rho+(6*eta+2*r+rl*norm)/lam*(raw+rho)+1e-8
    up=lambda x,r:x*(1+rl)+2*r/lam+1e-9 if x>0 else 0.         # an input word allows at most two starts
    G=lambda n,j:up(g.get(n,{}).get(j,0),rv(j-1 if j==n+1 else j+1))
    Q=lambda n,j:up(q.get(n,{}).get(j,0),rv(j+1))
    H=lambda n,m:up(h.get(n,{}).get(m,0),rc(m-1))
    M,k=np.zeros((2*S,2*S)),np.zeros(2*S)
    for n in range(10,14):
        if n<13:lc,lv=sums(n,'counts'),sums(n,'digits')        # at most 9 places used: as one operator; n=13: length by length
        else:
            y=sum(H(n,m) for m in range(2,10))*s9[1]+2/lam*sum(s9);lc,lv=(sum(X(n,j) for j in range(1,10))*s9[0]+y for X in(G,Q))
        M[a(n),a(10)]+=lc;M[b(n),a(10)]+=lv
        for j in range(10,n+2):M[a(n),a(j)]+=G(n,j)
        for j in range(10,n+1):
            M[b(n),a(j)]+=Q(n,j);M[a(n),b(j)]+=H(n,j);M[b(n),b(j)]+=H(n,j)
    e=up(g[13][14],rv(13))                                     # nothing inserted in 12 gaps (or more)
    for n in range(14,TOP+1):
        u1,u2=up(U1[min(n-2,13)],rv(min(n-1,14))),up(U2[min(n-3,12)],rc(min(n-3,12)))
        for r in(a(n),b(n)):
            M[r,a(n-1)]+=2/lam;M[r,b(n-1)]+=2/lam;M[r,a(10)]+=2/lam*sum(s9);M[r,b(n)]+=u2
        M[a(n),a(n)]+=u1
        if n<TOP:M[a(n),a(n+1)]+=e
    k+=OWN*(1+2*POWERS*(max(x[c] for x in F['feed'].values() for c in('normC','normV'))+2))
    k[a(TOP)]+=2*e+1.02*P['length16'][0];k[b(TOP)]+=1.02*P['length16'][1]       # a_17 <= 2; the 15-place state is not steady at length 16
    return M,k,e,lam,up(U1[13],rv(14)),up(U2[12],rc(12)),sum(s9)
# The box printed in ../PROVEN_DIGITS.md; length 16 has only the trivial bound 2.
BOX_COUNTS={10:'0.0000056',11:'0.000016',12:'0.000046',13:'0.00021',14:'0.0018',15:'0.017'}
BOX_DIGITS={10:'0.0000021',11:'0.0000051',12:'0.000013',13:'0.000049',14:'0.00049',15:'0.0041'}
def certify(M,k):
    """A vector w > 0 with Mw+k < w, where M, k >= 0. Then every x with x <= Mx+k satisfies x <= w: for t = max x/w > 1 we would get
    x <= t(Mw+k) < tw. The inverse only guesses w; the inequality is checked, with room for the rounding of 14 products and sums."""
    w=np.linalg.solve(np.eye(len(M))-(1+1e-6)*M,(1+1e-6)*k)
    assert (M>=0).all() and (k>=0).all() and (w>0).all() and ((M@w+k)*(1+1e-12)<w).all(),'the system does not close'
    return w
def table():
    """The rows of the box in the note must be the numbers checked here."""
    t=open(os.path.join(DATA,'..','..','PROVEN_DIGITS.md')).read();return all('| %s | %s |'%(k,' | '.join(B.values())) in t for k,B in(('Counts',BOX_COUNTS),('Digits',BOX_DIGITS)))
def connected():
    """Any possible 6 counts can be continued to any other possible 6 counts within 7 letters (PROVEN_DIGITS.md, "made exact")."""
    from ladder_laws import possible
    w=possible(7);u=np.unique(np.r_[w//3,w%729]);A=np.eye(len(u),dtype=np.int64);A[np.searchsorted(u,w//3),np.searchsorted(u,w%729)]=1;R=A
    for _ in range(6):R=(R@A>0).astype(np.int64)
    return bool(R.all())
def search():
    """Find a box: grow it until the bounds it leads to lie inside. Not part of the proof."""
    ns=range(FIRST,TOP+1);RC={n:1e-9 for n in ns};RD=dict(RC)
    for _ in range(200):
        x=certify(*system(RC,RD)[:2])
        if all(x[a(n)]<RC[n] and x[b(n)]<RD[n] for n in range(FIRST,TOP)):break
        for n in ns:RC[n]=min(2.,max(RC[n],1.05*x[a(n)]));RD[n]=min(2.,max(RD[n],1.05*x[b(n)]))
    print('counts',RC);print('digits',RD)
def main():
    RC={n:float(r) for n,r in BOX_COUNTS.items()};RD={n:float(r) for n,r in BOX_DIGITS.items()};RC[TOP]=RD[TOP]=2.
    x=certify(*system(RC,RD)[:2]);ns=range(FIRST,TOP);ok=table() and connected() and all(x[a(n)]<RC[n] and x[b(n)]<RD[n] for n in ns)
    show=lambda f:'  '.join('%d: %.3e'%(n,f(n)) for n in ns)
    print('box, counts   ',show(RC.get));print('proved, counts',show(lambda n:x[a(n)]));print('box, digits   ',show(RD.get));print('proved, digits',show(lambda n:x[b(n)]))
    sh=F['short']['3'];err=(WC*(sh[0]+.01)+WV*(sh[1]+.01))*x[0]+1e-10;ok=ok and err<6e-7
    print('A STEADY STATE EXISTS in the box, growth %.10f +- %.1e'%(GROWTH,err) if ok else 'existence does not close')
    # two steady states in the box: the ladder up to 15, then all lengths from 16 on at once (as in ladder_close.py)
    M,k,e,lam,u1,u2,s=system({n:2*r for n,r in RC.items()},{n:2*r for n,r in RD.items()},True)
    i=[j for j in range(2*S) if j not in(a(TOP),b(TOP))];y=certify(M[np.ix_(i,i)],M[i,a(TOP)]+1e-12);c,d=y[a(15)],y[a(15)+S-1]
    C,D=.12,.035;low=2/lam*(C+D+s*y[0]);bb=low/(1-u2);tot=low+u1+u2*bb;C2,D2=e/(1-tot),bb*e/(1-tot)
    one=max(c,C2)<=C and max(d,D2)<=D and tot<1
    print('rung 15: %.4f %.4f, all later rungs: %.4f %.4f (allowed %.3f %.3f)'%(c,d,C2,D2,C,D));print('IT IS THE ONLY ONE in the box' if one else 'uniqueness does not close')
    return not(ok and one)
if __name__=='__main__':sys.exit(search() if sys.argv[1:]==['search'] else main())
