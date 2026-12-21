# blender -b <id>.blend --python rare_meta.py -- <out.json>
# Dumps every top-level mesh object's world bbox (mm, muzzle frame) so GUNS entries (anchor / lt / sight / groups) can be derived.
import bpy, sys, json
from mathutils import Vector
out = sys.argv[sys.argv.index('--') + 1]
res = {}
for o in bpy.data.objects:
    if o.type != 'MESH' or not o.visible_get() and o.hide_render: continue
    cs = [o.matrix_world @ Vector(c) for c in o.bound_box]
    res[o.name] = {'parent': o.parent.name if o.parent else None,
                   'min': [min(c[i] for c in cs) for i in range(3)], 'max': [max(c[i] for c in cs) for i in range(3)]}
json.dump(res, open(out, 'w'), indent=0)
