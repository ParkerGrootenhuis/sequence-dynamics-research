from symbolic_overlap import *
from itertools import permutations,combinations
from collections import Counter
import json

def inspect(w):
    ex=0; faces=[]
    for j in range(1,len(w)-2):
        if w[j]==(1,const(1)) and w[j+1][0]==1 and w[j-1][0]==w[j+2][0]==-1:
            assert w[j+1][1][-1]>=2
            ex+=w[j+1][1]==const(2)
            faces.extend(w[i][1][-1]+w[j+1][1][-1]-1 for i in (j-1,j+2))
    return ex,faces

def last_possible_due(trace):
    due=0
    for tt,v in enumerate(trace):
        for i in range(1,len(v)-1):
            if v[i]==(-1,const(2)) and all(v[j][0]<0 for j in (i-2,i-1,i+1,i+2) if 0<=j<len(v)) and 2<=i<=len(v)-3:
                # A conservative test: interior of a maximal unfed run iff both immediate neighbors are themselves unfed.
                due=max(due,tt+4)
    return due

def run():
    stats=Counter();leaves=[];profiles=Counter()
    for widths in product((1,2),repeat=4):
      for ds in (d for gaps in combinations(range(1,9),2) for d in permutations((0,)+gaps) if max(gaps[0],gaps[1]-gaps[0])<=4):
        n=sum(widths);w=[];ne=[];i=0
        for k,width in enumerate(widths):
            if k:w.extend(((1,const(1)),(1,const(2+ds[k-1]))))
            w.extend((-1,var(j)) for j in range(i,i+width))
            if width==2:ne.append(canon(sub(var(i),var(i+1))))
            i+=width
        stats['families']+=1
        def visit(v,ctx,t,trace):
            stats['nodes']+=1;stats['max_width']=max(stats['max_width'],len(v))
            assert all(min(b[:-1])>=0 and b[-1]>0 for _,b in v)
            assert all(b[-1]>=2 for s,b in v if s<0)
            assert all(not any(b[:-1]) or b[-1]>=7 for s,b in v)
            assert v[0][0]==v[-1][0]==-1 and min(v[0][1][-1],v[-1][1][-1])>=25
            ex,faces=inspect(v);assert ex==ds.count(t),(widths,ds,t,v,ex)
            assert min(faces,default=7)>=7
            stats['face_checks']+=len(faces)
            R=regular(v)
            if t>=max(ds)+2 and R and t>=last_possible_due(trace):
                H,C,cuts=R
                stats['leaves']+=1;stats['max_return']=max(stats['max_return'],t);stats['min_return_after_last']=min(stats.get('min_return_after_last',10**9),t-max(ds));stats['min_new_B']=min(stats.get('min_new_B',10**9),*( [v[j+1][1][-1] for j in cuts] or [10**9]))
                dH=H-n;dZ=H+C-n-3;profiles[dH,dZ]+=1
                assert all(v[j+1][1][-1]>=6 for j in cuts)
                # All positive endpoint events conservatively detected via G2.
                E2=Es=0;unpaid=0
                for tt,vv in enumerate(trace):
                    unfed=[s<0 and 0<i<len(vv)-1 and vv[i-1][0]<0 and vv[i+1][0]<0 for i,(s,b) in enumerate(vv)]
                    for i in range(len(vv)):
                        if not unfed[i] or (i>0 and unfed[i-1]):continue
                        j=i+1
                        while j<len(vv) and unfed[j]:j+=1
                        W=[b for s,b in vv[i:j]];stats['flip_checks']+=1
                        assert all(b==const(2) or b[-1]>=4 for b in W)
                        assert all(not any(b[:-1]) or b[-1]>=7 for b in W)
                        if len(W)>=2:
                            E2+=W[0]==W[-1]==const(2)
                            Es+=const(2) in (W[0],W[-1]) and (W[-1] in tuple(map(const,(4,5,6))) or W[-1]==const(2) and W[-2]==const(4))
                        unpaid+=sum(b==const(2) for b in W[1:-1]) if tt+4>t else 0
                stats['E2_candidates']+=E2;stats['Es_candidates']+=Es;stats['unpaid_candidates']+=unpaid
                row=dict(widths=widths,ds=ds,t=t,eq=ctx[0],ne=ctx[1],trace=trace+[v],dH=dH,dZ=dZ,E2=E2,Es=Es,unpaid=unpaid)
                leaves.append(row)
                assert dH<=0 and dZ<=0 and E2==Es==unpaid==0,(widths,ds,t,row)
                return
            assert t<14,(widths,ds,t,v)
            for z,c in step(v,ctx,stats):visit(z,c,t+1,trace+[v])
        visit(tuple(w),((),tuple(ne)),0,[])
    print('stats',dict(stats),'profiles',dict(profiles),'all assertions passed')
    with open('triple_leaves.json','w') as f:json.dump(leaves,f,separators=(',',':'))
if __name__=='__main__':run()
