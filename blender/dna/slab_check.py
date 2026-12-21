# Score one of OUR builds against the D2 deep-study bands. Run deep_study.py on our .blend first:
#   blender -b <ours.blend> --python deep_study.py -- deep_ours/<id>.json ours
#   python slab_check.py deep_ours/<id>.json
# Prints PASS/LOW/HIGH per metric vs p10..p90 of the same arch; any LOW on the starred metrics = slab risk.
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from deep_agg_metrics import metrics, arch
H = os.path.dirname(os.path.abspath(__file__))
A = json.load(open(os.path.join(H, 'deep', 'AGG.json')))['arch']
d = json.load(open(sys.argv[1])); m = metrics(d); a = arch(d['L_mm']); B = A[a]
STAR = {'fill', 'chamf_per_sec', 'wsteps', 'W_cv', 'side_layers', 'chg100', 'holes', 'chamfer', 'top_layers'}
bad = 0
print(f'{os.path.basename(sys.argv[1])}  arch={a}  L={d["L_mm"]:.0f}mm')
for k, v in m.items():
    if k not in B or B[k] is None or v is None: continue
    lo, mid, hi = B[k]
    s = 'LOW ' if v < lo else 'HIGH' if v > hi else 'ok  '
    if k == 'fill': s = 'HIGH' if v > hi else 'ok  ' if v >= lo else 'LOW '   # high fill = boxy
    flag = '*' if k in STAR else ' '
    if flag == '*' and ((k == 'fill' and s == 'HIGH') or (k != 'fill' and s == 'LOW ')): bad += 1
    print(f' {flag} {s} {k:16s} {v:8.2f}   D2 {lo:g} / {mid:g} / {hi:g}')
print('SLAB RISK' if bad >= 2 else 'within D2 bands', f'({bad} starred misses)')
