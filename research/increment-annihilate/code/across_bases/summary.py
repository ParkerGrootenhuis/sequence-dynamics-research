# Summary of the search: python3 summary.py 8
import glob,re,sys
from collections import Counter
B=sys.argv[1] if len(sys.argv)>1 else '8'
res={}
for f in glob.glob(f'results/b{B}_*.out'):
    t=open(f).read()
    m=re.search(r'RESULT.*',t)
    if m:res[f]=m.group(0)
for f in glob.glob(f'results/b{B}_*.ckpt'):
    t=open(f).read();m=re.search(r'^RESULT.*',t,re.M)
    if m:res[f.replace('.ckpt','.out')]=m.group(0)
C=Counter();slow=[];opn=[]
for r in res.values():
    if 'DIES' in r:C['died out']+=1
    elif 'CYCLE' in r:
        p=re.search(r'period=(divides )?(\d+)',r);C['cycle, period '+(p[1] or '')+p[2]]+=1
        slow.append((int(re.search(r'entered-by-step=(\d+)',r)[1]),re.search(r'seed=(\d+)',r)[1],p[2]))
    else:opn.append((int(re.search(r'steps=(\d+)',r)[1]),r))
print(f'base {B}: {len(res)} seeds with results')
for k,v in C.most_common():print(f'  {v:5d}  {k}')
print(f'  {len(opn):5d}  still open' + (f' (least run {min(o[0] for o in opn):.3g} steps)' if opn else ''))
for t,s,p in sorted(slow)[-5:]:print(f'  slowest: seed {s} entered a period-{p} cycle by step {t:.3g}')
