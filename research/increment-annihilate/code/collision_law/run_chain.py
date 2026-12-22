from chain import *
def run(H,n,cells,horizon=400):
    b=H+2;d=H-1;L=(cells+n+4)*b
    G=1|(1<<(H-1));v=0;T=0;res=[]
    for i in range(1,n+1):
        c=next_contact(G,v,b,d,T,L,horizon*b*b)
        if c is None:break
        t,j,k=c;x=mulpow(G,j+v,L);trip=(x>>(k-1))&1 if k else 0
        N,r,L=fold(G,v,b,d,c,L)
        res.append(dict(t=t,j=j,k=k,trip=trip,N=N,r=r,L=L))
        G,v,T=N,-r,t
    return res
if __name__=='__main__':
    n=int(sys.argv[1]);cells=int(sys.argv[2]);R={}
    for H in (8,16,32,64,128):
        R[H]=run(H,n,cells);print(H,[(x['t'],2+x['trip']) for x in R[H]])
    # compression: constant power v (or hH+t) with constant weight
    for i in range(n):
        Hs=[H for H in (16,32,64,128) if len(R[H])>i]
        tab={}
        for H in Hs:
            q=R[H][i];LL=q['L'];
            Z=dict((-p,w) for w,p in [])
            Z={}
            P=mulpow(q['N'],-40,LL)
            for a in range(-40,41):
                Z[a]=bin(P).count('1');P=(P^(P<<1))&((1<<LL)-1)
            tab[H]=Z
        # row index of state in form j=uH+w: r relation
        const=[(tab[Hs[0]][a],a) for a in range(-40,41) if len({tab[H][a] for H in Hs})==1]
        print(i+1,'j',[R[H][i]['j'] for H in Hs],'k',[R[H][i]['k'] for H in Hs],'r',[R[H][i]['r'] for H in Hs],'const',sorted(const)[:4],'min',[min((w,a) for a,w in tab[H].items()) for H in Hs])
