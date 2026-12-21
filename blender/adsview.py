# blender -b --python adsview.py -- <gun> <eye_x> <eye_z> : clay render looking down the bore from the ADS eye point, per-object random colours
import bpy, os, sys, math
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]; _G = a[0]; ex, ez = float(a[1]) / 1000, float(a[2]) / 1000
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_gun.py' if _G == 'pistol' else f'build_{_G}.py')
sys.argv = [sys.argv[0], '--', 'quick', 'shots', 'none']; __file__ = p
try: exec(compile(open(p, encoding='utf8').read(), p, 'exec'))
except SystemExit: pass
sc = bpy.context.scene; sc.render.engine = 'BLENDER_WORKBENCH'
sh = sc.display.shading; sh.light = 'STUDIO'; sh.color_type = 'RANDOM'; sh.show_cavity = True
sc.render.resolution_x, sc.render.resolution_y = 900, 700
cd = bpy.data.cameras.new('ads'); cam = bpy.data.objects.new('ads', cd); sc.collection.objects.link(cam); sc.camera = cam
cd.lens = 30; cd.clip_start = 0.005
cam.location = (ex, 0, ez); cam.rotation_euler = (math.radians(90), 0, math.radians(-90))
sc.render.filepath = os.path.abspath(os.path.join(os.path.dirname(p), '..', 'renders', 'refstudy', f'ads_{_G}.png'))
bpy.ops.render.render(write_still=True)
dg = bpy.context.evaluated_depsgraph_get()
hits = []
for dz in (-30, -20, -10, 0):
    r = sc.ray_cast(dg, Vector((ex, 0.0, ez + dz / 1000)), Vector((1, 0, 0)))
    hits.append((dz, r[4].name if r[0] else None, round(r[1].x * 1000) if r[0] else None))
print('ADSHITS', hits)
