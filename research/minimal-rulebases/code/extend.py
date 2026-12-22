from screen import step as runstep,RULES
from rg_screen import step as rgstep
from pathlib import Path
import csv
root=Path(__file__).parent
s=(1,); ids=(None,); nextid=0; birth={}; best=0; record=None; rows=[]
for t in range(10001):
 for x,i in zip(s,ids):
  if i is not None:
   birth.setdefault(i,t)
   if t-birth[i]>best:best=t-birth[i];record=(i,birth[i],t,-x)
 oldest=max((t-birth[i] for i in ids if i is not None),default=0)
 j=ids.index(319) if 319 in ids else -1
 rows.append((t,len(s),sum(x<0 for x in s),sum(map(abs,s)),max(map(abs,s)),oldest,best,record,j,-s[j] if j>=0 else ''))
 if t<10000:
  s,ids,nextid=rgstep(s,ids,nextid,'one_neighbor');birth={i:birth.get(i,t+1) for i in ids if i is not None}
assert rows[-1][1]==238 and rows[-1][6]==9739 and rows[-1][-1]==12115
assert all(row[-2]>=0 for row in rows[261:]) and rows[260][-2]==-1
with open(root/'one_neighbor_extended.csv','w') as f:
 w=csv.writer(f);w.writerow(['generation','population','greens','mass','max_magnitude','oldest_living','longest_observed','record_identity_birth_last_magnitude','tracked_index','tracked_magnitude']);w.writerows(rows)
s=(1,); rows=[]
for t in range(3001):
 rows.append((t,len(s),max(s)))
 if t<3000:s=runstep(s,RULES['parity'][1])
assert rows[-1][1]==3012 and all(b[1]-a[1] in (0,2) for a,b in zip(rows[1:],rows[2:]))
with open(root/'parity_extended.csv','w') as f:
 w=csv.writer(f);w.writerow(['generation','population','max_value']);w.writerows(rows)
# Exact finite seed witness for the expanding periodic block.
s=(1,)
for t in range(7):s=runstep(s,RULES['mixed_difference'][1])
assert s[7:16]==(2,3,1)*3
# Exact two-step RG mass doubling: finite regression, theorem in report.
s=(1,);ids=(None,);nextid=0
for t in range(201):
 assert s==(((-1 if t%2 else 1)*2**((t+1)//2)),)
 s,ids,nextid=rgstep(s,ids,nextid,'difference_red')
print('Extended screens and exact seed witnesses passed.')
