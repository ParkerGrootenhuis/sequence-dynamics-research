"""The worst-word links, read and checked for completeness. Used by ladder_close.py, ladder_exist.py and one_state.py. See ../LADDER.md.

  python3 ladder_tables.py test     removes and zeroes every required link in turn, and checks that each time the reader refuses; then
                                    removes a few in a copy of the data and checks that all three closing programs stop

A link that is missing would be read as "cannot happen", so a gap would make a proof look better than it is. Which links must exist:
between neighbouring old digits at most one count is inserted. So words of n new letters (3 <= n <= 16) come from words of
  j counts, all used:  n new counts for (n+1)/2 <= j <= n+1 ;  n new digits for (n-1)/2 <= j <= n-1
  m digits, all used:  (n+1)/2 <= m <= n ,
and each of these does occur. The tables stop at 15 old letters. Written for this repository, after ChatGPT found that a missing digit link went unnoticed."""
import json, math, os, sys
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'ladder'); FILES = ('links_counts', 'links_digits'); LONG = 15


def required():
    r = []
    for n in range(3, 17):
        r += [('counts', n, j) for j in range((n+2)//2, min(n+1, LONG)+1)]+[('digits', n, j) for j in range(n//2, min(n-1, LONG)+1)]
        r += [('from digits', n, m) for m in range((n+2)//2, min(n, LONG)+1)]
    return r+[('U1', g) for g in range(1, 16)]+[('U2', g) for g in range(1, 15)]


def parse(lines):
    """{('counts', n, j): x, ('digits', n, j): x, ('from digits', n, m): x, ('U1', gaps): x, ('U2', gaps): x}"""
    T = {}
    def put(k, x):
        if k in T: raise SystemExit('LINKS: two entries for %s' % (k,))
        x = float(x)
        if not (math.isfinite(x) and 0 <= x <= 3): raise SystemExit('LINKS: no sensible value for %s' % (k,))
        T[k] = x
    for l in lines:
        t = l.split()
        if len(t) == 5 and t[0] == 'C': put(('counts', int(t[1]), int(t[2])), t[3]); put(('digits', int(t[1]), int(t[2])), t[4])
        elif len(t) == 4 and t[0] == 'V': put(('from digits', int(t[1]), int(t[2])), t[3])
        elif len(t) == 3 and t[0] in ('U1', 'U2'): put((t[0], int(t[1])), t[2])
        else: raise SystemExit('LINKS: cannot read the line %r' % l)
    for k in required():
        if not T.get(k, 0.) > 0: raise SystemExit('LINKS: the entry %s is missing' % (k,))
    return T


def read(): return parse([l for f in FILES for l in open(os.path.join(DATA, f))])


def test():
    import shutil, subprocess, tempfile
    def refused(L):
        try: parse(L)
        except SystemExit: return True
        return False
    L = [l for f in FILES for l in open(os.path.join(DATA, f))]; assert not refused(L); done = 0
    where = {}
    for i, l in enumerate(L):
        t = l.split(); where.update({(t[0], int(t[1])): (i, 2)} if t[0][0] == 'U' else {('from digits', int(t[1]), int(t[2])): (i, 3)} if t[0] == 'V' else {('counts', int(t[1]), int(t[2])): (i, 3), ('digits', int(t[1]), int(t[2])): (i, 4)})
    for k in required():
        i, p = where[k]; t = L[i].split(); t[p] = '0'
        assert refused(L[:i]+L[i+1:]) and refused(L[:i]+[' '.join(t)]+L[i+1:]), k
        done += 1
    print('%d required links: each is refused when removed and when set to 0' % done)
    code = os.path.dirname(os.path.abspath(__file__)); page = os.path.join(code, '..')
    with tempfile.TemporaryDirectory() as d:
        shutil.copytree(code, os.path.join(d, 'code'), ignore=shutil.ignore_patterns('__pycache__')); shutil.copytree(os.path.join(page, 'data', 'ladder'), os.path.join(d, 'data', 'ladder')); shutil.copytree(os.path.join(page, 'data', 'one-state'), os.path.join(d, 'data', 'one-state'))
        shutil.copy(os.path.join(page, 'PROVEN_DIGITS.md'), d)
        run = lambda p: subprocess.run([sys.executable, os.path.join(d, 'code', p)], capture_output=True, text=True)
        programs = ('ladder_close.py', 'ladder_exist.py', 'one_state.py')
        for p in programs: assert run(p).returncode == 0, p
        for k in (('counts', 15, 8), ('digits', 16, 8), ('from digits', 16, 12), ('from digits', 10, 6), ('U2', 12)):
            for f in FILES:
                M = open(os.path.join(DATA, f)).readlines(); open(os.path.join(d, 'data', 'ladder', f), 'w').writelines(l for l in M if l != L[where[k][0]])
            for p in programs: r = run(p); assert r.returncode and 'LINKS: the entry' in r.stderr, (p, k)
        for f in FILES: shutil.copy(os.path.join(DATA, f), os.path.join(d, 'data', 'ladder', f))
        p = os.path.join(d, 'data', 'one-state', 'insertions.json'); whole = json.load(open(p))
        for m, i in (('13', 0), ('9', 9), ('4', None)):
            M = {k: list(v) for k, v in whole.items()}
            if i is None: del M[m]
            else: del M[m][i]
            json.dump(M, open(p, 'w')); r = run('one_state.py'); assert r.returncode and 'INSERTIONS: the list for %s gaps' % m in r.stderr, m
    print('ALL THREE CLOSING PROGRAMS STOP when a link is removed, and one_state.py when a chance of insertions is')


if __name__ == '__main__': test()
