# Aggregate deep/*.json -> deep/AGG.json + deep/AGG.md (percentile bands per arch and per part role) + anatomy plates
import json, glob, os, sys
import numpy as np
from PIL import Image, ImageDraw
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(H, 'deep')
def arch(L): return 'sidearm' if L < 560 else 'compact' if L < 780 else 'rifle' if L < 1120 else 'long'
G = []
for f in sorted(glob.glob(os.path.join(OUT, '*__*.json'))):
    try: d = json.load(open(f)); d['_f'] = os.path.basename(f)[:-5]; d['arch'] = arch(d['L_mm']); G.append(d)
    except Exception: pass
def pct(v): v = [x for x in v if x is not None]; return [round(float(np.percentile(v, p)), 2) for p in (10, 50, 90)] if v else None
def metrics(d):
    S = [s for s in d['sections'] if s]
    W = np.array([s['w'] for s in S]); Hh = np.array([s['h'] for s in S])
    crown = [s['w85'] / s['w50'] for s in S if s['w50'] > 5 and s['w85'] > 0]
    return {'L': d['L_mm'], 'H/L': d['H_mm'] / d['L_mm'], 'W/L': d['W_mm'] / d['L_mm'], 'maxW': d['W_mm'], 'medW': float(np.median(W)),
            'W_cv': float(W.std() / W.mean()), 'fill': float(np.median([s['fill'] for s in S])), 'chamf_per_sec': float(np.median([s['chamfers'] for s in S])),
            'chamf_mm': float(np.median([s['chamfer_mm'] for s in S if s['chamfer_mm']] or [0])), 'crown_w85_w50': float(np.median(crown)) if crown else None,
            'islands': float(np.median([s['islands'] for s in S])), 'wsteps': d['width_steps_gt3mm'], 'flat': d['normals']['flat_lt5'],
            'soft': d['normals']['soft_5_25'], 'chamfer': d['normals']['chamfer_25_50'], 'side_flat_faces': d['flat_faces_by_dir']['side'],
            'side_layers': len(d['side']['layers_mm']), 'side_depth_mm': d['side']['max_depth_mm'], 'side_flatfrac': d['side']['flat_frac'],
            'chg100': d['side']['changes_per_100mm'], 'holes': d['side']['holes'], 'hole_frac': d['side']['hole_area_frac'],
            'top_layers': len(d['top']['layers_mm']), 'tris': d['tris'], 'parts': d['n_parts']}
M = {d['_f']: metrics(d) for d in G}
A = {}
for a in ('sidearm', 'compact', 'rifle', 'long', 'ALL'):
    ks = [k for k, d in zip(M, G) if a == 'ALL' or d['arch'] == a]
    if not ks: continue
    A[a] = {'n': len(ks), **{m: pct([M[k][m] for k in ks]) for m in M[ks[0]]}}
# width profile along length (normalised 0 rear .. 1 muzzle), per arch: median w/maxW, h/maxH
PROF = {}
for a in ('sidearm', 'compact', 'rifle', 'long'):
    rows = [d for d in G if d['arch'] == a]
    if not rows: continue
    w = np.full((len(rows), 60), np.nan); h = np.full((len(rows), 60), np.nan)
    for i, d in enumerate(rows):
        for j, s in enumerate(d['sections']):
            if s: w[i, j] = s['w'] / d['W_mm']; h[i, j] = s['h'] / d['H_mm']
    PROF[a] = {'w': [round(float(x), 2) for x in np.nanmedian(w, 0)[::3]], 'h': [round(float(x), 2) for x in np.nanmedian(h, 0)[::3]]}
# parts by role: span along length, width relative to body, height, z position
R = {}
for d in G:
    for p in d['parts']:
        r = R.setdefault(p['role'], {'n': 0, 'u0': [], 'u1': [], 'len': [], 'w_rel': [], 'w': [], 'h_relH': [], 'z0_relH': [], 'tris': [], 'arch': {}})
        r['n'] += 1; r['u0'].append(p['u0']); r['u1'].append(p['u1']); r['len'].append(p['u1'] - p['u0'])
        r['w'].append(p['w_mm']); r['w_rel'].append(p['w_mm'] / max(d['W_mm'], 1)); r['h_relH'].append(p['h_mm'] / d['H_mm'])
        r['z0_relH'].append(p['z0'] / d['H_mm']); r['tris'].append(p['tris']); r['arch'][d['arch']] = r['arch'].get(d['arch'], 0) + 1
