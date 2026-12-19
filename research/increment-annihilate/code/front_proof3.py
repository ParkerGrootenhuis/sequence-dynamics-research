"""
Conditional proof search, version 3: keep the known prefix at exactly K digits.
When deaths shorten it, refill from the unknown side with every digit string allowed by proved
constraints (every 0 follows a 1; equal neighbours only as a birth run "11" directly followed by 0).
ASSUMPTION used: no wrap has its left survivor at depth >= K - r (r = largest refill needed),
i.e. no bridging kill reaches into the window from the unknown side, and no wrap-run appears in refilled digits.
Safety checked: leftmost digit always a singleton.  Usage: python3 front_proof3.py K
"""
import sys, subprocess
from collections import deque
exec(open('front_proof2.py').read().split('def main')[0])

def refills(prefix, need):
    """all ways to append `need` digits to prefix obeying the constraints"""
    res = []
    def rec(cur, k):
        if k == 0:
            res.append(tuple(cur)); return
        last = cur[-1]
        for d in range(10):
            if d == 0 and last != 1: continue
            if d == last:
                # only a birth run 11 is allowed; it must be followed by 0 (enforced next)
                if d != 1: continue
                if len(cur) >= 2 and cur[-2] == 1: continue   # no 111
            if len(cur) >= 2 and cur[-1] == 1 and cur[-2] == 1 and d != 0: continue
            rec(cur + [d], k - 1)
    rec(list(prefix), need)
    return res

def main():
    K = int(sys.argv[1])
    S = subprocess.run(['./states','1000000','1','1000000'],capture_output=True,text=True).stdout.split()[2]
    start = tuple(int(c) for c in S[:K])
    seen = {start}; q = deque([start]); bad = []; maxref = 0; wraps = 0
    while q:
        w = q.popleft()
        if w[0] == w[1]: bad.append(w)
        for col in (False, True):
            r = step(w, col)
            if r is None: continue
            nw, wrap = r
            wraps += wrap
            if not nw: bad.append(('EMPTY', w)); continue
            nw = nw[:K]
            # a trailing 11 needs its 0: treat "11" at the end as needing one more refill digit
            need = K - len(nw)
            if need == 0 and len(nw) >= 2 and nw[-1] == 1 and nw[-2] == 1:
                nw = nw[:-1]; need = 1
            maxref = max(maxref, need)
            for x in (refills(nw, need) if need > 0 else [nw]):
                if x not in seen:
                    seen.add(x); q.append(x)
                    if len(seen) > 6_000_000:
                        print('K=%d: too many states (%d), stopped; max refill so far %d' % (K, len(seen), maxref)); return
    print('K=%d: CLOSED, %d states; violations %d %s; max refill %d; internal wraps %d' % (K, len(seen), len(bad), bad[:2], maxref, wraps))
main()
