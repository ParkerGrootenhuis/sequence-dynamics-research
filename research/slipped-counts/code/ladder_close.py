"""Close the ladder with all error terms. See ../LADDER.md.   python3 ladder_close.py [r1 r2]

Reads ../data/ladder: feed.json (ladder_feed.py), rungs.json (limit_ladder.py), links_counts, links_digits (ladder_links.cpp). r1: allowed distance of the average of two steady states from the stored numbers, on words of
up to 13 counts and 14 digits (and for the growth); r2: the same on words of 14 counts and 15, 16 digits."""
import json,os,sys
DATA=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data','ladder')
rd=lambda f:open(os.path.join(DATA,f))
r1=float(sys.argv[1]) if len(sys.argv)>1 else 1e-5;r2=float(sys.argv[2]) if len(sys.argv)>2 else 2e-2
F=json.load(rd('feed.json'));lam=1.265410303807134-r1
g={};q={};h={};U1={};U2={}
for f in('links_counts','links_digits'):
    for l in rd(f):
        t=l.split()
        if t[0]=='C':g.setdefault(int(t[1]),{})[int(t[2])]=float(t[3]);q.setdefault(int(t[1]),{})[int(t[2])]=float(t[4])
        elif t[0]=='V':h.setdefault(int(t[1]),{})[int(t[2])]=float(t[3])
        else:(U1 if t[0]=='U1' else U2)[int(t[1])]=float(t[2])
# an input word allows at most two starts, so a change of the other law by r changes a link by at most 2r/growth
up=lambda x,far:x*(1+2*r1)+2*(r2 if far else r1)/lam+1e-9 if x>0 else 0.
# j counts are met by digits of length j+1 (j-1 if n=j-1: only old digits at both ends); m digits by m-1 counts
G=lambda n,j:up(g.get(n,{}).get(j,0),(j-1 if j==n+1 else j+1)>14)
Qd=lambda n,j:up(q.get(n,{}).get(j,0),j+1>14)
H=lambda n,m:up(h.get(n,{}).get(m,0),m-1>13)
inv,res,nA,nE,nR=(F[k] for k in('inv','res','nA','nE','nR'))
gA=12*r1/lam+r1/lam*nA*1.01+1e-9;gE=12*r1/lam+r1/lam*nE*1.01+1e-9;rho=inv*res+inv/(1-inv*gA)*(gA*(nR+inv*res)+gE)
print('allowed distance r1=%.0e r2=%.0e; error of the elimination %.1e'%(r1,r2,rho))
def feed(n):
    x=F['feed'][str(n)];e=lambda norm:norm*rho+(8*r1/lam+r1/lam*norm)*(nR+rho)+1e-9
    return x['counts']+e(x['normC']),x['digits']+e(x['normV'])
rungs=json.load(rd('rungs.json'))          # proved: |D_n|<=c_n|dC_(n+1)|, n=3..8, valid within r1
a9=max(F['short']['9'])+rho;ab={9:a9}
for n in range(8,2,-1):ab[n]=min(max(F['short'][str(n)])+rho,(rungs[str(n)]+.01)*ab[n+1])
def scal(n,X):return sum(up(v,False)*ab[max(j,3)] for j,v in X.get(n,{}).items() if j<=9)+sum(up(v,False)*ab[max(m,3)] for m,v in h.get(n,{}).items() if m<=9)+2*ab[3]
c={};d={}
for n in range(10,16):
    a={n:1.};b={}
    for j in range(n-1,9,-1):a[j]=c[j]*a[j+1];b[j]=d[j]*a[j+1]
    lc,lv=feed(n) if str(n) in F['feed'] else (scal(n,g),scal(n,q))
    sa=lc*a[10]+sum(G(n,j)*a[j] for j in range(10,n+1))+sum(H(n,m)*b[m] for m in range(10,n))
    sb=lv*a[10]+sum(Qd(n,j)*a[j] for j in range(10,n+1))+sum(H(n,m)*b[m] for m in range(10,n))
    hn=H(n,n);bn=sb/(1-hn);tot=sa+hn*bn;e=G(n,n+1) if n+1 in g[n] else G(n-1,n)
    assert tot<1,(n,tot)
    c[n]=e/(1-tot);d[n]=bn*c[n]
    print('rung',n,'feed %.4f input %.4f => counts %.4f digits %.4f'%(tot,e,c[n],d[n]))
# all n>=16 at once: if c_(n-1)<=C and d_(n-1)<=D then c_n<=C and d_n<=D
C,D=.10,.03;assert c[15]<=C and d[15]<=D;e=up(g[13][14],False)           # chance of no insertion falls with the length: use the 12-gap value
u1=up(U1[13],False);u2=up(U2[12],False)          # n counts: 13 inner gaps suffice; n digits: 12
s=2/lam*(C+D)+2*ab[3]*C;bb=s/(1-u2);tot=s+u1+u2*bb
C2,D2=e/(1-tot),bb*e/(1-tot);ok=tot<1 and C2<=C and D2<=D
print('n>=16: feed %.4f, input %.4f => counts %.4f (needs <= %.4f), digits %.4f (needs <= %.4f)'%(tot,e,C2,C,D2,D))
print('LADDER COMPLETE' if ok else 'tail does not close')
sys.exit(not ok)
