import json,sys,csv,collections as C,statistics
from pathlib import Path
D=Path(__file__).parent
# Verify physical states using literal NC2 rule, independently of coarsening algorithm.
sys.path.insert(0,str(D.parent/'nc2_reduction'))
from verify_reduction import verify,quotient
from anticipate import signal
old=json.load(open(D.parent/'nc2_reduction/maximal_graph.json'))
new=json.load(open(D/'best_compound.json')); E=new['ordered_edges'];raw=old['states'];S=[]
for s in new['compound_states']:
 w=bytes(v for j in s for v in raw[j][0]);L=signal(*raw[s[0]][1]);R=signal(*raw[s[-1]][2]);S.append((w,L,R))
print('unique states',len(set(S)), 'words',len({w for w,l,r in S}),'max length',max(len(w) for w,l,r in S),'median',statistics.median(len(w) for w,l,r in S),'total',sum(len(w) for w,l,r in S),flush=True)
verify(S,E)
q=quotient(S,E,False);o=quotient(S,E,True)
json.dump(q,open(D/'optimized_population_quotient.json','w'),separators=(',',':'))
json.dump({'states':[[list(w),l,r] for w,l,r in S],'ordered_edges':E},open(D/'optimized_graph.json','w'),separators=(',',':'))
# Timed grammar: every entry state follows unary transitions until first actual split.
def delays(E,words):
 branch=[i for i,r in enumerate(E) if len(r)>1];ports=sorted({0}|{j for i in branch for j in E[i]}); ids={i:k for k,i in enumerate(ports)};rows=[]
 for i in ports:
  path=[i]
  while len(E[path[-1]])==1:
   j=E[path[-1]][0];assert j not in path;path.append(j)
  rows.append({'phases':path,'duration':len(path),'offspring':[ids[j] for j in E[path[-1]]]})
 # independently compare literal state list to timed ports through 24
 active=[(ids[0],0)];full=[0]
 for t in range(25):
  assert [rows[p]['phases'][a] for p,a in active]==full
  active=[x for p,a in active for x in ([(p,a+1)] if a+1<rows[p]['duration'] else [(j,0) for j in rows[p]['offspring']])]
  full=[j for i in full for j in E[i]]
 print('timed grammar',len(branch),'branching',len(ports),'ports',max(r['duration'] for r in rows),'max duration',sum(len(r['offspring']) for r in rows),'timed rule edges',flush=True)
 return {'ports':ports,'rules':rows,'phase_words':words,'root':ids[0]}
for name,d in [('maximal',old),('optimized',{'states':[[list(w),l,r] for w,l,r in S],'ordered_edges':E})]:
 print(name,flush=True);out=delays(d['ordered_edges'],[s[0] for s in d['states']]);json.dump(out,open(D/(name+'_timed_grammar.json'),'w'),separators=(',',':'))
# arrival generations and exported catalogue
first={0:0};todo=[0]
for i in todo:
 for j in E[i]:
  if j not in first:first[j]=first[i]+1;todo.append(j)
print('last arrival',max(first.values()),'count',sum(v==max(first.values()) for v in first.values()),flush=True)
with open(D/'optimized_catalogue.csv','w') as f:
 w=csv.writer(f);w.writerow(['state','word','length','left_signal','right_signal','offspring','first_generation'])
 for i,(a,l,r) in enumerate(S):w.writerow([i,' '.join(map(str,a)),len(a),json.dumps(l),json.dumps(r),' '.join(map(str,E[i])),first[i]])
