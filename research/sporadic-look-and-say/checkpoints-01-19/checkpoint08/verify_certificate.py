"""Small standard-library-only checker of all local orbit witnesses."""
import json
from pathlib import Path
from greedy_syndrome import kernel,audit_golay

def options(cols):
    S=[{0} for _ in range(6)]
    for h in cols:
        for i in range(5,0,-1):
            S[i]|={v^h for v in S[i-1]}
    N=1<<kernel(cols)[1]
    return [h for h in range(N) if h not in S[5]] or [N]

def syndrome(word,cols):
    h=0
    while word:
        b=word&-word;word^=b;h^=cols[b.bit_length()-1]
    return h

def permute(w,p):
    return sum(1<<p[i] for i in range(len(p)) if w>>i&1)

def main():
    data=json.loads(Path('tie_break_certificate.json').read_text())
    assert data['d']==7 and len(data['steps'])==23
    prefix=[];witnesses=0
    for i,step in enumerate(data['steps']):
        assert step['step']==i+1 and step['prefix']==prefix
        opts=options(prefix);h=step['canonical']
        assert h==min(opts)
        assert sorted(c['h'] for c in step['choices'])==opts
        A=prefix+[h];basis,rank=kernel(A)
        for c in step['choices']:
            B=prefix+[c['h']];p=c['perm']
            assert sorted(p)==list(range(i+1)) and p[-1]==i
            assert rank==kernel(B)[1]
            assert all(syndrome(permute(w,p),B)==0 for w in basis)
        if len(opts)>1:witnesses+=len(opts)
        prefix.append(h)
    B,audit=audit_golay(prefix)
    print('Verified all 23 steps,',witnesses,'non-singleton choice witnesses, exact Golay coverage',audit)
if __name__=='__main__':main()
