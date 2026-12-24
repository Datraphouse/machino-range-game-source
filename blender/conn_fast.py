# Floating-part check, same rule and output as conn_check.py: loose islands are found in memory (no per-island objects)
import bpy, sys, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
tol = float(sys.argv[sys.argv.index('--') + 1]) if '--' in sys.argv else 0.6
tol_m = tol / 1000.0; isl = []
for o in [o for o in bpy.data.objects if o.type == 'MESH']:
    me = o.data; n = len(me.vertices)
    if n < 3: continue
    co = np.empty(n * 3, 'f8'); me.vertices.foreach_get('co', co); M = np.array(o.matrix_world); co = co.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]
    e = np.empty(len(me.edges) * 2, 'i4'); me.edges.foreach_get('vertices', e); e = e.reshape(-1, 2); lab = np.arange(n)
    while True:                                                                        # label propagation with pointer jumping
        m = np.minimum(lab[e[:, 0]], lab[e[:, 1]]); new = lab.copy(); np.minimum.at(new, lab[e[:, 0]], m); np.minimum.at(new, lab[e[:, 1]], m); np.minimum.at(new, e[:, 0], m); np.minimum.at(new, e[:, 1], m)
        while True:
            q = new[new]
            if (q == new).all(): break
            new = q
        if (new == lab).all(): break
        lab = new
    order = np.argsort(lab, kind='stable'); u, st = np.unique(lab[order], return_index=True); loc = np.empty(n, 'i4'); groups = np.split(order, st[1:]); faces = {k: [] for k in u}
    for g in groups: loc[g] = np.arange(len(g))
    for p in me.polygons: v = tuple(p.vertices); faces[lab[v[0]]].append(tuple(int(loc[i]) for i in v))
    for k, g in zip(u, groups):
        if len(g) < 3: continue
        c = co[g]; vs = [Vector(q) for q in c]; isl.append((o.name + '#%d' % k, vs, BVHTree.FromPolygons(vs, faces[k]), c.min(0), c.max(0)))
LO = np.array([i[3] for i in isl]); HI = np.array([i[4] for i in isl]); float_n = 0
for i, (n, vs, t, lo, hi) in enumerate(isl):
    near = np.where(((LO <= hi + tol_m) & (HI >= lo - tol_m)).all(1))[0]; ok = False
    for j in near:
        if i == j: continue
        t2 = isl[j][2]
        if t.overlap(t2): ok = True; break
        if any(t2.find_nearest(v, tol_m)[0] is not None for v in vs[::max(1, len(vs) // 400)]): ok = True; break
    if ok: continue
    float_n += 1; gap, who = 1e9, ''
    for j, q in enumerate(isl):
        if i == j: continue
        for v in vs[::max(1, len(vs) // 50)]:
            l_, _, _, d = q[2].find_nearest(v, 0.05)
            if l_ is not None and d < gap: gap, who = d, q[0]
    print('FLOAT %s gap_mm=%.2f to=%s centre_mm=(%.0f, %.0f, %.0f) size_mm=(%.0f, %.0f, %.0f)' % (n, gap * 1000, who, *((lo + hi) / 2 * 1000), *((hi - lo) * 1000)))
print('CONN_CHECK islands=%d floating=%d' % (len(isl), float_n))
