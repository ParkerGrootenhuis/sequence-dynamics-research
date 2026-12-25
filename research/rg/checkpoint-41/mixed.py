"""Exact affine certificate for mixed tied/distinct triple expiries.
Conservative branch cover, unrestricted upper magnitude. Adapted from RG40.
"""
import symbolic_overlap as affine
affine.BASE=14
from symbolic_overlap import *
from triple import inspect,last_possible_due
from itertools import permutations,product
from collections import Counter
import json

def run():
 stats=Counter(); profiles=Counter(); leaves=[]
 for widths in product((1,2),repeat=4):
  for h in range(1,5):
   for ds in sorted(set(permutations((0,0,h)))|set(permutations((0,h,h)))):
    n=sum(widths); w=[]; ne=[];i=0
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
     assert v[0][0]==v[-1][0]==-1 and min(v[0][1][-1],v[-1][1][-1])>=14
     ex,faces=inspect(v);assert ex==ds.count(t),(widths,ds,t,v,ex)
     assert min(faces,default=7)>=7
     stats['face_checks']+=len(faces)
     R=regular(v)
     if t>=max(ds)+2 and R and t>=last_possible_due(trace):
      H,C,cuts=R;dH=H-n;dZ=H+C-n-3
      stats['leaves']+=1;stats['max_return']=max(stats['max_return'],t)
      assert all(v[j+1][1][-1]>=7 for j in cuts)
      stats["min_new_B"]=min(stats.get('min_new_B',10**9),*([v[j+1][1][-1] for j in cuts] or [10**9]))
      E2=Es=unpaid=0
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
      stats['E2_candidates']+=E2;stats['Es_candidates']+=Es
      stats['max_delta_Z']=max(stats.get('max_delta_Z',-999),dZ)
      profiles[dH,dZ,E2,Es]+=1
      assert Es==unpaid==0 and E2<=1 and dH<=E2 and dZ<=1,(widths,ds,t,dH,dZ,E2,Es)
      leaves.append(dict(widths=widths,ds=ds,t=t,eq=ctx[0],ne=ctx[1],trace=trace+[v],dH=dH,dZ=dZ,E2=E2,Es=Es))
      return
     assert t<9,(widths,ds,t,v)
     for z,c in step(v,ctx,stats):visit(z,c,t+1,trace+[v])
    visit(tuple(w),((),tuple(ne)),0,[])
 print('PASS',dict(stats),'profiles',dict(profiles))
 json.dump(leaves,open('mixed_leaves.json','w'),separators=(',',':'))
if __name__=='__main__':run()
