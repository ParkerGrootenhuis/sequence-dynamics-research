"""Length- and budget-free dovetail. Uses necessary perfect-and-balanced
arithmetic to skip prefixes that cannot be stopping events. No target
dimensions, distance, code table, or upper bound used for discovery."""
from math import comb
from itertools import count
from greedy_syndrome import grow,kernel,parity_extend,xor_span,check

def events():
    for n in count(3,2):
        # k=(n+1)/2 in a balanced parity extension; r=n-k.
        r=(n-1)//2
        volume=1
        # Ignore zero/repetition codes by k>1 and d<n.
        for t in range(1,(n-1)//2):
            volume+=comb(n,t)
            if volume>1<<r:break
            if volume!=1<<r:continue
            d=2*t+1
            columns,rows=grow(d,n,cap=float('inf'))
            row=check(columns,d,True)
            print('arithmetic candidate',n,'budget',d-2,'radius',t,
                  'actual rank',row['rank'],'perfect',row['perfect'],flush=True)
            if row['perfect'] and 2*row['k']==n+1:
                # Orthogonality and double evenness are measured, not used to
                # construct the columns or choose the budget.
                g,_=kernel(columns)
                C=xor_span([parity_extend(b,n) for b in g])
                yield n+1,d+1,columns,row,C

if __name__=='__main__':
    for N,D,H,R,C in events():
        # SLS06 lattice neighbor is defined for Type-II; rootlessness is
        # geometric: even sector no weight-4 patterns, odd sector minimum>2.
        odd_min=(N+8*(N%16!=0))//8
        rootless=(R['extended_self_dual'] and R['extended_doubly_even']
                  and not any(c.bit_count()==4 for c in C) and odd_min>2)
        print('balanced perfect extension',N,'distance',D,
              'doubly even',R['extended_doubly_even'],
              'self-dual',R['extended_self_dual'],
              'odd-sector min norm',odd_min,'rootless',rootless,flush=True)
        if rootless:
            print('first rootless balanced perfect extension found; columns',H,flush=True)
            break
