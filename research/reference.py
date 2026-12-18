from itertools import groupby
from pathlib import Path
import csv
ROOT=Path(__file__).parent
# Each individual variant changes exactly one step; default is RG-F.
VARIANTS=['RG-F','gain_one','gain_three','red_only_fusion','one_pass_fusion','difference_red','peak_red','one_neighbor']
def step(s, ids, nextid, variant):
 n=len(s); a=list(s); c={}; demand={}
 for i,x in enumerate(s):
  if x>=0:continue
  donors=[j for j in (i-1,i+1) if 0<=j<n and s[j]>0]
  if len(donors)==2 or (variant=='one_neighbor' and donors):
   c[i]=donors
   for j in donors:demand[j]=demand.get(j,0)+1
 fed={i for i,ds in c.items() if all(demand[j]<=s[j] for j in ds)}
 for i in fed:
  gain=1 if variant=='gain_one' else 3 if variant=='gain_three' else len(c[i]);a[i]-=gain
  for j in c[i]:a[j]-=1
 t=[]; ti=[]
 for key,grp in groupby((i for i,x in enumerate(a) if x),lambda i:a[i] if a[i]>0 else (i,)):
  ix=list(grp)
  if isinstance(key,int):
   k=len(ix);count=1+abs(k-key) if variant=='difference_red' else k+1 if variant=='peak_red' else k
   t.extend((count,key));ti.extend((None,None))
  else:
   i=ix[0];t.append(a[i] if i in fed else -a[i]);ti.append(ids[i] if i in fed else None)
 while True:
  u=[];ui=[]
  for x,g in groupby(zip(t,ti),lambda z:z[0]):
   z=list(g);k=len(z)
   if k==1 or (variant=='red_only_fusion' and x<0):
    u.extend([x]*k);ui.extend(i for _,i in z)
   else:
    u.append(-abs(x)*k);ui.append(nextid);nextid+=1
  if len(u)==len(t) or variant=='one_pass_fusion':return tuple(u),tuple(ui),nextid
  t,ti=u,ui

def main():
 # Baseline reference from the supplied archive.
 from rgf_reference import step as ref
 rows=[];history=[]
 for variant in VARIANTS:
  s=(1,);ids=(None,);nextid=0;birth={};best=0;best_info=None;seen={};lens=[];cycle='';reason='generation cap'
  for t in range(201):
   lens.append(len(s));greens=0;mass=0;oldest=0
   for x,i in zip(s,ids):
    mass+=abs(x)
    if x<0:
     greens+=1;assert i is not None
     if i not in birth:birth[i]=t
     age=t-birth[i];oldest=max(age,oldest)
     if age>best:best=age;best_info=(i,birth[i],t,-x)
   history.append((variant,t,len(s),greens,mass,max(map(abs,s)),oldest,best))
   if s in seen:cycle=f'{seen[s]}:{t-seen[s]}';reason='exact word cycle';break
   if len(s)>=40000:reason='population cap';break
   if len(s)<=2000:seen[s]=t
   if t<200:
    z,ids,nextid=step(s,ids,nextid,variant)
    if variant=='RG-F' and t<70:assert z==ref(s)
    s=z
   # discard extinct birth records to limit memory
   if t<200:birth={i:birth.get(i,t+1) for i in ids if i is not None}
  span=min(20,t);factor=(lens[-1]/lens[-1-span])**(1/span) if span else 1
  row=(variant,t,len(s),greens,mass,max(map(abs,s)),oldest,best,best_info,round(factor,9),cycle,reason,' '.join(map(str,lens[:15])))
  rows.append(row);print(row,flush=True)
 for filename,header,data in [('rg_summary.csv',['variant','generation','population','greens','mass','max_magnitude','oldest_living','longest_observed_age','record_identity_birth_last_magnitude','last_window_factor','cycle_start:period','stop','initial_lengths'],rows),('rg_history.csv',['variant','generation','population','greens','mass','max_magnitude','oldest_living','longest_observed_age'],history)]:
  with open(ROOT/filename,'w') as f:w=csv.writer(f);w.writerow(header);w.writerows(data)
if __name__=='__main__':main()
