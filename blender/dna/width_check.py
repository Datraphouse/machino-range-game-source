# Width gate (user rule: never too flat). Targets from 129 measured D2 guns: body width median 52 mm (quartiles 43/52/62),
# body width / length median 0.065, body width / height median 0.18. Ours must sit at or above the D2 median.
import json, sys
d = json.load(open(sys.argv[1])); L, H, bw = d['L_mm'], d['H_mm'], d['body_w_median']
need_bw = 48.0 if L < 800 else 55.0
rows = [('body width mm', bw, need_bw), ('body width / length', bw / L, 0.068), ('body width / height', bw / H, 0.18)]
bad = 0
for n, v, t in rows:
    ok = v >= t; bad += not ok
    print('  %-4s %-22s %7.3f   need >= %.3f' % ('ok' if ok else 'THIN', n, v, t))
print('WIDTH OK' if not bad else 'TOO FLAT (%d width misses) - widen the body before reporting' % bad)
