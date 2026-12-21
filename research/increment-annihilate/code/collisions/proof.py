"""Finite-state proof of the absence of a run of H+2 ones at rows 1..4H-2.
Read j and start index k low bit first. Track all possible offsets i in [0,H+1].
H is a power of two >=4. All arithmetic uses carries with exact signed shifts.
"""
from functools import lru_cache
from itertools import product
@lru_cache(None)
def trans(state,j,k,h,low):
    # carries for j-1, H+1-i, k+i, k+i-H+2, k+i-2H+3
    # plus three bits saying that Lucas' submask conditions have held so far
    a,d,e,f,g,u,v,w=state
    out=[]
    for i in (0,1):
        J=j+a
        D=h-i+d
        E=k+i+e;F=k+i-h+f;G=k+i-2*h+g
        out.append((J//2,D//2,E//2,F//2,G//2,
                    u and (E%2<=J%2),v and (F%2<=J%2),w and (G%2<=j)))
    return tuple(out)
def advance(S,j,k,h):
    return frozenset(t for s in S for t in trans(s,j,k,h,0))
def check():
    # State also tracks whether any j bit is 1, and whether all j bits so far are 1.
    start=(frozenset([(-1,1,0,2,3,True,True,True)]),False,True)
    def level(states,h):
        return {(advance(S,j,k,h),anyj or bool(j),allj and bool(j))
                for S,anyj,allj in states for j,k in product((0,1),repeat=2)}
    # H=2^m. Allow any m >= 2 by closing under additional lower bits.
    states=level(level({start},0),0)
    todo=states.copy()
    while todo:
        todo=level(todo,0)-states
        states.update(todo)
    print('lower-bit states',len(states))
    # Read the H bit and 2H bit. Require 1 <= j <= 4H-2.
    high=level(level(states,1),0)
    ends={advance(S,0,k,0) for S,anyj,allj in high if anyj and not allj for k in (0,1)}
    print('terminal sets',len(ends))
    for S in ends:
        # k<8H, i<=H+1. Negative or overflowing indices cannot be submasks.
        assert any(d==0 and not ((u and e==0)^(v and f==0)^(w and g==0))
                   for a,d,e,f,g,u,v,w in S)
    print('Every candidate interval has a zero.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    check()
