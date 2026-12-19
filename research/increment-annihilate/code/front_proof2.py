"""
Conditional proof search: the leftmost digit is never erased.

Abstract state: the known prefix W of S_n, starting at the true left end. Its last digit B is the
"boundary"; everything to the right of B is unknown.

What the unknown material can do to the prefix (each item is a proved fact about the rule):
  * Children of unknown digits are born to the left of their parents, i.e. to the right of B,
    so they never enter the prefix directly.
  * B can be erased from its right only by
      (a) a birth collision: B is 0 and its right neighbour R is a lone 9 that fires
          (B -> 1, child 1, R -> 0; the pair "11" is erased next step), or
      (b) a bridging kill, which is always a wrap.
  * Every other digit of the prefix has both neighbours known, so its fate is computed exactly.

ASSUMPTION (the only unproved input): (b) never happens to B, i.e. no wrap has its left survivor at
the boundary. The window is capped at KMAX digits (truncation only forgets information, so it is
sound); we report the smallest window length reached, which is the depth at which the assumption
is actually used.

If the reachable set closes with the leftmost digit always a singleton (W[0] != W[1]), then:
  "the leftmost digit is never erased, unless a wrap with left survivor at depth >= (min window) occurs".
Usage: python3 front_proof.py KMAX
"""
import sys
from collections import deque

def step(w, collide):
    """w: tuple of digits (known prefix, last = boundary B). collide: adversary chooses (a).
    Returns (new_prefix, internal_wrap_flag) or None if the choice is not allowed."""
    m = len(w)
    B = w[-1]
    if collide and B != 0:
        return None
    keep = []
    for i in range(m):
        left = w[i - 1] if i > 0 else None
        if i < m - 1:
            right = w[i + 1]
            keep.append(w[i] != left and w[i] != right)
        else:
            keep.append(w[i] != left)          # B: right side handled by the assumption / choice
    # internal wrap detection: merged gap sums across erased stretches strictly inside the prefix
    wrap = False
    prev = None
    for i in range(m):
        if keep[i]:
            if prev is not None and i - prev > 1:
                s = sum((w[q] - w[q + 1]) % 10 for q in range(prev, i))
                if s >= 10:
                    wrap = True
            prev = i
    out = []
    for i in range(m):
        if not keep[i]:
            continue
        d = w[i]
        if i == m - 1 and collide:
            out += [1, 1, 0]                    # B -> 1, R's child 1, R -> 0 ; R becomes the boundary
        elif d == 9:
            out += [1, 0]
        else:
            out.append(d + 1)
    if not keep[m - 1]:
        # B erased by a run with its LEFT neighbour (fully known): then the next known survivor's
        # right side is unknown territory; the new boundary is the last surviving known digit.
        pass
    return tuple(out), wrap

def main():
    KMAX = int(sys.argv[1])
    import subprocess
    S=subprocess.run(['./states','1000000','1','1000000'],capture_output=True,text=True).stdout.split()[2]
    start = tuple(int(c) for c in S[:KMAX])
    seen = {start}
    q = deque([start])
    minlen = 10**9
    bad = []
    wraps = 0
    while q:
        w = q.popleft()
        if len(w) >= 2 and w[0] == w[1]:
            bad.append(w)
        for collide in (False, True):
            r = step(w, collide)
            if r is None:
                continue
            nw, wrap = r
            if wrap:
                wraps += 1
            if not nw:
                bad.append(('EMPTY', w))
                continue
            nw = nw[:KMAX]
            if nw not in seen:
                seen.add(nw)
                q.append(nw)
                if len(seen) % 500000 == 0:
                    print('  states', len(seen), file=sys.stderr, flush=True)
                if len(seen) > 8_000_000:
                    print('KMAX=%d: too many states, stopped' % KMAX)
                    return
    lens = [len(w) for w in seen]
    long_states = [w for w in seen if len(w) == KMAX]
    print('KMAX=%d: closed set of %d prefix states' % (KMAX, len(seen)))
    print('  violations (leftmost digit in a run, or empty):', len(bad), bad[:3])
    print('  internal wraps seen:', wraps)
    # depth at which the assumption is used = length of windows that are NOT at the cap
    print('  window lengths: min %d, states below cap: %d' % (min(lens), sum(1 for x in lens if x < KMAX)))

main()
