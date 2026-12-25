# Are my inequalities true on cases where everything can be computed?
# Test 1: link inequality for ARBITRARY states X (not steady) against the stored state: |B(X)-B(X0)-(g-g0)X0|_n <= side(counts)+side(digits)+|g-g0|
# Test 2: K-table inequalities for exact solutions of the K-letter equations that are far from the stored state.
import numpy as np, struct, pickle, sys
import closing as M
f=open('k12.bin','rb'); K0=struct.unpack('i',f.read(4))[0]; q=np.fromfile(f,'f8',3**(K0+1)); p=np.fromfile(f,'f8',3**K0)
def low(x,m):
    while len(x)>3**m: x=x.reshape(-1,3).sum(1)
    return x
rng=np.random.default_rng(5); third=lambda a,b:3-a-b
def step(Q,P,n):
    """unnormalised new laws on n letters by plain recursion (independent of the C++ programs)"""
    C=np.zeros(3**n); V=np.zeros(3**n); ql={j:low(Q,j) for j in range(0,n+2)}; pl={j:low(P,j) for j in range(0,n+1)}
    def recC(vi,m,ci,k,vl,lb,r,o):
        for c in range(3):
            c2=ci*3+c; x=ql[k+1][c2]
            if x==0: continue
            o1=o*3+lb+(c==vl)
            if r+1==n: C[o1]+=x*pl[m][vi]; continue
            for w in range(3):
                if w==vl: continue
                if c==vl: recC(vi*3+w,m+1,c2,k+1,w,0,r+1,o1)
                elif c==w: recC(vi*3+w,m+1,c2,k+1,w,1,r+1,o1)
                elif r+2==n: C[o1*3]+=x*pl[m+1][vi*3+w]
                else: recC(vi*3+w,m+1,c2,k+1,w,0,r+2,o1*3)
    def recV(vi,m,ci,k,vl,r,o):
        if r==n: V[o]+=pl[m][vi]*ql[k][ci]; return
        for c in range(3):
            c2=ci*3+c; x=ql[k+1][c2]
            if x==0: continue
            for w in range(3):
                if w==vl: continue
                if c==vl or c==w: recV(vi*3+w,m+1,c2,k+1,w,r+1,o*3+w)
                elif r+1==n: V[o*3+c]+=x*pl[m+1][vi*3+w]
                else: recV(vi*3+w,m+1,c2,k+1,w,r+2,(o*3+c)*3+w)
    for a in range(3):
        for c0 in range(3): recC(a,1,c0,1,a,int(c0==a),0,0)
        recV(a,1,0,0,a,1,a)
        for b in range(3):
            if a!=b: c=third(a,b); recC(a*3+b,2,c,1,b,0,1,0); recV(a*3+b,2,c,1,b,2,c*3+b)
    return C,V
def rand_state(n,eps):
    """another stationary state on possible words: mixture of the stored state with a random Markov-type state supported on possible words"""
    # counts: random reweighting of a stationary chain on possible 4-words -> stationary law by power iteration, extended by the Markov rule
    k=5; S=low(q,k)>0; T=rng.exponential(size=3**k)*S; x=np.ones(3**(k-1))
    for _ in range(3000):
        r=T.sum()  # Markov kernel from (k-1)-words
        ker=T/np.maximum(T.reshape(-1,3).sum(1).repeat(3),1e-300); y=np.zeros(3**(k-1)); w=x.repeat(3)*ker; y=np.bincount(np.arange(3**k)%3**(k-1),w,3**(k-1)); y/=y.sum()
        if np.abs(y-x).sum()<1e-15: break
        x=y
    L=x.repeat(3)*ker
    for j in range(k,n+1):
        m=L.reshape(-1,3).sum(1); i=np.arange(3**(j+1)); d=m[(i//3)%3**(j-1)]; L=np.where(d>0,L[i//3]*L[i%3**j]/np.maximum(d,1e-300),0)*(low(q,j+1)>0); 
        if j+1<=12: pass
    L/=L.sum()
    a=rng.dirichlet(np.ones(2),size=(3,3)); D=np.zeros(3**2); 
    nxt=lambda u:[t for t in range(3) if t!=u]
    ker2={(u,v):dict(zip(nxt(v),a[u][v])) for u in range(3) for v in range(3) if u!=v}; pi={k_:1/6 for k_ in ker2}
    for _ in range(3000):
        y={k_:0. for k_ in ker2}
        for (u,v),w in pi.items():
            for t,z in ker2[u,v].items(): y[v,t]+=w*z
        pi=y
    P=np.zeros(3**n)
    def rec(code,j,u,v,w):
        if j==n: P[code]=w; return
        for t,z in ker2[u,v].items(): rec(code*3+t,j+1,v,t,w*z)
    for (u,v),w in pi.items(): rec(u*3+v,2,u,v,w)
    return (1-eps)*low(q,n+1)+eps*L,(1-eps)*low(p,n)+eps*P
worst=0
for n in (5,6,7,8):
    for eps in (1.,.3,.03,.001):
        Q,P=rand_state(n,eps); 
        # stationarity of the test state
        sd=max(np.abs(Q.reshape(-1,3).sum(1)-Q.reshape(3,-1).sum(0)).sum(),np.abs(P.reshape(-1,3).sum(1)-P.reshape(3,-1).sum(0)).sum())
        A=np.array([0]+[np.abs(low(Q,j)-low(q,j)).sum() for j in range(1,n+2)]+[2.]*(M.NM+3-n-2)); B=np.array([0]+[np.abs(low(P,j)-low(p,j)).sum() for j in range(1,n+1)]+[2.]*(M.NM+3-n-1))
        C,V=step(Q,P,n); C0,V0=low(q,n),low(p,n); g=C.sum(); dl=abs(g-M.g0); lc=np.abs(C-g*C0).sum(); lv=np.abs(V-g*V0).sum()   # B(X)-g X0
        z=np.zeros(M.NM+3); Am=np.r_[0,A[:-1]]
        bc=M.side(M.TB[n,'counts','counts'],A,z,z)+M.side(M.TB[n,'counts','digits'],B,Am,2*Am)+dl; bv=M.side(M.TB[n,'digits','counts'],A,z,z)+M.side(M.TB[n,'digits','digits'],B,Am,2*Am)+dl; worst=max(worst,lc/bc,lv/bv)
        print(f'n={n} eps={eps}: test state stationary to {sd:.0e}, a_{n+1}={A[n+1]:.3f} b_{n}={B[n]:.3f} | counts: true {lc:.4f} <= bound {bc:.4f} {lc<=bc} | digits: true {lv:.4f} <= bound {bv:.4f} {lv<=bv}',flush=True)
print('largest ratio true/bound in test 1: %.3f'%worst)
