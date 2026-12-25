"""Recheck both square certificates and finite cases of the central kernel bound."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'checkpoint14'))
from verify_square_certificate import check
for g in (False,True):check(g)
for k in range(1,9):
    possible=[]
    for b in range(1<<k):
        trivial=[u for u in range(1,1<<k) if not (u&b).bit_count()%2]
        assert len(trivial)==(1<<(k-int(b!=0)))-1
        if not trivial or 24%(1<<(24-12))==0:possible.append(b)
    print('kernel rank',k,'possible square vectors',possible)
    assert possible==([1] if k==1 else [])
