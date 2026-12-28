# How far away does a cell matter to Rule 30's centre cell? Python integers as rows; left = high bits.
import random
random.seed(1)
def step(x,mask): return ((x>>1)^(x|(x<<1)))&mask
# A. Random rows: flip one cell at distance d, does the centre differ after exactly k steps?
k=200; N=2*k+3; c=k+1; mask=(1<<N)-1; R=400
print('A. chance that flipping one cell changes the centre',k,'steps later (',R,'random rows each)')
for d in (200,150,100,75,60,50,40,30,20,10,0):
    res=[]
    for sgn in (1,-1):
        h=0
        for _ in range(R):
            x=random.getrandbits(N); y=x^(1<<(c+sgn*d))
            for _ in range(k): x=step(x,mask); y=step(y,mask)
            h+=(x^y)>>c&1
        res.append(h/R)
    print('  distance %3d: left %.2f  right %.2f'%(d,*res))
# B. Single black cell: keep only w columns on one side (white beyond). First wrong centre cell?
T=4000; N=2*T+5; c=T+2; full=(1<<N)-1
def column(mask):
    x=1<<c; o=[]
    for _ in range(T): o.append(x>>c&1); x=step(x,mask)
    return o
true=column(full)
print('B. single-cell start: first wrong centre cell when one side is cut to w columns (',T,'steps )')
for w in (5,10,20,50,100,200,400,800):
    left=full&((1<<(c+w+1))-1); right=full&~((1<<(c-w))-1); r=[]
    for m in (left,right):
        o=column(m); r.append(next((i for i in range(T) if o[i]!=true[i]),None))
    print('  w=%3d: left side cut -> step %s, right side cut -> step %s'%(w,*r))
