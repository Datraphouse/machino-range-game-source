# Read-only audit of one reference .blend: numbers only, nothing saved or copied.
# blender -b --factory-startup --disable-autoexec <file.blend> --python audit_one.py -- out.json rarity
import bpy, sys, json, math
from mathutils import Vector

argv = sys.argv[sys.argv.index('--') + 1:]
out, rarity = argv[0], argv[1]

def wbox(obs):
    lo = Vector((1e9,) * 3); hi = Vector((-1e9,) * 3)
    for o in obs:
        for c in o.bound_box:
            w = o.matrix_world @ Vector(c)
            lo = Vector(map(min, lo, w)); hi = Vector(map(max, hi, w))
    return lo, hi

meshes = [o for o in bpy.data.objects if o.type == 'MESH']
arms = [o for o in bpy.data.objects if o.type == 'ARMATURE']
R = {'file': bpy.data.filepath, 'rarity': rarity, 'n_mesh': len(meshes), 'n_arm': len(arms)}
if meshes:
    lo, hi = wbox(meshes)
    d = hi - lo
    R['bbox_min'] = list(lo); R['bbox_max'] = list(hi); R['dims'] = list(d)
    # long axis = bore
    ax = max(range(3), key=lambda i: d[i]); R['long_axis'] = 'XYZ'[ax]
tris = 0; parts = []
for o in meshes:
    me = o.data
    t = sum(len(p.vertices) - 2 for p in me.polygons)
    tris += t
    lo, hi = wbox([o])
    vg = [g.name for g in o.vertex_groups]
    parts.append({'name': o.name, 'tris': t, 'min': list(lo), 'max': list(hi),
                  'mats': [s.material.name if s.material else None for s in o.material_slots],
                  'parent': o.parent.name if o.parent else None, 'n_vgroups': len(vg), 'vgroups': vg[:40]})
R['tris'] = tris; R['parts'] = parts
bones = []
for a in arms:
    for b in a.data.bones:
        h = a.matrix_world @ b.head_local; t = a.matrix_world @ b.tail_local
        bones.append({'arm': a.name, 'name': b.name, 'parent': b.parent.name if b.parent else None,
                      'head': list(h), 'tail': list(t), 'len': (t - h).length,
                      'roll_axis_x': list((a.matrix_world.to_3x3() @ b.matrix_local.to_3x3()).col[0])})
    R.setdefault('constraints', [])
    for pb in a.pose.bones:
        for c in pb.constraints:
            R['constraints'].append([pb.name, c.type])
    R.setdefault('actions', [])
R['bones'] = bones
R['actions'] = [{'name': ac.name, 'range': list(ac.frame_range),
                 'fcurves': len(getattr(ac, 'fcurves', []) or [])} for ac in bpy.data.actions]
R['materials'] = sorted(m.name for m in bpy.data.materials)
R['drivers'] = sum(len(o.animation_data.drivers) for o in bpy.data.objects if o.animation_data)
json.dump(R, open(out, 'w'), indent=1)
