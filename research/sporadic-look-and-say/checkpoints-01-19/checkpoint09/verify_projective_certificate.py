"""Verify all local choices and projective witnesses without isomorphism search."""
from pathlib import Path
import json
from field_greedy import Field
from projective_certificate import options,norm,apply

def main():
    data=json.loads(Path('projective_certificate.json').read_text())
    for label,R in data.items():
        q=int(label);F=Field(q);options.d=R['d']
        records={x['step']:x for x in R['steps']}
        old=[];count=0
        for i,hfinal in enumerate(R['canonical'],1):
            r=len(old[0]) if old else 0
            h=tuple(hfinal[:r+1])
            if all(x==0 for x in h[r:]):h=h[:r]
            opts=options(F,old);assert h==opts[0]
            if len(opts)>1:
                rec=records.pop(i)
                assert [tuple(a) for a in rec['old']]==old and tuple(rec['canonical'])==h
                assert [tuple(c['choice']) for c in rec['checks']]==opts
                A=old+[h]
                for c in rec['checks']:
                    B=old+[tuple(c['choice'])];p=c['perm'];M=[tuple(v) for v in c['matrix_columns']]
                    assert F.rank(M)==r and sorted(p)==list(range(i)) and p[-1]==i-1
                    assert all(norm(F,apply(F,M,a))==B[p[j]] for j,a in enumerate(A))
                count+=len(opts)
            if len(h)>r:old=[a+(0,) for a in old]
            old.append(h)
        assert not records and count==R['witnesses']
        assert old==[tuple(h) for h in R['canonical']]
        print('field',q,'verified',len(old),'steps and',count,'multi-choice witnesses')
if __name__=='__main__':main()
