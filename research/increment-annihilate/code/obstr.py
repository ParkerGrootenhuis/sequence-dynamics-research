import random,subprocess,sys
random.seed(5)
Wsets={l:set(x.strip() for x in open(f'W{l}.txt')) for l in (6,7,8)}
pats={}
for tr in range(300):
    n=random.choice([12,20,30,40])
    s=[]
    while len(s)<n:
        d=random.choice('0123456789')
        if s and s[-1]==d: continue
        s.append(d)
    try:
        out=subprocess.run(['./cyc',''.join(s),'100000'],capture_output=True,text=True,timeout=60).stdout.split('\n')
    except subprocess.TimeoutExpired: continue
    if out[0].startswith('PERIOD'):
        states=[x for x in out[1:] if x]
        key=min(states,key=lambda z:(len(z),z))
        pats.setdefault(key,(out[0],states))
print(len(pats),'distinct wrap-free cyclic orbits',flush=True)
res=[]
for key,(hdr,states) in pats.items():
    ok={}
    for l,W in Wsets.items():
        good=True
        for st in states:
            rep=st*(l//len(st)+3)
            if any(rep[i:i+l] not in W for i in range(len(st))): good=False;break
        ok[l]=good
    res.append((max([l for l in ok if ok[l]],default=0),hdr,states[0]))
res.sort(key=lambda r:-r[0])
from collections import Counter
print('max window length fully inside orbit windows:',Counter(r[0] for r in res))
for r in res[:6]: print(r[0],r[1][:60],'| state',r[2][:50])
