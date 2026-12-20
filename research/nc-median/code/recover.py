"""Recover the candidate CSV from 318 terms. Certification is in verify.py."""
from grammar import graph
from verify import multiply
import csv, sys

def recover():
    states, edges = graph()
    modulus = 1009
    v = [len(w) for w,l,r in states]
    seq = []
    for _ in range(318):
        seq.append(v[0])
        v = [sum(v[j] for j in row)%modulus for row in edges]
    # Leading Hankel system for a monic order-159 recurrence.
    h = [seq[i:i+159]+[-seq[i+159]%modulus] for i in range(159)]
    for i in range(159):
        j = next(j for j in range(i,159) if h[j][i])
        h[i],h[j] = h[j],h[i]
        inv = pow(h[i][i],-1,modulus)
        h[i] = [(v*inv)%modulus for v in h[i]]
        for j in range(159):
            if j!=i and h[j][i]:
                scale = h[j][i]
                h[j] = [(a-scale*b)%modulus for a,b in zip(h[j],h[i])]
    q = [((row[-1]+504)%modulus)-504 for row in h]+[1]
    divisor = [0]+multiply([-1,0,0,1],[1]*7)
    out = [0]*(len(q)-len(divisor)+1)
    for i in reversed(range(len(out))):
        out[i] = q[i+len(divisor)-1]
        for j,x in enumerate(divisor):
            q[i+j] -= x*out[i]
    assert not any(q)
    return out

if __name__=='__main__':
    writer = csv.writer(sys.stdout,lineterminator='\n')
    writer.writerow(['degree','coefficient'])
    writer.writerows(reversed(list(enumerate(recover()))))
