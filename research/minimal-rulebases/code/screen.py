from itertools import groupby
import csv
from pathlib import Path
ROOT=Path(__file__).parent
RULES={
 'edge_difference':('1+abs(p-l)',lambda p,k,l,v,u,w:1+abs(p-l)),
 'run_gradient':('k+abs(p-l)',lambda p,k,l,v,u,w:k+abs(p-l)),
 'roughness':('1+max(p,k,l)-min(p,k,l)',lambda p,k,l,v,u,w:1+max(p,k,l)-min(p,k,l)),
 'minimum':('min(nonzero p,k,l)',lambda p,k,l,v,u,w:min(x for x in (p,k,l) if x)),
 'median':('median(p,k,l)',lambda p,k,l,v,u,w:max(1,p+k+l-min(p,k,l)-max(p,k,l))),
 'local_range':('1+abs(k-l)',lambda p,k,l,v,u,w:1+abs(k-l)),
 'value_gradient':('1+abs(u-w)',lambda p,k,l,v,u,w:1+abs(u-w)),
 'value_difference':('1+abs(v-w)',lambda p,k,l,v,u,w:1+abs(v-w)),
 'mixed_difference':('1+abs(k-w)',lambda p,k,l,v,u,w:1+abs(k-w)),
 'parity':('1+(p+k+l)%2',lambda p,k,l,v,u,w:1+(p+k+l)%2),
 'xor':('max(1,p xor k xor l)',lambda p,k,l,v,u,w:max(1,p^k^l)),
 'equal_neighbors':('k+int(p==l)',lambda p,k,l,v,u,w:k+(p==l)),
 'min_plus':('k+min(p,l)',lambda p,k,l,v,u,w:k+min(p,l)),
 'peak':('k+int(k>p and k>l)',lambda p,k,l,v,u,w:k+(k>p and k>l)),
 'valley':('k+int(k<p and k<l)',lambda p,k,l,v,u,w:k+(k<p and k<l)),
 'second_difference':('1+abs(p+l-2*k)',lambda p,k,l,v,u,w:1+abs(p+l-2*k)),
}
def step(s,f):
 a=[(v,sum(1 for _ in g)) for v,g in groupby(s)]; out=[]
 for i,(v,k) in enumerate(a):
  u,p=a[i-1] if i else (0,0);w,l=a[i+1] if i+1<len(a) else (0,0)
  out.extend((f(p,k,l,v,u,w),v))
 return tuple(out)
def main():
 rows=[]; history=[]
 for name,(formula,f) in RULES.items():
  s=(1,);lens=[];seen={};maxv=1;cycle='';reason='generation cap'
  for t in range(151):
   lens.append(len(s));maxv=max(maxv,max(s));history.append((name,t,len(s),max(s)))
   if s in seen:cycle=f'{seen[s]}:{t-seen[s]}';reason='exact cycle';break
   if len(s)>=150000:reason='population cap';break
   if len(s)<=5000:seen[s]=t
   if t<150:s=step(s,f)
  span=min(20,t);factor=(lens[-1]/lens[-1-span])**(1/span) if span else 1
  row=(name,formula,t,len(s),maxv,round(factor,9),cycle,reason,' '.join(map(str,lens[:18])))
  rows.append(row);print(row,flush=True)
 for filename,header,data in [('run_summary.csv',['rule','count','generation','population','max_value_seen','last_window_factor','cycle_start:period','stop','initial_lengths'],rows),('run_history.csv',['rule','generation','population','max_value'],history)]:
  with open(ROOT/filename,'w') as f:w=csv.writer(f);w.writerow(header);w.writerows(data)
if __name__=='__main__':main()
