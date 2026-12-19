import subprocess, collections, sys
W=int(sys.argv[1]) if len(sys.argv)>1 else 12
names={('Sigma=10','period=7'):'A (Σ10, p7)',('Sigma=10','period=127'):'B (Σ10, p127)',
       ('Sigma=20','period=14'):'A+A (Σ20, p14)',('Sigma=20','period=254'):'B+B (Σ20, p254)',
       ('Sigma=20','period=1778'):'A+B (Σ20, p1778)',('Sigma=40','period=3556'):'Σ40, p3556',('Sigma=40','period=508'):'Σ40, p508'}
win=collections.defaultdict(set)   # window -> set of class names
ncry=collections.Counter()
for line in open('primall.txt'):
    s,p,r=line.split(); cls=names.get((s,p),s+' '+p); ncry[cls]+=1
    out=subprocess.run(['./cyc',r,'20000'],capture_output=True,text=True).stdout.split('\n')
    for st in [x for x in out[1:] if x]:
        rep=st*(W//len(st)+3)
        for i in range(len(st)): win[rep[i:i+W]].add(cls)
print("crystals per class:",dict(ncry)); print("distinct %d-digit crystal windows: %d"%(W,len(win))); cw=collections.Counter(k for v in win.values() for k in v); print("windows per class:",dict(cw))
for f in ('rows_early.txt','rows_late.txt'):
    tot=0; hits=collections.Counter(); uniq=collections.Counter(); anyhit=0
    for l in open(f):
        s=l.split()[2]
        for i in range(len(s)-W+1):
            tot+=1; c=win.get(s[i:i+W])
            if c:
                anyhit+=1
                for k in c: hits[k]+=1
                if len(c)==1: uniq[next(iter(c))]+=1
    print(f"\n{f}: {tot} windows, {anyhit} ({100*anyhit/tot:.3f}%) match some crystal")
    for k,v in hits.most_common(): print(f"   {k:20s} matches {v:7d} ({100*v/tot:.3f}% of windows)   matching only this class: {uniq[k]}")
