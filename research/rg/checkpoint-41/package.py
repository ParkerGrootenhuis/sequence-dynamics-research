"""Build a small RG-only handoff, preserving every old member in-place or in RG40 archive/history."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from hashlib import sha256
import json, io
root=Path(__file__).resolve().parent; data=root.parent
oldpath=data/'One_Sided_RG_Working_Handoff_RG40.zip'
old={}
with ZipFile(oldpath) as z:
    assert z.testzip() is None
    old={n:z.read(n) for n in z.namelist() if not n.endswith('/')}
for n,i in json.loads(old['MANIFEST.json'])['files'].items():
    assert len(old[n])==i['bytes'] and sha256(old[n]).hexdigest()==i['sha256'],n
rg40name='archives/One_Sided_RG_40_Triple_Overlap_Birth_Credits.zip'
with ZipFile(io.BytesIO(old[rg40name])) as z:
    for n,b in old.items():
        if n.startswith('current/'):assert b==z.read(n.removeprefix('current/')),n
files=['CHECKPOINT_41.md','START_HERE.md','parity.py','parity.log','mixed.py','mixed.log','mixed13.log','mixed_leaves.json','mixed_witnesses.json','replay_mixed.py','replay_mixed.log','reference.py','event_tail.py','tail8687.txt','symbolic_overlap.py','triple.py','replay.py','audit_tail.py','deadline_audit.py','deadline_audit_v1.py','deadline35.log','deadline35_result.json','parity35.log','deadline_audit_result.json','parity_test.log','package.py']
current={n:(root/n).read_bytes() for n in files}
standalone=data/'One_Sided_RG_Checkpoint_41.zip'
with ZipFile(standalone,'w',ZIP_DEFLATED,compresslevel=9) as z:
    for n,b in current.items():z.writestr(n,b)
new={n:b for n,b in old.items() if not n.startswith('current/') and n not in ('MANIFEST.json','START_HERE.md','RG_CHECKPOINTS.md')}
for n in ('MANIFEST.json','START_HERE.md','RG_CHECKPOINTS.md'):
    new['history/rg40_indexes/'+n]=old[n]
new['archives/One_Sided_RG_41_Parity_Capacity.zip']=standalone.read_bytes()
new.update({'current/'+n:b for n,b in current.items()})
new['one_sided_rg_latest/CHECKPOINT_41.md']=current['CHECKPOINT_41.md']
new['one_sided_rg_latest/START_HERE_41.md']=current['START_HERE.md']
for n in ('parity35.log','parity.log','mixed.log','replay_mixed.log'):
    new['one_sided_rg_latest/'+n.removesuffix('.log')+'_41.log']=current[n]
new['proof_guides/one_sided_rg_history/41_Parity_Capacity_and_Shielding.md']=current['CHECKPOINT_41.md']
new['RG_CHECKPOINTS.md']=old['RG_CHECKPOINTS.md']+b'\n\n## Checkpoint 41 (current)\n- `archives/One_Sided_RG_41_Parity_Capacity.zip` -- analytic resonance capacity, permanent shielding, mixed triple overlap, exact 10^35 orbit audit. Latest report `one_sided_rg_latest/CHECKPOINT_41.md`.\n'
new['START_HERE.md']=b'''# One-sided RG -- lightweight working handoff RG41

Scope: normalized one_neighbor rule, seed R1=(1,), target N(t)=4 sqrt(t/3)+O(log t). Only the RG project is included. Other sequence research remains unchanged in the previously saved combined archive. Full asymptotic OPEN; subjective research estimate 94%, not a measured fraction of a proof.

## Read first
1. `current/CHECKPOINT_41.md`: analytic arbitrary-width parity capacity and permanent shielding ledger, mixed triple overlaps, exact 10^35 orbit audit.
2. `one_sided_rg_latest/CHECKPOINT_36.md` and `CHECKPOINT_37.md` (same directory): compensated potentials and endpoint budgets.
3. `proof_guides/one_sided_rg_history/34_Protected_Bulk_and_Logarithmic_Tail.md`: inherited fixed-tail and bulk theorems.
4. RG38 maturity, RG39 pair overlap, RG40 triple overlap and counterexample reports in `one_sided_rg_latest/` or numbered history.

## Next attack
The new identity is P(T)+Q(T)=P(t0)+A(T)-S(T); E2(T)<=Q(T). Prove a seed-specific logarithmic bound on A-S or Q, and on Es (or immature captures and nonadjacent young witnesses). The single observed visible tie was shielded, but this does not prove all ties are shielded. Do not discard RG40's neutral-triple counterexample. No global cluster cover or independent full audit of inherited proofs has been established.

## Reproduce
Extract this package and enter `current/`. Run `python parity.py`, `python mixed.py`, `python replay_mixed.py`, and `python deadline_audit.py 100000000000000000000000000000000000` (Python 3 with assertions). All traces, sources, witness assignments and logs are included. Finite orbit results remain conditional on the archived bulk/acceleration framework.

## Preservation
All 41 proof reports, executable archives RG26-41, and convenience reports/logs are present. The former `current/` (RG40) is preserved byte-for-byte inside its standalone archive already in `archives/`; superseded indexes are preserved in `history/rg40_indexes/`. The large optional RG-only historical archives 01-25 remain in `One_Sided_RG_Historical_Archives_01_to_25.zip`, not included here. The RG40 handoff and all-sequence archive remain unchanged. Run `python verify_handoff.py` from the extracted root for integrity checks.
'''
# Verify preservation of old bytes either in place, the old archive, or history.
for n,b in old.items():
    if n.startswith('current/'):continue # verified above and archive retained unchanged
    if n in ('MANIFEST.json','START_HERE.md','RG_CHECKPOINTS.md'):assert new['history/rg40_indexes/'+n]==b
    else:assert new[n]==b,n
new['MANIFEST.json']=json.dumps({'source':oldpath.name,'files':{n:{'bytes':len(b),'sha256':sha256(b).hexdigest()} for n,b in sorted(new.items())}},indent=2).encode()
out=data/'One_Sided_RG_Working_Handoff_RG41.zip'
with ZipFile(out,'w',ZIP_DEFLATED,compresslevel=9) as z:
    for n,b in sorted(new.items()):z.writestr(n,b)
def recursive(b):
    with ZipFile(io.BytesIO(b)) as z:
        assert z.testzip() is None
        return 1+sum(recursive(z.read(n)) for n in z.namelist() if n.lower().endswith('.zip'))
with ZipFile(out) as z:
    m=json.loads(z.read('MANIFEST.json'))
    for n,i in m['files'].items():
        b=z.read(n);assert len(b)==i['bytes'] and sha256(b).hexdigest()==i['sha256'],n
    assert set(z.namelist())==set(m['files'])|{'MANIFEST.json'}
nested=recursive(out.read_bytes());assert recursive(standalone.read_bytes())==1
print('PASS:',len(old),'previous entries preserved (including archived current and old indexes);',len(new),'new entries;',nested,'recursive ZIPs including outer; 41 reports; standalone',standalone.stat().st_size,'bytes; working',out.stat().st_size,'bytes')
