"""
Invariance check for a block-defined language under F (exact transducer argument).

Language Lang(A): finite strings S such that every length-l window of "^S$" is in A
(or, if len("^S$") < l, "^S$" itself is in A).

F is a radius-1 local rule with variable-length output: the output of position i
depends only on x_{i-1}, x_i, x_{i+1}; F(S) is the concatenation of the outputs.
So we read ^S$ left to right and emit the output of x_i once x_{i+1} is read.
We search the product of (input window tail) x (output window tail) for any path
whose output "^F(S)$" contains a window not in A.  If none exists,
F(Lang(A)) is contained in Lang(A).

Usage: python3 sft_check.py blocks_file l
"""
import sys
from collections import deque

def out_of(left, x, right):
    if x == left or x == right:
        return ''
    return '10' if x == '9' else chr(ord(x) + 1)

def main():
    A = set(l.strip() for l in open(sys.argv[1]) if l.strip())
    l = int(sys.argv[2])
    full = {a for a in A if len(a) == l}
    short = {a for a in A if len(a) < l}
    # prefixes of allowed full windows (to prune inputs that can never be completed)
    pref = set()
    for a in full:
        for k in range(1, l + 1):
            pref.add(a[:k])
    for a in short:
        for k in range(1, len(a) + 1):
            pref.add(a[:k])
    # state: (inp, outp, outlen)
    #   inp  = last <= l-1 input symbols read (starting with '^' while short)
    #   outp = last <= l-1 output symbols emitted (starting with '^' while short)
    #   prev2 = the last two input symbols are inside inp (l >= 3 assumed)
    start = ('^', '^', 1)
    seen = {start}
    q = deque([(start, '')])  # keep a witness string for counterexamples
    while q:
        (inp, outp, olen), wit = q.popleft()
        for y in '0123456789$':
            # input validity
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
            # emit output of the last input symbol x (if it is a digit)
            x = inp[-1]
            emitted = ''
            if x != '^':
                left = inp[-2] if len(inp) >= 2 else None
                emitted = out_of(left, x, y)
            if y == '$':
                emitted += '$'
            o = outp; n = olen; bad = None
            for ch in emitted:
                o = o + ch; n += 1
                if len(o) == l:
                    if o not in full:
                        bad = o
                        break
                    o = o[1:]
            if bad is None and y == '$' and n < l and o not in short:
                bad = o
            if bad is not None:
                print('INVARIANCE FAILS: input ^%s%s gives output window %r not in A' % (wit, y, bad))
                return False
            if y == '$':
                continue
            st = (next_in, o, min(n, l))
            if st not in seen:
                seen.add(st)
                q.append((st, wit + y))
    print('INVARIANT: F maps Lang(A) into Lang(A). product states explored: %d' % len(seen))
    return True

main()
