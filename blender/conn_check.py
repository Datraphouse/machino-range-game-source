# Floating-part check: blender -b <id>.blend --python conn_check.py [-- tol_mm]
# Splits every mesh into loose islands and reports islands whose surface is farther than tol from every other island.
import bpy, sys
from mathutils.bvhtree import BVHTree
tol = float(sys.argv[sys.argv.index('--') + 1]) if '--' in sys.argv else 0.6
tol_m = tol / 1000.0
meshes = [o for o in bpy.data.objects if o.type == 'MESH']
for o in meshes:
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.separate(type='LOOSE'); bpy.ops.object.mode_set(mode='OBJECT')
isl = []
dg = bpy.context.evaluated_depsgraph_get()
for o in bpy.data.objects:
    if o.type != 'MESH' or len(o.data.vertices) < 3: continue
    mw = o.matrix_world
    vs = [mw @ v.co for v in o.data.vertices]
    tree = BVHTree.FromPolygons(vs, [tuple(p.vertices) for p in o.data.polygons])
    lo = [min(v[i] for v in vs) for i in range(3)]; hi = [max(v[i] for v in vs) for i in range(3)]
    isl.append((o.name, vs, tree, lo, hi))
float_n = 0
for i, (n, vs, t, lo, hi) in enumerate(isl):
    ok = False
    for j, (n2, vs2, t2, lo2, hi2) in enumerate(isl):
        if i == j: continue
        if any(lo[k] > hi2[k] + tol_m or lo2[k] > hi[k] + tol_m for k in range(3)): continue
        if t.overlap(t2): ok = True; break
        step = max(1, len(vs) // 400)
        for v in vs[::step]:
            loc, nrm, idx, d = t2.find_nearest(v, tol_m)
            if loc is not None: ok = True; break
        if ok: break
    if not ok:
        float_n += 1
        gap = 1e9; who = ''
        for j, (n2, vs2, t2, lo2, hi2) in enumerate(isl):
            if i == j: continue
            for v in vs[::max(1, len(vs) // 50)]:
                loc, nrm, idx, d = t2.find_nearest(v, 0.05)
                if loc is not None and d < gap: gap, who = d, n2
        n = n + ' gap_mm=%.2f to=%s' % (gap * 1000, who)
        c = [(lo[k] + hi[k]) / 2 * 1000 for k in range(3)]
        print('FLOAT %s centre_mm=(%.0f, %.0f, %.0f) size_mm=(%.0f, %.0f, %.0f)' % (n, *c, *[(hi[k] - lo[k]) * 1000 for k in range(3)]))
print('CONN_CHECK islands=%d floating=%d' % (len(isl), float_n))
