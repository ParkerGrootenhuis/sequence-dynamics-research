"""Slip 1, second program: least melting of the right end and largest gain of the left end of a long frozen piece, in T steps.
Frozen windows come from the definition: rows that one step leaves unchanged. Runs are coded 0..8 = 3*(digit-1)+count-1."""
import torch, itertools, sys, time
dev='cuda' if torch.cuda.is_available() else 'cpu'; TT=int(sys.argv[1]) if len(sys.argv)>1 else 100; t0=time.time()
V=lambda c:c//3+1; K=lambda c:c%3+1
# a run stays if its count is right and nothing is inserted after it; frozen words: all such words that can be continued for ever both ways
def stays(a,b,c): return V(a)!=V(b)!=V(c) and K(a)==1+(K(b)==V(a))+(K(c)==V(a)) and K(c) in (V(a),V(b))
W3={w for w in itertools.product(range(9),repeat=3) if stays(*w)}
while True:
    new={w for w in W3 if any(w[1:]+(x,) in W3 for x in range(9)) and any((x,)+w[:2] in W3 for x in range(9))}
    if new==W3: break
    W3=new
def grow(n):
    r=set(W3)
    for _ in range(n-3): r={w+(x,) for w in r for x in range(9) if w[-2:]+(x,) in W3}
    return sorted(r)
G=torch.zeros(729,dtype=torch.bool,device=dev)
for a,b,c in W3: G[a*81+b*9+c]=True
good=lambda a,b,c: G[(a.long()*81+b.long()*9+c.long())]
def step(r):
    """rows of codes, left to right -> new rows (padded with -1 on the right), position of every old run, number of new runs"""
    v=r//3+1; k=r%3+1; n=r.shape[1]-2; a,b=v[:,:n],v[:,1:n+1]; c,d=k[:,1:n+1],k[:,2:n+2]; nk=1+(c==a).int()+(d==a).int(); ins=((d!=a)&(d!=b)); at=torch.cumsum(ins.int(),1)-ins.int()+torch.arange(n,device=dev); out=torch.full((len(r),2*n+1),-1,dtype=torch.int32,device=dev)
    out.scatter_(1,at.long(),(3*(a-1)+nk-1).int()); q=torch.where(ins,at+1,torch.full_like(at,2*n)); out.scatter_(1,q.long(),torch.where(ins,3*(d-1),torch.full_like(d,-1)).int()); out[:,2*n]=-1; return out[:,:2*n],at,n+ins.sum(1)
