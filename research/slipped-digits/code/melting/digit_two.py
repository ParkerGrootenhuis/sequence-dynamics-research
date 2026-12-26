"""NO_ENDLESS_WAIT.md, a wait whose first run has the digit 2: the table of the four cases.  [Finite]     python3 digit_two.py

By ChatGPT, as posted on pull request 129. It follows the two texts from c_(S-1) on for S = 8 to 99.
"""
from itertools import groupby
if not __debug__: raise RuntimeError('Assertions required')
def proof(s):
    # t=0 for phase A, t=1 for phase B
    d = [1,3]
    V = [[2, d[1-t], d[t]] for t in range(2)]
    for j in range(3,s+1):
        for t in (0,1):
            V[t].append(2 if j==3 else V[1-t][j-2])
    K=[[d[t]]+[2]*(s-3) for t in (0,1)]
    def groups(w):return [(a,len(list(g))) for a,g in groupby(w)]
    for t in (0,1):
        w=[z for i,c in enumerate(K[t],1) for z in (c,V[t][i])]
        h=groups(w)
        assert len(h)==s and [a for a,k in h]==V[1-t][1:]
    W=[[],[]]
    for i in range(s-1,s+6):
        for t in range(2):
            if i>s:V[t].append(groups(W[1-t])[i-s-1][0])
        count=[]
        for t in range(2):
            options=[]
            for c in (1,2,3):
                if c==3 and sum(K[t])%2:continue
                if i==s-1 and c==V[t][s-2]:continue
                h=groups(W[t]+[c,V[t][i]])
                target=[d[1-t]]+[2]*(s-3)
                if len(h)>len(target):raise ValueError((s,i))
                if all(k==target[j] or (j==len(h)-1 and k<target[j]) for j,(a,k) in enumerate(h)):
                    options.append(c)
            count.append(options)
        if not all(count):return i-s,count
        assert all(len(o)==1 for o in count)
        for t in (0,1):
            K[t].append(count[t][0])
            W[t]+=[count[t][0],V[t][i]]
    raise ValueError(s)
for s in range(8,100):
    offset,options=proof(s)
    assert offset == (1,-1,-1,5)[s%4]
    if s<12:print(s,offset,options)
print('checked slips 8 through 99')
