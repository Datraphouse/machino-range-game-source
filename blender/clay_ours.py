# blender -b --python clay_ours.py -- <gun>   : build our gun (no bake) and render clay cavity views like the reference study
import bpy, os, sys, math
from mathutils import Vector
g = sys.argv[sys.argv.index('--') + 1]
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_gun.py' if g == 'pistol' else f'build_{g}.py')
_CLAYG = g
sys.argv = [sys.argv[0], '--', 'quick']
__file__ = p
exec(compile(open(p, encoding='utf8').read(), p, 'exec'))
sc = bpy.context.scene
ms = [o for o in sc.objects if o.type == 'MESH' and o.visible_get()]
mn = Vector((1e9,) * 3); mx = Vector((-1e9,) * 3)
for o in ms:
    for c in o.bound_box:
        w = o.matrix_world @ Vector(c); mn = Vector(map(min, mn, w)); mx = Vector(map(max, mx, w))
c = (mn + mx) / 2; L = max(mx - mn)
sc.render.engine = 'BLENDER_WORKBENCH'
sh = sc.display.shading; sh.light = 'STUDIO'; sh.color_type = 'SINGLE'; sh.single_color = (0.55, 0.56, 0.5)
sh.show_cavity = True; sh.cavity_type = 'BOTH'; sh.cavity_ridge_factor = 1.5; sh.cavity_valley_factor = 1.5
sh.show_specular_highlight = True
sc.render.resolution_x, sc.render.resolution_y = 1600, 900
for o in [o for o in sc.objects if o.type == 'CAMERA']: bpy.data.objects.remove(o)
cd = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', cd); sc.collection.objects.link(cam); sc.camera = cam
out = os.path.abspath(os.path.join(os.path.dirname(p), '..', 'renders', 'refstudy'))
def shot(name, d, ortho, zoom, tgt):
    d = d.normalized(); cam.location = tgt + d * L * 1.6 / zoom
    cam.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
    cd.type = 'ORTHO' if ortho else 'PERSP'; cd.ortho_scale = L * 1.1 / zoom
    sc.render.filepath = os.path.join(out, f'ours_{_CLAYG}_{name}.png'); bpy.ops.render.render(write_still=True)
shot('side', Vector((0, 1, 0)), True, 1, c)
shot('det', Vector((0.3, 1, 0.25)), False, 2.6, c)
print('CLAYDONE', _CLAYG)
