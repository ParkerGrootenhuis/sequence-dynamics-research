"""Find small closed walks and directly check the projected circular words."""
from itertools import product,groupby

def decode(word, phases):
    for bit in phases:
        assert len(word)%2==0
        word=''.join(str(1+(bit+i)%2)*int(x) for i,x in enumerate(word))
    return word

def derive(word):
    j=next(i for i in range(len(word)) if word[i]!=word[i-1])
    runs=[len(list(g)) for _,g in groupby(word[j:]+word[:j])]
    assert max(runs)<=2
    return ''.join(map(str,runs))

def excess(w):
    return w.count('1')-w.count('2')

def find(h):
    missing={True,False}
    for size in range(2,17,2):
        for z in product('12',repeat=size):
            seed=''.join(z)
            words={seed}
            for _ in range(h):
                words={decode(w,[b]) for w in words if len(w)%2==0 for b in (0,1)}
            for w in sorted(words):
                if len(w)%2 or w[:len(w)//2]==w[len(w)//2:]:continue
                for a,b,c in product(range(2),repeat=3):
                    v=decode(w,[a])
                    if len(v)%2 or sum(map(int,v))%2:continue
                    out=decode(w,[a,b,c])
                    if excess(out)<=0:continue
                    other=decode(w,[1-a,b,c^b])
                    balanced=excess(other)==0
                    if balanced not in missing:continue
                    u=w
                    for _ in range(h):u=derive(u)
                    assert len(u)==size and u in seed+seed
                    print(h,w,f'{a}{b}{c}',len(out),excess(out),len(other),excess(other),sep=',')
                    missing.remove(balanced)
                    if not missing:return
    raise AssertionError(h)
if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable assertions')
    print('smooth_levels,input,phases,L,D,F_L,F_D')
    for h in range(1,9):find(h)
