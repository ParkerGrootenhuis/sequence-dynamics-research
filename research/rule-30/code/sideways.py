# Choose the centre column and a finite right side; which left side of the starting row does Rule 30 need?
# new = left XOR (centre OR right), so left(t) = centre(t+1) XOR (centre(t) OR right(t)).
# A real finite starting row would need the left side to be white (0) from some place on.
# Usage: sideways.py [T] [PMAX] [RIGHTBITS]
import sys
T,PM,RB=[int(a) for a in (sys.argv[1:]+['1200','6','5'][len(sys.argv)-1:])]
def right_column(c,r):
    # r: bit i = cell i+1. Returns column 1 as an integer, bit t = time t.
    x=r; o=0
    for t in range(T):
        o|=(x&1)<<t
        x=((x<<1)|(c>>t&1))^(x|(x>>1))
    return o
def left_row(c,r):
    a,b=c,right_column(c,r); row=[]
    for m in range(1,T):
        n=T-m; a,b=((a>>1)^(a|b))&((1<<n)-1),a
        row.append(a&1)
    return row
def true_column():
    x=1<<(T+1); c=0
    for t in range(T): c|=(x>>(T+1)&1)<<t; x=(x>>1)^(x|(x<<1))
    return c
assert not any(left_row(true_column(),0)); print('check: the true centre column gives an all-white left side')
def period(s):
    h=s[len(s)//2:]
    return next((p for p in range(1,len(h)//3) if h[p:]==h[:-p]),None)
def run0(s):
    b=k=0
    for x in s: k=0 if x else k+1; b=max(b,k)
    return b
print('T',T,' right sides: all 2^%d'%RB)
print('column : left sides that end white / end periodic (periods) / no period seen ; longest white run ; share black')
for p in range(1,PM+1):
    for v in range(1<<p):
        w=[v>>(p-1-i)&1 for i in range(p)]
        if any(p%q==0 and w==w[:q]*(p//q) for q in range(1,p)): continue
        c=sum(w[t%p]<<t for t in range(T))
        white=none=0; pers=set(); lr=0; dens=0; per=0
        for r in range(1<<RB):
            s=left_row(c,r); q=period(s); h=s[len(s)//2:]
            if not any(h): white+=1
            elif q: per+=1; pers.add(q)
            else: none+=1
            lr=max(lr,run0(s)); dens+=sum(h)/len(h)
        print(''.join(map(str,w)).ljust(PM),':',white,'/',per,sorted(pers)[:6],'/',none,'; run',lr,'; %.2f'%(dens/(1<<RB)),flush=True)
