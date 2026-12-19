"""Run with Python 3.10 or later. No third-party packages or optimizer needed.
The first digit is 1 or 2. The rest of each key lists lengths from left
to right. The reported rate bound holds for the accumulated ratio and
for the ordinary limit if it exists. See proof.md for the argument.
"""
from pathlib import Path
from fractions import Fraction
from collections import deque


def check(ok):
    if not ok:
        raise ArithmeticError('certificate failed')


def changed(d, u):
    """Update the existing runs, assuming no incoming bit from the right."""
    return tuple(1 + (v == digit) + (i+1 < len(u) and u[i+1] == digit)
                 for i, v in enumerate(u)
                 for digit in (1+(d-1+i)%2,))


def cover(width=12, target=10):
    words=set()
    def record(d,u):
        for i in range(len(u)-target+1):
            words.add((1+(d-1+i)%2, u[i:i+target]))

    d,u=1,(1,)
    while len(u)<width:
        record(d,u)
        grows=u[0]==3-d
        u=changed(d,u)
        if grows:
            d,u=3-d,(1,)+u
    check(len(u)==width)
    # Flag 1 indicates possibly present, 2 possibly a prefix, 4 a suffix.
    flags={}
    queue=deque()
    def add(key,bits):
        old=flags.get(key,0)
        if old|bits!=old:
            flags[key]=old|bits
            queue.append(key)
    def transfer(key,r):
        d,u=key
        v=changed(d,u)
        if r==1+(d+width-2)%2:
            v=v[:-1]+(v[-1]+1,)
        keep=(flags[key]&2) if u[0]!=3-d else 0
        add((d,v),1|keep)

    add((d,u),7)
    while queue:
        key=queue.popleft()
        d,u=key
        v=changed(d,u)
        if flags[key]&4:
            add((d,v),5)
            transfer(key,0)
        if flags[key]&2 and u[0]==3-d:
            add((3-d,(1,)+v[:-1]),3)
        for r in (1,2,3):
            if (3-d,u[1:]+(r,)) in flags:
                transfer(key,r)
            left=(3-d,(r,)+u[:-1])
            if left in flags:
                transfer(left,u[-1])

    for d,u in flags:
        record(d,u)
    print('Width-12 enclosure:',len(flags),'Projected width-10 enclosure:',len(words))
    check(len(flags)==27608 and len(words)==6910)
    return words


def code(d,u):
    x=d-1
    for v in u:
        x=3*x+v-1
    return x


BAD=tuple(map(int,'22122232211222322131')) # begins with a run of twos


def penalty(d,u):
    """Count a start positively, a failed extension negatively."""
    g=int(d==2 and u==BAD[:10])
    for j in range(1,11):
        if d==2-j%2 and u[:9]==BAD[j:j+9] and u[9]!=BAD[j+9]:
            g-=1
    return g


def certificate(words):
    path=Path(__file__).with_name('potential.txt')
    with path.open() as f:
        scale=int(next(f))
        data={}
        for line in f:
            key,s,t=map(int,line.split())
            data[key]=(s,t)
    check(scale>0)
    tight=0
    for d,u in words:
        s,t=data[code(d,u[:-1])]
        r,_=data[code(3-d,u[1:])]
        _,b=data[code(d,changed(d,u)[:-1])]
        gap=scale*(87-47*u[0]+2*penalty(d,u))-(s-r+t-b)
        check(gap>=0)
        tight+=gap==0
    print('Verified',len(words),'integer inequalities;',tight,'tight.')


def exhibit(words):
    for p,shift,mean in [
        ('3122122311',2,Fraction(9,5)),
        ('1122232211222322131223221312232213121232131212321312122123121221231212212222122122221221222322',
         38,Fraction(87,47))]:
        a=tuple(map(int,p))
        check(len(a)%2==0 and shift%2==0)
        check(Fraction(sum(a),len(a))==mean)
        check(changed(1,a+a[:1])[:-1]==a[shift:]+a[:shift])
        phases=[(1+j%2,(a+a)[j:j+10]) for j in range(len(a))]
        check(set(phases)<=words)
        check(sum(penalty(d,u) for d,u in phases)==0)
        print('Cyclic witness:',len(a),'runs,',sum(a),'digits, mean',mean)


if __name__=='__main__':
    allowed=cover()
    certificate(allowed)
    exhibit(allowed)
