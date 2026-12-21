# Ranks every gun by how many gates it fails: 5 tests (slab gate, width mm, width/length, width/height, flat-face share).
import json, sys, os, glob
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from deep_agg_metrics import metrics, arch
A = json.load(open(os.path.join(H, 'deep', 'AGG.json')))['arch']
STAR = ['fill', 'chamf_per_sec', 'wsteps', 'W_cv', 'side_layers', 'chg100', 'holes', 'chamfer', 'top_layers']
R = []
for f in glob.glob(os.path.join(H, 'audit', '*.json')):
    i = os.path.basename(f)[:-5]
    try: d = json.load(open(f)); m = metrics(d)
    except Exception as e: print('BAD', i, e); continue
    B = A[arch(d['L_mm'])]; miss = []
    for k in STAR:
        v = m.get(k)
        if v is None or B.get(k) is None: continue
        if (k == 'fill' and v > B[k][2]) or (k != 'fill' and v < B[k][0]): miss.append(k)
    L, Hh, w = d['L_mm'], d['H_mm'], d['body_w_median']
    wm = [w < (48 if L < 800 else 55), w / L < .068, w / Hh < .18]
    flat = m['flat'] > B['flat'][2]
    gates = (len(miss) < 2) + (not any(wm)) + (not flat)   # gates passed, of 3
    R.append((gates, -(len(miss) + sum(wm) + flat), i, L, w, w / L, w / Hh, m['flat'], m['chamfer'], miss, sum(wm)))
R.sort()
print(len(R), 'guns; passed 0 of 3:', sum(r[0] == 0 for r in R), ' 1:', sum(r[0] == 1 for r in R), ' 2:', sum(r[0] == 2 for r in R), ' 3:', sum(r[0] == 3 for r in R))
for g, s, i, L, w, a, b, fl, ch, miss, nw in R[:int(sys.argv[1]) if len(sys.argv) > 1 else 60]:
    print(f'{i:10s} pass {g}/3 misses {-s:2d} L{L:5.0f} w{w:5.1f} w/L {a:.3f} w/H {b:.3f} flat {fl:.2f} chamf {ch:.2f} widthmiss {nw} slab {",".join(miss)}')
json.dump([dict(id=r[2], gates=r[0], misses=-r[1]) for r in R], open(os.path.join(H, 'audit_rank.json'), 'w'))