def right(W,L=5):
    left=grow(L); by={}; p=6**W; code=torch.arange(p,device=dev); D=[];TO=[];HV=[];SL=[];succ=[]
    for w in left:
        cells=[torch.full((p,),x,dtype=torch.int32,device=dev) for x in w]; q=code.clone()
        for i in range(W): x=q%6; q=q//6; pv=cells[-1]//3; cells.append(((pv+1+x//3)%3*3+x%3).int())      # nearest run = lowest digit
        r=torch.stack(cells,1); dead=good(r[:,L-2],r[:,L-1],r[:,L]); y,at,m=step(r); end=torch.full((p,),1,device=dev); run=torch.ones(p,dtype=torch.bool,device=dev)
        for j in range(2,L+4): run=run&(m>j)&good(y[:,j-2].clamp(min=0),y[:,j-1].clamp(min=0),y[:,j].clamp(min=0)); end=torch.where(run,j,end)
        assert bool((end+1<m)[~dead].all()) and bool((end<L)[~dead].all()) and bool((end>=2)[~dead].all())
        have=torch.minimum(m-1-end,torch.tensor(W,device=dev)); to=torch.zeros(p,dtype=torch.long,device=dev); mul=1
        for i in range(W):
            idx=(end+1+i).clamp(max=y.shape[1]-1); c=y.gather(1,idx[:,None])[:,0]; b=y.gather(1,(idx-1)[:,None])[:,0]; x=((c//3-b//3-1)%3)*3+c%3; to+=torch.where(i<have,x.long()*mul,0); mul*=6
        mel=torch.where(dead,-1,L-1-end); D.append(mel); TO.append(to); HV.append(have)
        key=torch.zeros(p,dtype=torch.long,device=dev)
        for j in range(L): key=key*10+torch.where(j<=end,y[:,j].long()+1,0)
        key[dead]=0; u,iv=torch.unique(key,return_inverse=True); s=[]
        for x in u.tolist():
            t=[int(ch)-1 for ch in str(x).zfill(L) if ch!='0']; s.append([z for z,l in enumerate(left) if x and list(l[L-len(t):])==t])
        SL.append(iv); succ.append(s)
    m=torch.zeros(len(left),p,dtype=torch.int32,device=dev); BIG=10**6; res=[]
    for i in range(len(left)): m[i][D[i]<0]=BIG
    for T in range(1,TT+1):
        mins=[m.view(len(left),6**(W-h),6**h).amin(1) for h in range(W+1)]; new=torch.full_like(m,BIG)
        for i in range(len(left)):
            for g,zs in enumerate(succ[i]):
                if not zs: continue
                sel=SL[i]==g
                for h in torch.unique(HV[i][sel]).tolist():
                    s=sel&(HV[i]==h)&(D[i]>=0); idx=s.nonzero()[:,0]; val=mins[h][zs].amin(0)[TO[i][idx]%6**h]; new[i][idx]=torch.minimum(val+D[i][idx].int(),torch.tensor(BIG,device=dev,dtype=torch.int32))
        m=new; res.append(int(m.min()))
    return res
def leftend(W,L=5):
    head=grow(L); hid={w:i for i,w in enumerate(head)}; p=6**W; code=torch.arange(p,device=dev); E=[]; look=torch.full((9**L,),-1,dtype=torch.long,device=dev)
    for w,i in hid.items(): look[sum(x*9**(L-1-j) for j,x in enumerate(w))]=i
    for w in head:
        cells=[torch.full((p,),x,dtype=torch.int32,device=dev) for x in w]; q=code.clone()
        for i in range(W): x=q%6; q=q//6; pv=cells[0]//3; cells.insert(0,((pv+1+x//3)%3*3+x%3).int())
        r=torch.stack(cells,1); dead=good(r[:,W-1],r[:,W],r[:,W+1]); y,at,m=step(r); s=at[:,W].long(); gain=torch.zeros(p,dtype=torch.long,device=dev); run=torch.ones(p,dtype=torch.bool,device=dev); pick=lambda j:y.gather(1,j.clamp(min=0)[:,None])[:,0].clamp(min=0)
        for g in range(1,W*2): j=s-g; run=run&(j>=0)&good(pick(j),pick(j+1),pick(j+2)); gain=torch.where(run,g,gain)
        unres=int(((s-gain<=0)&~dead).sum()); st=s-gain; full=[pick(st+i) if True else None for i in range(L)]
        # runs of the new head: known ones from the new row, the rest from the old head, which has not changed
        old=torch.tensor(w,device=dev); hd=torch.zeros(p,dtype=torch.long,device=dev)
        for i in range(L): off=i-gain; hd=hd*9+torch.where(off>=0,old[off.clamp(0,L-1)],full[i].long())
        nh=look[hd]; assert bool((nh>=0)[~dead].all()); have=torch.minimum(st,torch.tensor(W,device=dev)); to=torch.zeros(p,dtype=torch.long,device=dev); mul=1
        for i in range(W): c=pick(st-1-i); b=torch.where(st-i>=s,old[0],pick(st-i)); x=((c//3-b//3-1)%3)*3+c%3; to+=torch.where(i<have,x.long()*mul,0); mul*=6
        E.append((dead,gain,nh,have,to,unres))
    m=torch.zeros(len(head),p,dtype=torch.int32,device=dev); BIG=-10**6
    for i,e in enumerate(E): m[i][e[0]]=BIG
    res=[]
    for T in range(1,TT+1):
        mx=[m.view(len(head),6**(W-h),6**h).amax(1) for h in range(W+1)]; new=torch.full_like(m,BIG)
        for i,(dead,gain,nh,have,to,_) in enumerate(E):
            for h in torch.unique(have[~dead]).tolist(): idx=((have==h)&~dead).nonzero()[:,0]; new[i][idx]=(mx[h][nh[idx],to[idx]%6**h]+gain[idx]).clamp(min=BIG).int()
        m=new; res.append(int(m.max()))
    return res,sum(e[5] for e in E)
if __name__=='__main__':
    show=[1,2,3,4,5,6,7,8,9,10,12,20,30,40,50,60,70,80,90,100]; print('frozen windows of 3 runs:',len(W3),'| words of 5:',len(grow(5)))
    for W in (4,5,6,7): r,u=leftend(W); print('left end, looking',W,'runs: undecided',u,'| largest gain:',' '.join('%d:%d'%(t,r[t-1]) for t in show if t<=TT),'%.0fs'%(time.time()-t0),flush=True)
    for W in (7,8): r=right(W); print('right end, looking',W,'runs | least melting:',' '.join('%d:%d'%(t,r[t-1]) for t in show if t<=TT),'%.0fs'%(time.time()-t0),flush=True)