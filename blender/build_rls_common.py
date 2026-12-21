# Baked rocket-launcher sight unit (one per launcher). Geometry comes from game/src/rls_parts.js via tools_rls_export.mjs
# (rls/<g>.obj, unit-local metres, Y up); here it gets the worn-metal shader stack, merged/smoothed normals and the 3-atlas bake.
# Glow, glass and LEDs are not in the OBJ - they stay live in the game. Usage: build_rls_<g>.py sets RG then execs this file.
import os, math, colorsys, zlib
from mathutils import Vector
GID, ASSETS, GLB = 'rls_' + RG, 'assets_leg_rls_' + RG, 'rls_' + RG + '.glb'
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'leg_common.py'), encoding='utf8').read())
PX0, PY0, MMPX = 0, 0, 1.0
C0 = (0.0, 0.0, 0.0)
def rel(dx, dy, dz): return (C0[0] + dx, C0[1] + dy, C0[2] + dz)
SHOTS = {'side': (rel(0.0, 0.5, 0.0), C0), 'hero': (rel(0.3, 0.35, 0.15), C0), 'q_front_hi': (rel(0.3, 0.25, 0.2), C0),
         'q_rear_hi': (rel(-0.3, 0.25, 0.2), C0), 'q_front_low': (rel(0.3, -0.25, -0.1), C0), 'top': (rel(0.0, 0.001, 0.5), C0)}
GROUPS = {'upper': ['Housing'], 'lower': ['Mount'], 'attach': ['Pod']}
exec(open(os.path.join(_d, 'fcb_helpers.txt'), encoding='utf8').read())
def _shade(hx, k):
    r, g, b = (int(hx[i:i + 2], 16) / 255 for i in (0, 2, 4)); h, l, s = colorsys.rgb_to_hls(r, g, b); r, g, b = colorsys.hls_to_rgb(h, max(0, min(1, l * k)), s)
    return '#%02x%02x%02x' % (int(r * 255), int(g * 255), int(b * 255))
def build_all():
    base_materials()
    before = set(bpy.data.objects)
    bpy.ops.wm.obj_import(filepath=os.path.join(_d, 'rls', RG + '.obj'))
    new = [o for o in bpy.data.objects if o not in before and o.type == 'MESH']
    O = {}
    for o in new:
        for s in o.material_slots:   # m_<hex>_<metal%>_<rough%> -> worn shader with edge wear, scratches and grime
            nm = s.material.name.split('.')[0]; _, hx, me, ro = nm.split('_')
            key = 'rls_' + RG + '_' + hx + me + ro
            if key not in bpy.data.materials:
                wornH(key, '#' + hx, _shade(hx, 0.82), metal=int(me) / 100, rough=max(0.18, int(ro) / 100), wear=_shade(hx, 1.7) if int(me) > 30 else _shade(hx, 1.35),
                      edge=0.55, scratch=0.5, seed=zlib.crc32(key.encode()) % 90000)
            s.material = bpy.data.materials[key]
        bpy.context.view_layer.objects.active = o; o.select_set(True)
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=0.00001)
        bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT'); o.select_set(False)
        o.data.transform(o.matrix_world); o.matrix_world.identity()
        for v in o.data.vertices: v.co *= 1000.0    # finish() scales mm -> m
        bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
        bpy.ops.object.shade_auto_smooth(angle=math.radians(35))
        for m in list(o.modifiers): bpy.ops.object.modifier_apply(modifier=m.name)
        O[o.name.split('.')[0]] = o
    for n in ('Housing', 'Mount', 'Pod'): assert n in O, (n, list(O))
    for o in O.values():
        if o.users_collection and COL not in o.users_collection:
            for c in list(o.users_collection): c.objects.unlink(o)
            COL.objects.link(o)
    return finish(O, 'RlsUnit', {'Mount': 'Housing', 'Pod': 'Housing'}, {})
run(build_all, GID)
