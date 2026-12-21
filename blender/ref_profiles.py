# Trace part outlines straight off the rectified reference silhouette (renders/trace/<gid>_side_refmask.png, 0.5 mm/px)
# Each part = the ref mask clipped to a polygon region (mm); outer contour traced (Moore neighbour) and simplified (Douglas-Peucker).
# Holes inside the region (thumbhole, trigger guard opening, handguard slots) are traced too.
# Run: python ref_profiles.py <gid>  -> blender/profiles/<gid>.json  {part: {"outer": [[x,z],...], "holes": [[...]]}}  (x fwd, z up, mm)
import os, sys, json, numpy as np
from PIL import Image, ImageDraw
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGIONS = {   # polygons in mm (x, z); order matters: earlier parts claim pixels first
 'rifle': {
  'optic':     [(110, 48), (200, 48), (200, 120), (110, 120)],
  'muzzle':    [(548, -30), (700, -30), (700, 40), (548, 40)],
  'handguard': [(278, -60), (548, -60), (548, 60), (278, 60)],
  'magazine':  [(75, -62), (260, -62), (260, -200), (75, -200)],
  'grip':      [(-75, -18), (12, -18), (12, -160), (-75, -160)],
  'trigger':   [(12, -18), (78, -18), (78, -62), (12, -62)],
  'stock':     [(-330, 60), (-60, 60), (-60, -18), (-75, -18), (-75, -160), (-330, -160)],
  'receiver':  [(-60, -62), (278, -62), (278, 60), (-60, 60)],
 }}

def contour(m):
    """Moore-neighbour trace of the largest 8-connected blob's outer boundary. m: bool HxW. returns list of (r,c)."""
    H, W = m.shape; p = np.zeros((H + 2, W + 2), bool); p[1:-1, 1:-1] = m
    rs, cs = np.nonzero(p)
    if not len(rs): return []
    i = np.lexsort((cs, rs))[0]; start = (rs[i], cs[i])
    nb = [(-1, 0), (-1, 1), (0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1)]
    out = [start]; cur = start; d = 6
    for _ in range(4 * H * W):
        for k in range(8):
            dd = (d + k) % 8; r, c = cur[0] + nb[dd][0], cur[1] + nb[dd][1]
            if p[r, c]: cur = (r, c); d = (dd + 5) % 8; break
        else: break
        if cur == start: break
        out.append(cur)
    return [(r - 1, c - 1) for r, c in out]

def dp(pts, eps):
    pts = np.asarray(pts, float)
    if len(pts) < 3: return pts
    a, b = pts[0], pts[-1]; ab = b - a; n = np.hypot(*ab) or 1e-9
    d = np.abs(ab[0] * (pts[:, 1] - a[1]) - ab[1] * (pts[:, 0] - a[0])) / n
    i = int(np.argmax(d))
    if d[i] > eps: return np.vstack([dp(pts[:i + 1], eps)[:-1], dp(pts[i:], eps)])
    return np.vstack([a, b])

def largest(m):
    """keep the biggest 4-connected component (flood labelling)"""
    H, W = m.shape; lab = np.zeros(m.shape, np.int32); best, bn, k = 0, 0, 0
    for r0, c0 in zip(*np.nonzero(m)):
        if lab[r0, c0]: continue
        k += 1; st = [(r0, c0)]; lab[r0, c0] = k; n = 0
        while st:
            r, c = st.pop(); n += 1
            for rr, cc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= rr < H and 0 <= cc < W and m[rr, cc] and not lab[rr, cc]: lab[rr, cc] = k; st.append((rr, cc))
        if n > bn: best, bn = k, n
    return lab == best

