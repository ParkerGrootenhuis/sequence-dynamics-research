"""Check all outputs and test the forward/backward rule independently."""
import io,tokenize,zlib,json
from pathlib import Path
from collections import Counter
from itertools import combinations
from audit import solve,orbit,matrix
import numpy as np
D=Path(__file__).resolve().parent
def load(name):return json.loads((D/name).read_text())
def score(name):
    src=(D/(name+'.py')).read_bytes()
    ctx={}
    exec(src,ctx)
    toks=list(tokenize.generate_tokens(io.StringIO(src.decode()).readline))
    ts=sum(t.type not in (tokenize.INDENT,tokenize.DEDENT,tokenize.COMMENT,tokenize.NEWLINE,tokenize.NL,tokenize.ENDMARKER) for t in toks)
    n,L,g=ctx['result']
    assert n==11 and len(L)==67 and g is None
    return (ts,len(src),len(zlib.compress(src,9)),sum(map(len,L))),L
def lift(w):
    return tuple(t for x in w for t in ((x,0) if x>0 else (0,-x)))
def rotate(w):
    return min(w[i:]+w[:i] for i in range(len(w)))
def rename(w):
    def label(i):
        a,b=divmod(abs(i)-1,4)
        return (1 if i>0 else -1)*(a+1+3*b)
    return tuple(map(label,w))
def normalize(w):
    w=tuple(abs(i) if abs(i)>3 else i for i in w)
    return min(rotate(w),rotate(tuple(-x if abs(x)<=3 else x for x in reversed(w))))
old=load('classic_direct.json')['relators']
new=load('short_direct.json')['relators']
assert old[:-1]==new[:-1]
def equivalent(w):
    return min(rotate(w),rotate(tuple(-x for x in reversed(w))))
base=Counter(equivalent(rename(w)) for w in old[:-1])
scores={}
for name in ['standard','minimal','order','discovery','feedback','drift']:
    scoreline,L=score(name)
    assert Counter(map(equivalent,L[:-1]))==base
    if name in ('standard','minimal'):
        assert normalize(L[-1])==normalize(rename((old if name=='standard' else new)[-1]))
    if name=='order':
        comparison=L
        (D/'monster.json').write_text(json.dumps(dict(rank=11,relators=L),indent=1)+'\n')
    if name in ('feedback','discovery','order'):assert L==comparison
    if name=='drift':assert normalize(L[-1])==normalize(comparison[-1])
    print(name,scoreline)
    scores[name]=scoreline
(D/'scores.json').write_text(json.dumps(scores,indent=2)+'\n')
target=orbit(solve(matrix(range(7)),(0,1,4,0,2,5,0,3,6))[2][:-1])
target|={tuple(-x for x in f) for f in target}
def test(b,j):
    A=np.array([[2 if i==l else -int(min(i,l)==max(0,max(i,l)-b)) for l in range(j+1)] for i in range(j+1)])
    w=tuple(range(1,j+1))+tuple(range(-1,-j-1,-1))
    k,g,f=solve(A,lift(w))
    return k,g,f
for b in (1,2,3):
    trials=[test(b,j)[:2] for j in range(1,12 if b<3 else 7)]
    print('width',b,'period and shift gcd',trials)
    assert not any(g for k,g in trials[:(-1 if b==3 else None)])
k,g,f=test(3,6)
assert k==5 and g==3 and f[:-1] in target
print('comparison shear',f)
assert test(4,4)[:2]==(2,4)
print('single-layer control',test(4,4))
assert all(test(i,2*i)[1]==0 for i in [1,2])
assert len(load('search.json')['winners'])==384
print('all checks passed')
from itertools import permutations
tests=Counter()
for p in permutations(range(1,7)):
    k,g,f=solve(matrix(range(7)),lift(p+tuple(-i for i in p)))
    if g==3:assert f[:-1] in target
    tests[set(p[:3])=={1,2,3},k,g]+=1
assert tests=={(True,5,3):36,(False,5,3):252,(False,3,1):432}
print('permutation controls',tests)
