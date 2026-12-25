"""Small finite-field projective missing-description experiments, no code tables."""
from itertools import product,combinations
from collections import Counter
from math import comb,isqrt
import random,json
from pathlib import Path
class Field:
    def __init__(self,q):
        self.q=q
        if q==4:
            def mul(a,b):
                v=0
                while b:
                    if b&1:v^=a
                    a<<=1;b>>=1
                    if a&4:a^=7
                return v
            self.add=lambda a,b:a^b;self.mul=mul
        else:
            assert q in (2,3,5,7,11,13)
            self.add=lambda a,b:(a+b)%q;self.mul=lambda a,b:a*b%q
        self.neg=[next(b for b in range(q) if self.add(a,b)==0) for a in range(q)]
        self.inv=[None]+[next(b for b in range(1,q) if self.mul(a,b)==1) for a in range(1,q)]
    def power(self,a,j):
        v=1
        for _ in range(j):v=self.mul(v,a)
        return v
    def digits(self,v,r):
        w=[]
        for _ in range(r):w.append(v%self.q);v//=self.q
        assert v==0
        return tuple(w)
    def num(self,v):return sum(a*self.q**i for i,a in enumerate(v))
    def vsum(self,a,b):return tuple(self.add(x,y) for x,y in zip(a,b))
    def scale(self,a,b):return tuple(self.mul(a,x) for x in b)
    def sub(self,a,b):return self.vsum(a,self.scale(self.neg[1],b))
    def dot(self,a,b,hermitian=False):
        v=0
        for x,y in zip(a,b):
            if hermitian:y=self.power(y,isqrt(self.q))
            v=self.add(v,self.mul(x,y))
        return v
    def normal(self,a):return not any(a) or next(x for x in reversed(a) if x)==1
    def rank(self,M):
        P={}
        for x in M:
            x=tuple(x)
            while any(x):
                j=max(i for i,y in enumerate(x) if y)
                if j in P:x=self.sub(x,self.scale(x[j],P[j]))
                else:P[j]=self.scale(self.inv[x[j]],x);break
        return len(P)
    def kernel(self,columns):
        n=len(columns);P={};B=[]
        for i,h in enumerate(columns):
            x=h;v=tuple(int(j==i) for j in range(n))
            while any(x):
                j=max(j for j,y in enumerate(x) if y)
                if j in P:
                    a,b=P[j];c=x[j];x=self.sub(x,self.scale(c,a));v=self.sub(v,self.scale(c,b))
                else:
                    s=self.inv[x[j]];P[j]=(self.scale(s,x),self.scale(s,v));break
            if not any(x):B.append(v)
        return B,len(P)
    def span(self,B):
        W=[(0,)*len(B[0])]
        for b in B:
            old=W[:]
            for a in range(1,self.q):W.extend(self.vsum(w,self.scale(a,b)) for w in old)
        return W

def grow(q,d,steps,choice='mex',seed=0,cap=400000):
    F=Field(q);S=[{()} for _ in range(d-1)];H=[];r=0;rows=[];R=random.Random(seed)
    for n in range(1,steps+1):
        opts=[F.digits(i,r) for i in range(1,q**r) if F.digits(i,r) not in S[-1] and F.normal(F.digits(i,r))] if len(S[-1])<q**r else []
        if opts:
            h=opts[0] if choice=='mex' else opts[-1] if choice=='max' else R.choice(opts)
        else:
            assert len(S[-1])==q**r
            r+=1;H=[x+(0,) for x in H];S=[{x+(0,) for x in A} for A in S]
            h=(0,)*(r-1)+(1,)
        H.append(h)
        for j in range(d-2,0,-1):
            for a in range(1,q):
                ah=F.scale(a,h);S[j].update(F.vsum(x,ah) for x in S[j-1])
        t=(d-1)//2;V=sum(comb(n,j)*(q-1)**j for j in range(min(n,t)+1))
        assert len(S[t])==V
        B,rr=F.kernel(H);assert rr==r
        rows.append(dict(n=n,r=r,k=n-r,volume=V,space=q**r,perfect=V==q**r,choices=len(opts) or 1,blocked=len(S[-1]),h=F.num(h)))
        if len(S[-1])>cap:break
    return H,rows