if __name__ == '__main__':
    gid = sys.argv[1]; eps = float(sys.argv[2]) if len(sys.argv) > 2 else 1.6
    cam = json.load(open(os.path.join(ROOT, 'renders', 'trace', gid + '_cam.json')))['side']
    X0, Z1, PX = cam['x0'], cam['z1'], cam['px']
    M = np.asarray(Image.open(os.path.join(ROOT, 'renders', 'trace', gid + '_side_refmask.png')).convert('L')) > 127
    R = np.asarray(Image.open(os.path.join(ROOT, 'renders', 'trace', gid + '_side_ref.png')).convert('RGB')).astype(int)
    WHITE = (R.min(2) > 215) & (R.max(2) - R.min(2) < 22)
    H, W = M.shape; claimed = np.zeros_like(M); res = {}
    tomm = lambda r, c: [round(X0 + (c + 0.5) * PX, 2), round(Z1 - (r + 0.5) * PX, 2)]
    for part, poly in REGIONS[gid].items():
        im = Image.new('L', (W, H), 0); ImageDraw.Draw(im).polygon([((x - X0) / PX, (Z1 - z) / PX) for x, z in poly], fill=255)
        reg = (np.asarray(im) > 0) & M & ~claimed
        if reg.sum() < 50: continue
        blob = largest(reg); claimed |= blob
        outer = dp(contour(blob), eps / PX)
        holes = []
        fill = Image.new('L', (W, H), 0); ImageDraw.Draw(fill).polygon([(c, r) for r, c in outer], fill=255)
        inv = ~blob | ((np.asarray(fill) > 0) & WHITE); # interior holes: background components not touching the bbox border
        rs, cs = np.nonzero(blob); r0, r1, c0, c1 = rs.min(), rs.max(), cs.min(), cs.max()
        sub = inv[r0:r1 + 1, c0:c1 + 1].copy(); lab = np.zeros(sub.shape, np.int32); k = 0
        for a, b in zip(*np.nonzero(sub)):
            if lab[a, b]: continue
            k += 1; st = [(a, b)]; lab[a, b] = k; cells = []; edge = False
            while st:
                r, c = st.pop(); cells.append((r, c))
                if r in (0, sub.shape[0] - 1) or c in (0, sub.shape[1] - 1): edge = True
                for rr, cc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                    if 0 <= rr < sub.shape[0] and 0 <= cc < sub.shape[1] and sub[rr, cc] and not lab[rr, cc]: lab[rr, cc] = k; st.append((rr, cc))
            if not edge and len(cells) > 120:
                hm = np.zeros(sub.shape, bool); hm[tuple(np.array(cells).T)] = True
                h = dp(contour(hm), eps / PX); holes.append([tomm(r + r0, c + c0) for r, c in h])
        res[part] = {'outer': [tomm(r, c) for r, c in outer], 'holes': holes,
                     'bbox': [round(X0 + c0 * PX, 1), round(X0 + c1 * PX, 1), round(Z1 - r1 * PX, 1), round(Z1 - r0 * PX, 1)]}
        print(part, len(outer), 'pts', len(holes), 'holes', res[part]['bbox'])
    os.makedirs(os.path.join(ROOT, 'blender', 'profiles'), exist_ok=True)
    json.dump(res, open(os.path.join(ROOT, 'blender', 'profiles', gid + '.json'), 'w'))
    # check image: outlines over the ref
    ref = Image.open(os.path.join(ROOT, 'renders', 'trace', gid + '_side_ref.png')).convert('RGB'); d = ImageDraw.Draw(ref)
    pal = [(255, 0, 0), (0, 160, 255), (0, 200, 0), (255, 140, 0), (200, 0, 200), (0, 200, 200), (120, 60, 0), (90, 90, 255)]
    pix = lambda p: ((p[0] - X0) / PX, (Z1 - p[1]) / PX)
    for i, (k, v) in enumerate(res.items()):
        for loop in [v['outer']] + v['holes']: d.line([pix(p) for p in loop + loop[:1]], fill=pal[i % 8], width=3)
        d.text(pix(v['outer'][0]), k, fill=pal[i % 8])
    ref.save(os.path.join(ROOT, 'renders', 'trace', gid + '_profiles.jpg'))
