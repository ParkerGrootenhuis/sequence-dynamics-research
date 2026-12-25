import numpy as np, struct, itertools
f=open('k15.bin','rb'); K=struct.unpack('i',f.read(4))[0]; q=np.fromfile(f,'f8',3**(K+1)); S={K+1:np.flatnonzero(q>0)}
for j in range(K,0,-1): S[j]=np.unique(S[j+1]//3)
def rule(n):
    # words in which any two consecutive 3s have an odd number of 1s between them (letters 0,1,2 stand for 1,2,3)
    a=np.arange(3**n); st=np.zeros(3**n,np.int8)+2; ok=np.ones(3**n,bool)       # st: 2 = no 3 yet, else parity of 1s since the last 3
    for i in range(n):
        L=a//3**(n-1-i)%3; is1=L==0; is3=L==2; ok&=~(is3&(st==0)); st=np.where(is3,0,np.where(is1&(st<2),1-st,st)).astype(np.int8)
    return a[ok]
for n in range(1,16): r=rule(n); print(n,len(S[n]),len(r),'equal' if np.array_equal(r,S[n]) else 'DIFFERENT')
r=rule(16); print(16,'stored state (filled in by the simple rule):',len(S[16]),' truly possible:',len(r),' -> the filled-in state uses',len(np.setdiff1d(S[16],r)),'impossible 16-letter words, share',q[np.setdiff1d(S[16],r)].sum())
# the claim that needs repair: can any possible 14-letter word be followed by any other with one letter between, all 15-letter pieces possible?  By the rule: choose x in {1,2} to fix the parity.
# concrete case where the six-letter check accepts a wrong joint
s6=set(''.join(str(x//3**(6-i)%3+1) for i in range(7)) for x in S[7]); s15=lambda w:int(''.join(str(int(c)-1) for c in w),3)
S15=set(S[15].tolist())
import random; random.seed(1); bad=0; tot=0; ex=None; nofix=0
L14=S[14]
for _ in range(200000):
    u,w=int(random.choice(L14)),int(random.choice(L14)); U=''.join(str(u//3**(13-i)%3+1) for i in range(14)); V=''.join(str(w//3**(13-i)%3+1) for i in range(14)); fine=0; loc=0
    for x in '123':
        z=U+x+V
        if all(z[i:i+7] in s6 for i in range(8,15)):       # what the six/seven-letter argument looks at
            loc+=1; good=all(s15(z[i:i+15]) in S15 for i in range(15)); fine+=good; tot+=1
            if not good: bad+=1; ex=ex or (U,x,V)
    nofix+=fine==0
print('joints accepted by the short check:',tot,' of which pass through an impossible 15-letter word:',bad,' example',ex); print('pairs for which NO single letter works:',nofix)
