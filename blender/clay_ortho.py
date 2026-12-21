# Clay (workbench + cavity) ortho form check: front / rear / top / under / q34 of a built gun .blend, tightly framed.
# blender -b --factory-startup <id>.blend --python clay_ortho.py -- <out.jpg>
import bpy, sys, math
from mathutils import Vector, Matrix
out = sys.argv[sys.argv.index('--') + 1]
sc = bpy.context.scene
obs = [o for o in sc.objects if o.type == 'MESH' and not o.hide_render]
lo = Vector((1e9,) * 3); hi = -lo
for o in obs:
    for c in o.bound_box:
        w = o.matrix_world @ Vector(c); lo = Vector(map(min, lo, w)); hi = Vector(map(max, hi, w))
c = (lo + hi) / 2; d = hi - lo
sc.render.engine = 'BLENDER_WORKBENCH'
sh = sc.display.shading; sh.light = 'STUDIO'; sh.color_type = 'SINGLE'; sh.single_color = (0.62, 0.62, 0.6)
sh.show_cavity = True; sh.cavity_type = 'BOTH'; sh.cavity_ridge_factor = 1.6; sh.cavity_valley_factor = 1.6
sh.show_object_outline = True
sc.render.film_transparent = False
cam = bpy.data.objects.new('cc', bpy.data.cameras.new('cc')); sc.collection.objects.link(cam); sc.camera = cam
cam.data.type = 'ORTHO'; cam.data.clip_end = 50
import os
views = [('front', Vector((1, 0, 0)), max(d.y, d.z)), ('rear', Vector((-1, 0, 0)), max(d.y, d.z)),
         ('top', Vector((0, 0, 1)), d.x), ('under', Vector((0, 0, -1)), d.x), ('q34', Vector((0.8, 0.8, 0.45)), d.x * 0.95)]
files = []
for k, v, s in views:
    v = v.normalized(); cam.location = c + v * 5; cam.data.ortho_scale = s * 1.08
    z = v; x = Vector((0, 0, 1)).cross(z) if abs(z.z) < 0.9 else Vector((0, -1, 0)) if z.z > 0 else Vector((0, 1, 0))
    if abs(z.z) > 0.9: x = Vector((-1, 0, 0))
    x.normalize(); y = z.cross(x)
    cam.matrix_world = Matrix.Translation(cam.location) @ Matrix((x, y, z)).transposed().to_4x4()
    sc.render.resolution_x, sc.render.resolution_y = (700, 700) if k in ('front', 'rear') else (1100, 420)
    f = out.replace('.jpg', f'_{k}.png'); sc.render.filepath = f
    bpy.ops.render.render(write_still=True); files.append(f)
print('CLAY', files)
