"""
Find a block language closed under F, starting from blocks seen on the orbit of "1".

Lang(A): finite strings S such that every length-l window of "^S$" is in A
(or "^S$" itself is in A when it is shorter than l).
F is a radius-1 local rule with variable-length output, so the output windows of
F(S) can be enumerated exactly by walking the product of (input tail, output tail).
Each pass adds every output window not yet in A; stop at a fixed point.
At the fixed point F(Lang(A)) is contained in Lang(A)  (a proof, by exhaustion).
Usage: python3 sft_iter.py blocks_file l
"""
import sys
from collections import deque

def out_of(left, x, right):
    if x == left or x == right:
        return ''
    return '10' if x == '9' else chr(ord(x) + 1)

def check(A, l):
    """Return the set of output windows (length l, or whole short words) not in A."""
    full = {a for a in A if len(a) == l}
    short = {a for a in A if len(a) < l}
    pref = set()
    for a in A:
        for k in range(1, len(a) + 1):
            pref.add(a[:k])
    BAD = set()
    start = ('^', '^', 1)
    seen = {start}
    q = deque([start])
    while q:
        inp, outp, olen = q.popleft()
        for y in '0123456789$':
            new_in = inp + y
            if len(new_in) == l:
                if new_in not in full:
                    continue
                next_in = new_in[1:]
            else:
                if new_in not in pref:
                    continue
                if y == '$' and new_in not in short:
                    continue
                next_in = new_in
            x = inp[-1]
            emitted = ''
            if x != '^':
                left = inp[-2] if len(inp) >= 2 else None
                emitted = out_of(left, x, y)
            if y == '$':
                emitted += '$'
            o, n, bad = outp, olen, False
            for ch in emitted:
                o += ch; n += 1
                if len(o) == l:
                    if o not in full:
                        BAD.add(o); bad = True
                    o = o[1:]
            if y == '$':
                if n < l and o not in short:
                    BAD.add(o)
                continue
            st = (next_in, o, min(n, l))
            if st not in seen:
                seen.add(st)
                q.append(st)
    return BAD, len(seen)

def main():
    A = set(x.strip() for x in open(sys.argv[1]) if x.strip())
    l = int(sys.argv[2])
    it = 0
    while True:
        it += 1
        BAD, ns = check(A, l)
        dd = sorted(a for a in A | BAD if len(a) >= 3 and a[0] == '^' and a[1] == a[2])
        print('iter %d |A|=%d new=%d product_states=%d  windows starting ^dd: %d %s'
              % (it, len(A), len(BAD), ns, len(dd), dd[:6]), flush=True)
        if not BAD:
            open('closedA%d.txt' % l, 'w').write('\n'.join(sorted(A)) + '\n')
            print('CLOSED fixed point reached.')
            return
        A |= BAD

main()
