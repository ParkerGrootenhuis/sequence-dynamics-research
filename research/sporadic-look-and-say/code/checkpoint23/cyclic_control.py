"""Independent earlier cyclic code coordinates, using unchanged historical builder."""
from pathlib import Path
import sys
from verify_closure import ClosureExchange,Triality,audit
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'checkpoint04'))
from mixing import Algebra,frame_adapt
B=Algebra();frame_adapt(B)
J=ClosureExchange(B,verbose=True)
print('independent cyclic coordinates complete',audit(J,Triality(B),full=False),flush=True)
