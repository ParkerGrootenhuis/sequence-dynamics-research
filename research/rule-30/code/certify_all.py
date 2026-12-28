# 1. Certify every period-4 case of the main table (walls.py: cells beyond m may do anything).
# 2. Read off the repeating columns, from the centre outwards, up to the first that shows no period 4 or 8.
import random
from collections import Counter,defaultdict
from multiprocessing import Pool
from walls import job,late
def rot(w): return min(w[i:]+w[:i] for i in range(len(w)))
def chain(a):
    c,r,f=a; T=3000; x=late(c,r,f,T); p=len(c); J=64; o=['']*J
    for t in range(T,T+960):
        for j in range(J): o[j]+=str(x>>j&1)
        x=((x<<1)|(c[(f+t)%p]=='1'))^(x|(x>>1))
    out=[]
    for h in o:
        q=next((q for q in (1,2,4,8) if h[q:]==h[:-q]),0)
        if not q: break
        out.append(rot(h[:q]))
    return tuple(out)
if __name__=='__main__':
    random.seed(30); tot=ok=0; blocks=Counter(); nxt=defaultdict(Counter); longest=0
    with Pool(8) as P:
        for c in ('0001','0011','0111'):
            A=[(c,r,f) for r in range(1<<11) for f in range(4)]+[(c,random.getrandbits(200),f) for _ in range(500) for f in range(4)]
            R=P.map(job,A,chunksize=16); good=[m for _,m,_ in R if m]; tot+=len(R); ok+=len(good)
            print(c,'cases',len(R),'certified',len(good),'cells needed:',sorted(Counter(good).items()),flush=True)
            for ch in P.map(chain,A[::8],chunksize=16):
                k=next((i for i,w in enumerate(ch) if len(w)==8),len(ch)); longest=max(longest,k)
                blocks[ch[k:]]+=1; full=(c,)+ch[:k]
                for u,v in zip(full,full[1:]): nxt[u][v]+=1
                nxt[full[-1]]['BLOCK']+=1
    print('TOTAL certified',ok,'of',tot)
    print('most columns before a block:',longest)
    print('what stands right of each column (up to rotation):')
    for u in nxt: print('  ',u,dict(nxt[u]))
    print('distinct blocks:',len(blocks))
    for b,n in blocks.most_common(8): print('  ',n,'width',len(b),' '.join(b))
