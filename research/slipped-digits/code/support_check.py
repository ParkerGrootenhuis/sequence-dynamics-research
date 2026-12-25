"""Finite support lemma for the independent-row slipped-count model. Python 3."""
from itertools import permutations

def outputs(c, v):
    """c[i] lies between v[i] and v[i+1]. Drop the two incomplete end runs."""
    assert len(v) == len(c) + 1
    counts, digits = '', v[0]
    for i, x in enumerate(c):
        if i:
            counts += str(1 + (c[i-1] == v[i]) + (x == v[i]))
        if x not in v[i:i+2]:
            counts += '1'
            digits += x
        digits += v[i+1]
    return counts, digits

def factors(w):
    return {w[i:j] for i in range(len(w)) for j in range(i+2, min(i+8,len(w))+1)}

def check():
    C = {'11','12','21'}
    V = {''.join(w) for k in (2,3) for w in permutations('123',k)}
    for step in range(1,9):
        oldC, oldV = C.copy(), V.copy()
        for c in oldC:
            for v in oldV:
                if len(c)+1 == len(v):
                    a,b = outputs(c,v)
                    C.update(factors(a))
                    V.update(factors(b))
        print(step,len(C),len(V))
    assert {'12121212','21212121'} <= C
    assert {'12121212','13131313'} <= V
    print('All four starting words forced.')

if __name__ == '__main__':
    check()
