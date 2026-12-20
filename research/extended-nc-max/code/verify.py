"""Extended NC Max from seed 1. Run python3 code/verify.py without -O."""
import re
from functools import lru_cache
from itertools import groupby
if not __debug__:
    raise RuntimeError("Assertions required")

def step(w, L, R, cut=False):
    runs = [(v, len(list(g))) for v,g in groupby(w)]
    sizes = [k for _,k in runs] + ([3] if cut else [])
    return ''.join(str(max(sizes[max(0,i-L):i+R+1])) + v
                   for i,(v,_) in enumerate(runs))

def graph(L,R):
    assert L >= 1
    states = [('1',False)]
    edges = []
    for w,cut in states:
        assert len(states) < 100 and len(w) < 100
        out = step(w,L,R,cut)
        # Saturation test. len(w)+1 reaches every run and the boundary.
        for a in ({L,len(w)+1} if L==6 else [L]):
            for b in ({R,len(w)+1} if R==9 else [R]):
                assert step(w,a,b,cut)==out
        parts = re.split('(?<=.)(?=333.)',out)
        children = []
        for i,p in enumerate(parts):
            state = (p, bool(R and (cut or i+1<len(parts))))
            if state not in states:
                states.append(state)
            children.append(states.index(state))
        edges.append(children)
    return states,edges

def classify(G):
    reach = [set(g) for g in G]
    for k in range(len(G)):
        for row in reach:
            if k in row:
                row.update(reach[k])
    cycles = [tuple(j for j in sorted(row) if i in reach[j])
              for i,row in enumerate(reach)]
    branching = [c for c in set(cycles) if c and
                 sum(j in c for i in c for j in G[i]) != len(c)]
    if branching:
        c, = branching
        assert len(c)==20
        v = [dict.fromkeys(c,1)]
        for _ in range(15):
            v.append({i:sum(v[-1].get(j,0) for j in G[i]) for i in c})
        assert all(v[15][i]==v[10][i]+v[5][i]+1 for i in c)
        return 'E'
    @lru_cache(None)
    def height(i):
        c = cycles[i]
        return bool(c) + max((height(j) for k in c or [i]
                              for j in G[k] if j not in c),default=0)
    return 'FLQC'[height(0)-1]

def direct(w,L,R):
    # Independent whole-word update with a moving window of run indices.
    starts = [0]+[i for i in range(1,len(w)) if w[i]!=w[i-1]]+[len(w)]
    out = []
    for i in range(len(starts)-1):
        count = max(starts[j+1]-starts[j] for j in range(i-L,i+R+1)
                    if 0<=j<len(starts)-1)
        out.extend([str(count),w[starts[i]]])
    return ''.join(out)

def check(L,R):
    S,G = graph(L,R)
    kind = classify(G)
    w,ids = '1',[0]
    for t in range(21):
        assert ''.join(S[i][0] for i in ids)==w
        if t==20 and kind=='F':
            assert direct(w,L,R)==w and len(w)=={3:48,4:52,5:44,6:36}[L]
        w = direct(w,L,R)
        ids = [j for i in ids for j in G[i]]
    if (L,R) in [(2,0),(2,2)]:
        v = [len(w) for w,_ in S]
        N = []
        for _ in range(1001):
            N.append(v[0])
            v = [sum(v[j] for j in g) for g in G]
        if R==0:
            assert len(S)==26
            assert all(6*N[t]==t*t+10*t+[36,37,36,33,40,33][t%6]
                       for t in range(14,1001))
            assert N[13]==58
            assert all(N[t+6]-N[t]==2*t+16 for t in range(14,995))
        else:
            assert len(S)==20
            assert N[13]-N[8]!=48
            assert all(N[t+5]-N[t]==48 for t in range(9,996))
        print((L,R),len(S),'states. N(100), N(1000)',N[100],N[1000])
    return kind

print("Rows L = 0 through 6+, columns R = 0 through 9+. T means two-cycle.")
print(0,"EEELTTTTTT")
for L,expected in enumerate(['?CLLLLLLLL','QELLLLLLLL']+['LLFFFFFFFF']*4,1):
    row = ''.join('?' if (L,R)==(1,0) else check(L,R) for R in range(10))
    assert row==expected
    print(L,row.replace('?','E'))

# A protected interior occurs inside the image of any occurrence.
def interior(w,L,R):
    a = [(v,len(list(g))) for v,g in groupby(w)]
    b = [k for v,k in a]
    return ''.join(str(max(b[i-L:i+R+1])) + a[i][0]
                   for i in range(L+1,len(a)-R-1))

def duplicate(L,R,t,start,steps,copies):
    w = '1'
    for _ in range(t):
        w = step(w,L,R)
    x = w[start:start+24]
    assert len(x)==24
    y = x
    for _ in range(steps):
        y = interior(y,L,R)
    assert y.count(x)>=copies  # nonoverlapping
    print((L,R),x,steps,y.count(x),'copies')

duplicate(0,0,16,0,13,2)
duplicate(1,0,15,0,10,2)
duplicate(0,1,16,5,10,2)
duplicate(0,2,19,20,30,3)

for r,t,n in [(4,15,90),(5,8,26),(6,8,26)]:
    w = '1'
    seen = {}
    for i in range(t+2):
        assert w not in seen
        seen[w]=i
        if i>=t:
            assert len(w)==n
        v = step(w,0,r)
        if r==6:
            assert v==step(w,0,len(w)+1)
        w=v
    assert seen[w]==t
    print((0,r),'period two from',t,'length',n)

# Right radius 3. Track eight insertion sites over one full period.
words = ['1']
for _ in range(212):
    words.append(step(words[-1],0,3))
assert len(words[53])-len(words[25]) != 848
assert all(len(words[t+28])-len(words[t])==848 for t in range(26,184))
x,y = words[184],words[212]
sites = [52,510,1182,2236,2900,3954,4378,4822]
sizes = [16,128,168,112,168,112,16,128]
assert sum(sizes)==848
delta = last = 0
for p,k in zip(sites,sizes):
    assert last<p and x[last:p]==y[last+delta:p+delta]
    block = y[p+delta:p+delta+k]
    assert re.fullmatch(r'(333[12])+',block) and len(block)==k
    q = p
    for i in range(184,213):
        w = words[i]
        assert 0<q<len(w)-3 and w[q-1]!='3' and w[q:q+3]=='333'
        if i<212:
            q = 2*sum(1 for _ in groupby(w[:q]))
    assert q in (p+delta,p+delta+k)
    print('insertion',p,k,'lands at',q)
    last,delta = p,delta+k
assert x[last:]==y[last+delta:]
print('All checks passed for every pair of finite nonnegative radii.')
