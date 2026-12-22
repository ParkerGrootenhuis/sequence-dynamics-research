from itertools import groupby
from collections import Counter
from pathlib import Path
import json,csv
ROOT=Path(__file__).resolve().parent
def step(s):
    return ''.join(str(n)*n+d for d,g in groupby(s) for n in [sum(1 for _ in g)])
def split(s):
    import re
    return re.split(r'(?<=0)(?=[1-9])',s)
def build():
    words=['10']; ids={'10':0}; edges=[]
    for w in words:
        parts=split(step(w)); assert all(p.endswith('0') for p in parts)
        for p in parts:
            if p not in ids: ids[p]=len(words); words.append(p)
        edges.append(dict(Counter(ids[p] for p in parts)))
        assert len(words)<=714
    assert len(words)==714
    return words,edges
if __name__=='__main__':
    words,edges=build()
    print('states',len(words),'maximum length',max(map(len,words)),'max multiplicity',max(max(x.values()) for x in edges))
    (ROOT/'grammar.json').write_text(json.dumps({'words':words,'edges':edges},separators=(',',':')))
    a=[0]*len(words); a[0]=1; seq=[]
    for n in range(2*len(words)+1):
        seq.append(sum(len(w)*x for w,x in zip(words,a)))
        b=[0]*len(words)
        for i,row in enumerate(edges):
            if a[i]:
                for j,v in row.items(): b[j]+=v*a[i]
        a=b
    (ROOT/'lengths.txt').write_text('\n'.join(map(str,[1]+seq))+'\n')
