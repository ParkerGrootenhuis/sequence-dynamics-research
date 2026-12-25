"""Repeat the previous patch calculation with just one transposition."""
import sys,json
from pathlib import Path
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parent/'checkpoint15'))
import recursive_cubic as r
greedy='--greedy' in sys.argv
if greedy:
    sys.path.insert(0,str(base.parent/'checkpoint10'))
    from greedy_bridge import discover,shell,algebra
    N,C=discover()
    data=shell(N,C)
    algebra.build=lambda:data
B=r.Algebra()
r.frame_adapt(B)
r.PERMS=((0,1,2,3),(0,2,1,3))
changes=r.solve(r.Patch(B))
(base/('exchange_greedy.json' if greedy else 'exchange.json')).write_text(json.dumps(changes,indent=2)+'\n')