def complete(F,B,hermitian=False):
    # Restricted form G. A one-coordinate completion cancels G by vv^*.
    G=[[F.dot(x,y,hermitian) for y in B] for x in B]
    rk=F.rank(G);k=len(B)
    if rk==0:return G,rk,[(0,)*k]
    if rk>1:return G,rk,[]
    v=[]
    # Some diagonal entry necessarily nonzero for a rank-one symmetric/Hermitian matrix over a field.
    i=next((i for i in range(k) if G[i][i]),None)
    if i is None:return G,rk,[]
    for a in range(1,F.q):
        astar=F.power(a,isqrt(F.q)) if hermitian else a
        if F.add(G[i][i],F.mul(a,astar)):continue
        u=tuple(F.mul(F.neg[G[j][i]],F.inv[astar]) for j in range(k))
        assert u[i]==a
        E=[b+(c,) for b,c in zip(B,u)]
        if all(F.dot(b,c,hermitian)==0 for b in E for c in E):v.append(u)
    return G,rk,v

def audit(q,H):
    F=Field(q);B,r=F.kernel(H);k=len(B);out={'basis':B,'rank':r,'dimension':k}
    for form in ['euclidean']+(['hermitian'] if q==4 else []):
        G,rk,vs=complete(F,B,form=='hermitian')
        a={'gram':G,'defect_rank':rk,'extensions':vs}
        if vs:
            E=[b+(c,) for b,c in zip(B,vs[0])]
            W=F.span(E);weights=Counter(sum(x!=0 for x in w) for w in W)
            d=min(w for w in weights if w)
            S={tuple(i for i,v in enumerate(w) if v) for w in W if sum(x!=0 for x in w)==d}
            strength=0
            for t in range(1,d+1):
                cnt=Counter(c for s in S for c in combinations(s,t))
                if len(cnt)==comb(len(E[0]),t) and len(set(cnt.values()))==1:strength=t
                else:break
            a.update(generator=E,weights=dict(sorted(weights.items())),distance=d,supports=len(S),strength=strength,self_dual=2*k==len(H)+1)
        out[form]=a
    return out

def candidates():
    # Only arithmetic, not classification-based.
    for q in [2,3,4,5,7,8,9,11,13,16]:
        for n in range(5,64,2):
            V=1;R=q**((n-1)//2)
            for t in range(1,(n-1)//2):
                V+=comb(n,t)*(q-1)**t
                if V>R:break
                if V==R:yield q,n,2*t+1

def main():
    cand=list(candidates());print('arithmetic candidates',cand,flush=True)
    out={'candidates':cand,'paths':[]}
    for q,n,d in cand:
        for choice,seed in [('mex',0),('max',0)]+[('random',s) for s in range(30)]:
            H,rows=grow(q,d,n,choice,seed)
            rec=dict(q=q,n=n,d=d,choice=choice,seed=seed,rows=rows,columns=H)
            if len(H)==n and rows[-1]['perfect']:
                rec['audit']=audit(q,H)
            out['paths'].append(rec)
        relevant=[x for x in out['paths'] if (x['q'],x['n'],x['d'])==(q,n,d)]
        summary=Counter((x['rows'][-1]['r'],x['rows'][-1]['perfect'],tuple((f,a['defect_rank'],len(a['extensions']),a.get('distance')) for f,a in x.get('audit',{}).items() if f in ('euclidean','hermitian'))) for x in relevant)
        print('params',q,n,d,'summary',summary,flush=True)
        mex=relevant[0];print('mex rows',[(r['n'],r['r'],r['choices']) for r in mex['rows']],flush=True);print('mex audit',mex.get('audit'),flush=True)
    Path('field_greedy.json').write_text(json.dumps(out,indent=1)+'\n')
if __name__=='__main__':main()
