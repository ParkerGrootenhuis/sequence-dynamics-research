"""Exhaustive local orbit certificate for d=7 minimum-rank growth.
Induction: all allowed children of the canonical prefix are equivalent by
a coordinate permutation fixing the added coordinate; hence any trajectory
of minimum-rank choices has the same sequence of code equivalence classes.
"""
import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'checkpoint07'))
from code_symmetry import Code,iso
from delta import basis as delta_basis
from greedy_syndrome import grow,kernel,audit_golay
from collections import Counter

def all_options(cols,k):
    sums=[{0} for _ in range(k+1)]
    for h in cols:
        for i in range(k,0,-1):sums[i].update(v^h for v in sums[i-1])
    r=kernel(cols)[1]
    N=1<<r
    options=[x for x in range(N) if x not in sums[k]]
    return options or [N]

def main():
    c,rows=grow(7,23);cert=[];total=0
    for i,h in enumerate(c):
        options=all_options(c[:i],5)
        assert h==min(options)
        entry=dict(step=i+1,prefix=c[:i],canonical=h,choices=[])
        if len(options)==1:
            entry['choices'].append(dict(h=h,perm=list(range(i+1))))
        else:
            b,_=kernel(c[:i]+[h])
            A=Code('can',b,i+1)
            for g in options:
                bg,_=kernel(c[:i]+[g])
                B=Code('other',bg,i+1)
                p,calls=iso(A,B,[(i,i)])
                assert p is not None, (i+1,h,g)
                assert p[-1]==i and A.verify(B,p) and len(b)==len(bg)
                # Check a genuine quotient map on syndrome labels, not just incidence.
                r=kernel(c[:i]+[h])[1]
                # Each canonical column can be mapped to the corresponding actual column
                # and the kernel identity guarantees well-definedness.
                L={0:0}
                for v,w in zip(c[:i]+[h],[(c[:i]+[g])[j] for j in p]):
                    if v in L:assert L[v]==w
                    else:
                        L.update({a^v:b^w for a,b in list(L.items())})
                assert len(L)==1<<r and len(set(L.values()))==len(L)
                assert L[h]==g
                entry['choices'].append(dict(h=g,perm=p,calls=calls))
            total+=len(options)
        cert.append(entry)
        print('step',i+1,'rank',rows[i]['rank'],'choices',len(options),'all equivalent fixing new coordinate',flush=True)
    G,audit=audit_golay(c)
    A=Code('greedy',G,24);B=Code('difference',delta_basis(379,12),24)
    p,calls=iso(A,B)
    assert p is not None and A.verify(B,p)
    print('exact equivalence to earlier delta379',p,'calls',calls,flush=True)
    print('total nontrivial choice witnesses',total,'all passed',flush=True)
    Path('tie_break_certificate.json').write_text(json.dumps(dict(d=7,steps=cert,delta379_equivalence=p),indent=2)+'\n')
if __name__=='__main__':main()
