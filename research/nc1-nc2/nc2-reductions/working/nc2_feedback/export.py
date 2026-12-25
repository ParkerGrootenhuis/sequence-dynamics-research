import json,sys,csv,statistics,collections as C
from pathlib import Path
D=Path(__file__).parent
sys.path.insert(0,str(D.parent/'nc2_reduction'))
from verify_reduction import verify,quotient
from anticipate import signal
old=json.load(open(D.parent/'nc2_reduction/maximal_graph.json'));S0=old['states'];E0=old['ordered_edges'];cuts={tuple(map(int,l.split())) for l in open(D/'cuts.out')};assert all((E0[a][-1],E0[b][0]) in cuts for a,b in cuts)
S=[(0,)];ids={(0,):0};E=[]
for s in S:
 out=[j for i in s for j in E0[i]];start=0;r=[]
 for k in range(1,len(out)+1):
  if k==len(out) or (out[k-1],out[k]) in cuts:
   q=tuple(out[start:k]);start=k
   if q not in ids:ids[q]=len(S);S.append(q)
   r.append(ids[q])
 E.append(r)
W=[(bytes(v for j in s for v in S0[j][0]),signal(*S0[s[0]][1]),signal(*S0[s[-1]][2])) for s in S]
verify(W,E);q=quotient(W,E,False);p=quotient(W,E,True)
print('states',len(S),'words',len({s[0] for s in W}),'max',max(len(s[0]) for s in W),'median',statistics.median(len(s[0]) for s in W),'total',sum(len(s[0]) for s in W),'population',len(q['weights']),'ordered',len(p['weights']),'cuts',len(cuts),flush=True)
json.dump(q,open(D/'population_quotient.json','w'),separators=(',',':'));json.dump({'states':[[list(w),l,r] for w,l,r in W],'ordered_edges':E},open(D/'graph.json','w'),separators=(',',':'));json.dump({'compound_states':S,'ordered_edges':E,'cuts':sorted(cuts)},open(D/'compound.json','w'),separators=(',',':'))
first={0:0};todo=[0]
for i in todo:
 for j in E[i]:
  if j not in first:first[j]=first[i]+1;todo.append(j)
print('last arrival',max(first.values()),'count',sum(v==max(first.values()) for v in first.values()))
with open(D/'catalogue.csv','w') as f:
 w=csv.writer(f);w.writerow(['state','word','length','left_signal','right_signal','offspring','first_generation'])
 for i,(a,l,r) in enumerate(W):w.writerow([i,' '.join(map(str,a)),len(a),json.dumps(l),json.dumps(r),' '.join(map(str,E[i])),first[i]])
