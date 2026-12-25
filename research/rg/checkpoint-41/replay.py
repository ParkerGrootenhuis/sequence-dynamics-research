"""Independent exact literal replay of all affine leaves with integer witnesses."""
import random,json
from math import gcd
from functools import reduce
from collections import Counter
from symbolic_overlap import BASE,N
from event_tail import step

def ev(b,u):return sum(x*y for x,y in zip(b,u+(1,)))
def enc(w,u):return tuple(s*ev(b,u) for s,b in w)
def witness(row,rng):
    for trial in range(2000):
        offset=(0,10**20,10**100)[trial%3]
        u=[offset+rng.randrange(80) for _ in range(N)]
        for b in reversed(row['eq']):
            p=next(i for i,x in enumerate(b) if x)
            num=-b[-1]-sum(b[j]*u[j] for j in range(p+1,N))
            if num%b[p] or num//b[p]<0:break
            u[p]=num//b[p]
        else:
            u=tuple(u)
            if all(ev(b,u)==0 for b in row['eq']) and all(ev(b,u)!=0 for b in row['ne']):return u

def run():
    rows=json.load(open('triple_leaves.json'));rng=random.Random(4001);stats=Counter();miss=[];witnesses=[]
    for i,row in enumerate(rows):
        u=witness(row,rng)
        if u is None:miss.append(i);continue
        witnesses.append((i,u))
        for offset in (0,10**100):
            # Shift is attempted only when it preserves every affine constraint.
            v=tuple(x+offset for x in u)
            if not all(ev(b,v)==0 for b in row['eq']) or not all(ev(b,v)!=0 for b in row['ne']):continue
            w=(-10**210,1,15)+enc(row['trace'][0],v)+(1,15,-10**210-1)
            for t,expected in enumerate(row['trace']):
                assert w[3:-3]==enc(expected,v),(i,t,w,enc(expected,v))
                assert w[1:3]==(1,15-t) and w[-3:-1]==(1,15-t)
                if t<row['t']:w=step(w);stats['literal_steps']+=1
            stats['assignments']+=1
            if max(v)>10**90:stats['large_assignments']+=1
        stats['leaves']+=1
    for i in miss:
        # Every unwitnessed overapproximation branch has an equation whose
        # variable coefficients share a divisor not dividing its constant.
        assert any((g:=reduce(gcd,map(abs,b[:-1]),0)) and b[-1]%g for b in rows[i]['eq']),i
    print('PASS',dict(stats),'integer-infeasible leaves (divisibility certificate)',miss)
    json.dump(witnesses,open('triple_witnesses.json','w'),separators=(',',':'))
if __name__=='__main__':run()
