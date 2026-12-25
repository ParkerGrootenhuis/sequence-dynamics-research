"""Extract the pre-return shielding certificate from literal/accelerated trace."""
import ast
from event_tail import stable
from deadline_audit import cuts
rows={}
for line in open('tie_trace.log'):
 if line.startswith('TRACE '):
  _,t,w=line.split(' ',2);rows[int(t)]=ast.literal_eval(w)
t=57712;w=rows[t];cs=cuts(w);ds=[t+w[i]-2 for i in cs];d=94355
l,r=[j for j,v in enumerate(ds) if v==d];j=min(range(l+1,r),key=lambda j:ds[j]);e=ds[j];h=e-t
assert ds[l+1:r].count(e)==1
L=w[cs[j-1]+1:cs[j]-1];R=w[cs[j]+1:cs[j+1]-1]
assert all(v<0 for v in L+R) and len(L) in (1,2) and len(R) in (1,2)
assert min(ds[j-1],ds[j+1])-e>=5
assert all(-v+h+1>=7 for v in (L[-1],R[0]))
a=([-L[-1]+h+1] if len(L)==2 else [])+([-R[0]+h+1] if len(R)==2 else [])
offsets=[v+1 for v in a[:-1]]+([a[-1]-(len(R)==2)] if a else [])
assert max(offsets)>d-e
pred=e+max(offsets);assert pred==101845
print('PASS birth',t,'tie',d,'intermediate expiry',e,'countdown',h,'guards',ds[j-1],ds[j+1],'colonies',L,R,'flipped large entries',a,'predicted barrier',pred,'margin',pred-d)
assert any(61696+rows[61696][i]-2==pred for i in cuts(rows[61696]))
