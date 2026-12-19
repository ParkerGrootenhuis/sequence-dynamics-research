"""
Computer-assisted proof attempt: the orbit of "1" never dies.

Abstract states:
  ('S', s)  : the whole current string is exactly s (len(s) < K)
  ('W', w)  : the current string starts with w (len(w) == K); what follows is
              ANY digit string (possibly empty) obeying the 0-rule
              (every 0 is immediately preceded by 1 -- Theorem 2(a), valid for n >= 1).
Successors are computed soundly: every concrete string represented by a state
maps under F to a string represented by one of the successor states.
If the reachable abstract set is finite and contains no ('S','') the orbit never dies.
We also check the stronger property: in every W state, w[0] != w[1]
(the leftmost digit is a singleton, hence survives).
Usage: python3 prefix_proof.py K
"""
import sys
from collections import deque

def F(s):
    out = []
    i, L = 0, len(s)
    while i < L:
        j = i
        while j < L and s[j] == s[i]:
            j += 1
        if j - i == 1:
            out.append('10' if s[i] == '9' else chr(ord(s[i]) + 1))
        i = j
    return ''.join(out)

def known_output(s):
    """Output of positions 0..len(s)-2 of s (their fates are determined; the
    last position's fate depends on the next, unknown, character)."""
    out = []
    L = len(s)
    for i in range(L - 1):
        left = s[i - 1] if i > 0 else None
        if s[i] == left or s[i] == s[i + 1]:
            continue
        out.append('10' if s[i] == '9' else chr(ord(s[i]) + 1))
    return ''.join(out)

def successors(state, K, m=3, k0=2):
    kind, w = state
    if kind == 'S':
        t = F(w)
        return {('W', t[:K]) if len(t) >= K else ('S', t)}
    res = set()
    stack = ['']
    while stack:
        c = stack.pop()
        s = w + c
        t = F(s)                                   # string ends right here
        res.add(('W', t[:K]) if len(t) >= K else ('S', t))
        o = known_output(s)                        # more characters follow
        if len(o) >= K or (len(c) == m and len(o) >= k0):
            res.add(('W', o[:K]))
            continue
        if len(c) == m:
            raise RuntimeError('window collapsed: ' + w + ' + ' + c)
        for d in '0123456789':
            if d == '0' and s[-1] != '1':
                continue
            stack.append(c + d)
    return res

def main():
    K = int(sys.argv[1])
    start = ('S', '1')
    seen = {start}
    q = deque([start])
    bad = []
    while q:
        st = q.popleft()
        if st == ('S', ''):
            bad.append('DEATH')
        if st[0] == 'W' and (len(st[1]) < 2 or st[1][0] == st[1][1]):
            bad.append(st)
        for nx in successors(st, K):
            if nx not in seen:
                seen.add(nx)
                q.append(nx)
                if len(seen) % 200000 == 0:
                    print('states so far', len(seen), file=sys.stderr)
                if len(seen) > 5_000_000:
                    print('K=%d: abstraction blew up (>5M states)' % K)
                    return
    W = sum(1 for s in seen if s[0] == 'W')
    print('K=%d: closed abstract set, %d states (%d windows, %d exact short strings)' % (K, len(seen), W, len(seen) - W))
    print('violations (death or w[0]==w[1]):', bad[:5], len(bad))

main()
