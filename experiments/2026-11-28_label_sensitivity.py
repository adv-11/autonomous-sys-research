"""GPT Sol: exact aggregate sensitivity scenarios; no annotation or rematching."""
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
source = ROOT / 'docs/research/2026-11-15_bdd_clearday_transfer/B_1280.json'
d = json.loads(source.read_text())
p = {c: {k: int(v) for k,v in d['transfer']['0.8']['val:'+c]['operating'].items() if k in ('tp','fp','gt','images')} for c in ('clear_day','night')}
def ceil(x):
    return -(-x.numerator // x.denominator)
def recall(t,g,k=0,h=0,delete=0,matched_delete=0,geometry=0):
    return F(t+h-matched_delete+geometry, g+k-delete)
# Direction is not fixed: additions above/below current recall raise/lower recall.
assert recall(6,10,2,2)>F(6,10)>recall(6,10,2,0)
assert recall(6,10,5,3)==F(6,10)
assert recall(6,10)==F(6,10)
assert recall(6,10,delete=2)==F(3,4)
assert recall(6,10,delete=2,matched_delete=2)==F(1,2)
assert recall(6,10,geometry=1)==F(7,10)
a,b = p['clear_day'],p['night']
rd,rn=F(a['tp'],a['gt']),F(b['tp'],b['gt'])
gap=rd-rn
rows=[]
for fraction in (F(1,2), F(1)):
    up=rn+fraction*gap
    down=rd-fraction*gap
    # Each is a one-sided scenario with all other quantities held fixed.
    cases=[('night','add_all_matched',ceil((up*b['gt']-b['tp'])/(1-up))),
           ('night','delete_only_unmatched',ceil(b['gt']-F(b['tp'],1)/up)),
           ('night','geometry_net_TP_gain',ceil(up*b['gt']-b['tp'])),
           ('clear_day','add_all_unmatched',ceil(F(a['tp'],1)/down-a['gt'])),
           ('clear_day','delete_only_matched',ceil((a['tp']-down*a['gt'])/(1-down))),
           ('clear_day','geometry_net_TP_loss',ceil(a['tp']-down*a['gt']))]
    for condition,kind,n in cases:
        z=p[condition]; t,g=z['tp'],z['gt']
        def value(x):
            if kind=='add_all_matched': return recall(t,g,x,x)
            if kind=='add_all_unmatched': return recall(t,g,x,0)
            if kind=='delete_only_unmatched': return recall(t,g,delete=x)
            if kind=='delete_only_matched': return recall(t,g,delete=x,matched_delete=x)
            return recall(t,g,geometry=x if condition=='night' else -x)
        target=up if condition=='night' else down
        passes=lambda x: value(x)>=target if condition=='night' else value(x)<=target
        assert n>0 and passes(n) and not passes(n-1)
        if kind=='add_all_matched': assert n<=z['fp']
        if kind=='delete_only_unmatched': assert n<=g-t
        if kind=='delete_only_matched': assert n<=t
        if kind=='geometry_net_TP_gain': assert n<=min(g-t,z['fp'])
        if kind=='geometry_net_TP_loss': assert n<=t
        rows.append(dict(gap_fraction_removed=float(fraction),condition=condition,scenario=kind,minimum_changes=n,corrected_recall=float(value(n)),fraction_original_gt=n/g))
precision=[]
for c,z in p.items():
    r=z['tp']/z['gt']; prevalence=z['gt']/z['images']
    for n in (200,400,800):
        precision.append(dict(condition=c,images=n,expected_people_at_observed_density=n*prevalence,illustrative_iid_halfwidth=1.96*(r*(1-r)/(n*prevalence))**.5))
out=dict(author='GPT Sol',source=str(source.relative_to(ROOT)),source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),operating_point='YOLO11s B 1280 seed0 source recall 0.80',counts=p,gap=float(gap),scenarios=rows,precision_illustrations=precision,checks='sign/neutral-addition/deletion/geometry algebra; every integer boundary checked at n and n-1',limitations='One-sided algebra only; fixed assignments except specified net TP change; not audited labels, uncertainty bounds, or per-box geometry predictions.')
folder=ROOT/'results/2026-11-28_label_sensitivity'; folder.mkdir(exist_ok=True)
(folder/'audit.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
