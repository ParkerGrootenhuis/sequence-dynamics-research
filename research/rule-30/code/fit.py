# Step ratios, and shortest linear recurrence (Berlekamp-Massey mod p) of each column.
import sys
P=2**61-1
def bm(s):
    C=[1];B=[1];L=0;m=1;b=1
    for i in range(len(s)):
        d=sum(C[j]*s[i-j] for j in range(min(L,len(C)-1)+1))%P
        if d==0: m+=1; continue
        T=C[:]; q=d*pow(b,-1,P)%P
        C+= [0]*(len(B)+m-len(C))
        for j,x in enumerate(B): C[j+m]=(C[j+m]-q*x)%P
        if 2*L<=i: L=i+1-L;B=T;b=d;m=1
        else: m+=1
    return L
rows=[list(map(int,l.split())) for l in open(sys.argv[1]).read().splitlines()[2:]]
for name,j in (('terms',2),('LR',4),('RL',5),('IN',6),('OUT',7)):
    s=[r[j] for r in rows]
    print(name,'ratios',*['%.3f'%(y/x) for x,y in zip(s,s[1:])])
    for skip in range(4):
        t=s[skip:]; L=bm(t)
        print('   skip',skip,'recurrence order',L,'of',len(t),'terms', 'REAL?' if 2*L<len(t)-1 else 'none found')