RA = {k: {'n': v['n'], 'arch': v['arch'], **{m: pct(v[m]) for m in ('u0', 'u1', 'len', 'w', 'w_rel', 'h_relH', 'z0_relH', 'tris')}} for k, v in R.items()}
# depth-step sizes histogram (all guns): how proud are plates?
st = np.concatenate([np.array(d['side']['steps_mm']) for d in G if d['side']['steps_mm']])
step_hist = {str(k): int((st == k).sum()) for k in range(1, 12)}
# layer gaps > 1 (i.e. real steps between adjacent populated depth layers)
json.dump({'arch': A, 'profile': PROF, 'roles': RA, 'step_hist': step_hist, 'per_gun': M}, open(os.path.join(OUT, 'AGG.json'), 'w'), indent=1)
L = ['# D2 deep study aggregate', f'{len(G)} guns', '', '## Per-arch bands (p10 / p50 / p90)', '']
keys = list(next(iter(A.values())).keys())[1:]
L.append('| metric | ' + ' | '.join(f'{a} (n={A[a]["n"]})' for a in A) + ' |'); L.append('|---' * (len(A) + 1) + '|')
for m in keys: L.append(f'| {m} | ' + ' | '.join(' / '.join(f'{x:g}' for x in A[a][m]) if A[a][m] else '-' for a in A) + ' |')
L += ['', '## Width / height profile rear->muzzle (fraction of max, every 5%)', '']
for a, p in PROF.items(): L += [f'- {a} w: {p["w"]}', f'- {a} h: {p["h"]}']
L += ['', '## Part roles (p10 / p50 / p90)', '', '| role | n | u0 | u1 | len | w mm | w/maxW | h/H | z0/H | tris |', '|---|---|---|---|---|---|---|---|---|---|']
for k, v in sorted(RA.items(), key=lambda x: -x[1]['n']):
    L.append(f'| {k} | {v["n"]} | ' + ' | '.join('/'.join(f'{x:g}' for x in v[m]) for m in ('u0', 'u1', 'len', 'w', 'w_rel', 'h_relH', 'z0_relH', 'tris')) + ' |')
L += ['', '## Side depth step sizes (mm, count)', str(step_hist)]
open(os.path.join(OUT, 'AGG.md'), 'w').write('\n'.join(L))
# ---------- anatomy plates: side depth heatmap + width/height profile, 3 per arch ----------
def plate(d, tile=(560, 300)):
    npy = os.path.join(OUT, d['_f'] + '_side.npy')
    im = Image.new('RGB', tile, (18, 18, 22)); dr = ImageDraw.Draw(im)
    if os.path.exists(npy):
        D = np.load(npy); hit = D >= 0; v = np.clip(D / 0.03, 0, 1)
        rgb = np.zeros(D.shape + (3,), np.uint8)
        col = np.stack([255 * (1 - v), 80 + 120 * np.sin(v * 3.14), 255 * v], -1)
        rgb[hit] = col[hit].astype(np.uint8); rgb = rgb[::-1]
        a = Image.fromarray(rgb); a.thumbnail((tile[0] - 10, tile[1] - 80)); im.paste(a, (5, 5))
    S = [s for s in d['sections'] if s]
    if S:
        x0, y0, w0, h0 = 5, tile[1] - 70, tile[0] - 10, 60
        for k, key, c in ((0, 'w', (120, 220, 120)), (1, 'h', (230, 170, 80))):
            mx = max(s[key] for s in S)
            pts = [(x0 + s['u'] * w0, y0 + h0 - s[key] / mx * h0) for s in S]
            dr.line(pts, fill=c, width=2)
    m = M[d['_f']]
    dr.text((8, tile[1] - 14), f"{d['_f'][:34]}  L{d['L_mm']:.0f} W{d['W_mm']:.0f}  fill{m['fill']:.2f} chg{m['chg100']:.1f}/100mm lay{m['side_layers']} holes{m['holes']}", fill=(235, 235, 235))
    return im
pick = []
for a in ('sidearm', 'compact', 'rifle', 'long'):
    rows = sorted([d for d in G if d['arch'] == a], key=lambda d: -M[d['_f']]['chg100'])
    pick += rows[:3]
if pick:
    cols = 3; tw, th = 560, 300; sheet = Image.new('RGB', (cols * tw, ((len(pick) + cols - 1) // cols) * th), (10, 10, 12))
    for i, d in enumerate(pick): sheet.paste(plate(d), ((i % cols) * tw, (i // cols) * th))
    sheet.save(os.path.join(H, '..', '..', 'renders', 'dna', 'deep_anatomy_plates.jpg'), quality=88)
print('agg', len(G), 'guns')
