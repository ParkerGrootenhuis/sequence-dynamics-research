"""Exact polynomial certificate for maximal difference-parity codes at p=31."""
from collections import Counter
from itertools import product
from difference_parity import span, accepted, generators

def mul(a,b):
    c=0
    while b:
        if b&1: c^=a
        a<<=1; b>>=1
    return c

def rem(a,b):
    while a and a.bit_length()>=b.bit_length():
        a^=b<<(a.bit_length()-b.bit_length())
    return a

def reciprocal(a):
    return int(bin(a)[2:][::-1],2)

def main():
    pairs=[(0b100101,0b101001),(0b101111,0b111101),(0b110111,0b111011)]
    f=1
    for a,b in pairs:
        assert reciprocal(a)==b
        for q in (a,b):
            assert all(rem(q,r) for d in (1,2) for r in range(1<<d,1<<(d+1)))
            f=mul(f,q)
    assert f==(1<<31)-1
    expected={0:1,8:620,12:13888,16:36518,20:13888,24:620,32:1}
    for bits in product(range(2),repeat=3):
        g=1
        for pair,i in zip(pairs,bits): g=mul(g,pair[i])
        assert accepted(g,31)
        C=span([(g<<i)|(1<<31) for i in range(16)])
        assert C==span(generators(g,31))
        assert Counter(x.bit_count() for x in C)==expected
        print(bits,'generator mask',g,'weight distribution',sorted(expected.items()))
    print('All 8 maximal codes verified.')
if __name__=='__main__':main()
