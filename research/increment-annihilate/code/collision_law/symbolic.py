"""Fit each post-collision state:  F_j = P*(1+X)^(j-rho*H),  P = sum X^(a H + c)."""
import json,sys
from chain import *
from run_chain import run
def build(n,cells,Hs=(256,512,1024),win=60):
    R={H:run(H,n,cells) for H in Hs}
    S=[dict(rho=0,pts=[(0,0),(1,-1)],T=(0,0,0),j=None,k=None,trip=None)]
    for i in range(n):
        cand={}
        for H in Hs:
            q=R[H][i];L=q['L']
            j=q['j']
            if H==Hs[0]:rho=None
            cand[H]=q
        # linear fits
        def lin(f):
            y=[f(H) for H in Hs];a=(y[1]-y[0])//(Hs[1]-Hs[0]);c=y[0]-a*Hs[0]
            assert all(a*H+c==v for H,v in zip(Hs,y)),(i,y);return a,c
        J=lin(lambda H:R[H][i]['j']);K=lin(lambda H:R[H][i]['k'])
        best=None
        for rho in range(J[0]-1,J[0]+3):
            pts=[]
            for H in Hs:
                q=R[H][i];e=exps(mulpow(q['N'],rho*H-q['r'],q['L']))
                pts.append([( (x+H//2)//H, (x+H//2)%H-H//2) for x in e])
            if all(p==pts[0] for p in pts) and (best is None or len(pts[0])<len(best[1])):best=(rho,pts[0])
        assert best,('no uniform sparse form',i+1)
        # T = d-k+1+j b
        a,c=J;ka,kc=K
        T=(a,2*a+c+1-ka,2*c-kc)     # (aH+c)(H+2)+H-1-(ka H+kc)+1
        assert all(T[0]*H*H+T[1]*H+T[2]==R[H][i]['t'] for H in Hs)
        assert len({R[H][i]['trip'] for H in Hs})==1
        S.append(dict(rho=best[0],pts=best[1],T=T,j=J,k=K,trip=R[Hs[0]][i]['trip']))
    return S,R
if __name__=='__main__':
    n=int(sys.argv[1]);S,R=build(n,int(sys.argv[2]))
    json.dump(S,open('states.json','w'))
    for i,s in enumerate(S):print(i,'rho',s['rho'],'T',s['T'],'j',s['j'],'k',s['k'],'trip',s['trip'],'points',len(s['pts']),'max|c|',max(abs(c) for a,c in s['pts']),'maxcell',max(a for a,c in s['pts']), s['pts'] if len(s['pts'])<13 else '')
