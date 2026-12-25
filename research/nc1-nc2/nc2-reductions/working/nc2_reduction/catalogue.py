import json,csv
from collections import Counter
from pathlib import Path
D=Path(__file__).parent
from verify_reduction import quotient
old=json.load(open(D/'neighbour_count_poly/graph2.json'))
S=[(bytes(a),tuple(l),tuple(r)) for a,l,r in old['states']]
E=[[int(j) for j,c in row.items() for _ in range(c)] for row in old['edges']]
q=quotient(S,E);json.dump(q,open(D/'original_population_quotient.json','w'),separators=(',',':'))
d=json.load(open(D/'maximal_graph.json'));S=d['states'];E=d['ordered_edges'];n=len(S)
seen={0:0};todo=[0]
for i in todo:
 for j in E[i]:
  if j not in seen:seen[j]=seen[i]+1;todo.append(j)
assert len(todo)==n
wids={};wf={};wc=Counter()
for i,(a,l,r) in enumerate(S):
 w=tuple(a);j=wids.setdefault(w,len(wids)+1);wf[w]=min(wf.get(w,seen[i]),seen[i]);wc[w]+=1
with open(D/'NC2_reduced_states.csv','w') as f:
 w=csv.writer(f);w.writerow(['state_id_zero_based','word_id_one_based','length','first_generation_seed_0','word','left_preperiod','left_period','right_preperiod','right_period','ordered_offspring_state_ids_zero_based'])
 for i,(a,l,r) in enumerate(S):w.writerow([i,wids[tuple(a)],len(a),seen[i],*[' '.join(map(str,x)) for x in (a,l[0],l[1],r[0],r[1],E[i])]])
with open(D/'NC2_element_words.csv','w') as f:
 w=csv.writer(f);w.writerow(['word_id_one_based','length','first_generation_seed_0','number_of_context_states','word'])
 for a,j in wids.items():w.writerow([j,len(a),wf[a],wc[a],' '.join(map(str,a))])
print('last state',[(i,len(S[i][0]),S[i]) for i in range(n) if seen[i]==max(seen.values())]);print('last words',[(wids[a],len(a)) for a in wids if wf[a]==max(wf.values())]);print('total length reduction',1-sum(len(x[0]) for x in S)/sum(len(x[0]) for x in old['states']))
