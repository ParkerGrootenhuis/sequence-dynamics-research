"""Exact minimization of run blocks for the rule that shortens triples.
Requires Python 3 and NumPy. Run with python dynamic_elements.py 13.
Optional second argument: a directory for compressed .npz catalogues.
Each file has one row per raw block in base-three order. Use label(k,first,i)
to get the letters for row i. Class IDs in these files are zero-based.
The HTML explorer adds one to class IDs. Unseen first appearances use -1.
A midpoint block keeps its existing runs. A 1 signal from its leftmost
run grows the word only if the block is at the left end.
"""
import sys
from pathlib import Path
import numpy as np

def catalog(k, first):
    """Enumerate in lexicographic length order, with leftmost run first.
    Returns the two successor indices, current output, class and smallest
    representative indices, and a boolean array for input sensitivity.
    """
    n = 3**k
    indices = np.arange(n, dtype=np.int64)
    digit = lambda j: first if j % 2 == 0 else 3-first
    # Index digits in base 3 are run lengths minus one.
    carry = 0
    zero = np.zeros(n, dtype=np.int64)
    for j in range(k-1,-1,-1):
        power = 3**(k-1-j)
        length = indices//power % 3 + 1
        zero += ((length == digit(j)).astype(np.int64) + carry)*power
        carry = length == 3-digit(j)
    one = zero+1
    output = carry.astype(np.int64)
    cls = output.copy()
    count = 2
    while True:
        # Refine by output and both future classes until no further split.
        key = (output*count+cls[zero])*count+cls[one]
        _, rep, updated = np.unique(key, return_index=True, return_inverse=True)
        cls = updated.ravel()
        if len(rep) == count:
            break
        count = len(rep)
    # Every member of a class has the same immediate output and successors.
    for v in [output, cls[zero], cls[one]]:
        assert np.array_equal(v, v[rep[cls]])
    sensitive = cls[zero] != cls[one]
    while True:
        more = sensitive | sensitive[zero] | sensitive[one]
        if np.array_equal(more,sensitive): break
        sensitive = more
    return zero, one, output, cls, rep, sensitive

def label(k,first,index):
    lengths = np.base_repr(index,3).zfill(k)
    return ''.join('ABCDEF'[int(u)+3*((first-1+j)%2)]
                   for j,u in enumerate(lengths))

def witness(k,first):
    """Choose a block sensitive to the first input bit exactly k steps later.
    Construct from the right, tracking the baseline signals up to time k.
    """
    incoming = [0]*k
    block = 0
    for j in range(k):
        d = first if (k-1-j)%2 == 0 else 3-first
        # For a 2-run choose initial match so it is unmatched at time j.
        initial = 1 if d==1 or sum(incoming[:j])%2==0 else 2
        block += (initial-1)*3**j
        u = initial
        outgoing = []
        for bit in incoming:
            outgoing.append(int(u == 3-d))
            u = 1 + int(u==d) + bit
        incoming = outgoing
    return block

def verify(k,first,table):
    z,o,y,c,rep,sensitive = table
    i = witness(k,first)
    a,b=i,i
    for t in range(k):
        assert y[a]==y[b]
        a,b=z[a],o[b] if t==0 else z[b]
    assert y[a]!=y[b] and sensitive[i]

def lengths(k,first,table):
    """Refine the signal partition to preserve the digit count at all times."""
    zero, one, _, cls, _, _ = table
    indices = np.arange(len(cls))
    size = np.zeros_like(cls)
    for j in range(k):
        size += 1 + indices//(3**j)%3
    _, classes = np.unique(cls*(3*k+1)+size, return_inverse=True)
    classes = classes.ravel()
    while True:
        n = classes.max()+1
        key = (classes*n + classes[zero])*n + classes[one]
        _, rep, updated = np.unique(key, return_index=True, return_inverse=True)
        if len(rep) == n:
            break
        classes = updated.ravel()
    for v in (size, cls, classes[zero], classes[one]):
        assert np.array_equal(v, v[rep[classes]])
    return classes, rep

def observed(steps, maxk):
    """First appearances of blocks, indexed by length, first digit, and rank."""
    hits = {(k,d):{} for k in range(1,maxk+1) for d in (1,2)}
    runs=[1]
    for t in range(steps+1):
        first=2-len(runs)%2
        after=[]
        for i,u in enumerate(runs):
            d=first if i%2==0 else 3-first
            if i==0 and u==3-d: after.append(1)
            after.append(1+(u==d)+(i+1<len(runs) and runs[i+1]==d))
            code=0
            for k in range(1,min(maxk,len(runs)-i)+1):
                code=3*code+runs[i+k-1]-1
                hits[k,d].setdefault(code,t)
        runs=after
    return hits

if __name__=='__main__':
    maxk=int(sys.argv[1] if len(sys.argv)>1 else 10)
    hits=observed(500,maxk)
    print('runs first raw signal signal_and_length sensitive observed observed_signal observed_both delay_example')
    for k in range(1,maxk+1):
        for first in (1,2):
            tab=catalog(k,first)
            verify(k,first,tab)
            cl,re=lengths(k,first,tab)
            h=list(hits[k,first])
            print(k,first,3**k,len(tab[4]),len(re),int(tab[5].sum()),len(h),
                  len(set(tab[3][h])),len(set(cl[h])),label(k,first,witness(k,first)),flush=True)

            if len(sys.argv)>2:
                folder=Path(sys.argv[2])
                folder.mkdir(parents=True,exist_ok=True)
                first_seen=np.full(3**k,-1,dtype=np.int16)
                for i,t in hits[k,first].items():
                    first_seen[i]=t
                np.savez_compressed(folder/f"runs_{k}_start_{first}.npz",
                                    next_zero=tab[0],next_one=tab[1],out=tab[2],
                                    signal=tab[3],signal_and_length=cl,
                                    sensitive=tab[5],first_seen=first_seen)
