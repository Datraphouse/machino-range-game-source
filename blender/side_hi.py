# High-res orthographic side render of a built gun .blend for 1:1 overlay against a side-elevation reference.
# blender -b <id>.blend --python side_hi.py -- <out.png> [width]
import bpy, sys
from mathutils import Vector, Matrix
a = sys.argv[sys.argv.index('--') + 1:]; out = a[0]; W = int(a[1]) if len(a) > 1 else 2400
sc = bpy.context.scene
obs = [o for o in sc.objects if o.type == 'MESH' and not o.hide_render]
lo = Vector((1e9,) * 3); hi = -lo
for o in obs:
    for c in o.bound_box:
        w = o.matrix_world @ Vector(c); lo = Vector(map(min, lo, w)); hi = Vector(map(max, hi, w))
c = (lo + hi) / 2; d = hi - lo
for o in sc.objects:
    if o.type == 'CAMERA': pass
cam = bpy.data.objects.new('sh', bpy.data.cameras.new('sh')); sc.collection.objects.link(cam); sc.camera = cam
cam.data.type = 'ORTHO'; cam.data.ortho_scale = d.x * 1.0; cam.data.clip_end = 50
z = Vector((0, 1, 0)); x = Vector((0, 0, 1)).cross(z).normalized(); y = z.cross(x)
cam.matrix_world = Matrix.Translation(c + z * 5) @ Matrix((x, y, z)).transposed().to_4x4()
sc.render.resolution_x = W; sc.render.resolution_y = int(W * d.z / d.x) + 2; sc.render.resolution_percentage = 100
try: sc.render.engine = 'CYCLES'; sc.cycles.samples = 48; sc.cycles.use_denoising = True
except Exception: pass
w = sc.world or bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (1, 1, 1, 1); bg.inputs[1].default_value = 0.9
for (rot, e) in (((0.9, 0.2, 0.4), 3.0), ((-0.6, -0.3, 2.6), 1.5)):
    L = bpy.data.objects.new('L', bpy.data.lights.new('L', 'SUN')); L.data.energy = e; L.rotation_euler = rot; sc.collection.objects.link(L)
sc.view_settings.view_transform = 'AgX' if 'AgX' in [i.identifier for i in type(sc.view_settings).bl_rna.properties['view_transform'].enum_items] else sc.view_settings.view_transform
sc.render.filepath = out; bpy.ops.render.render(write_still=True)
print('SIDEHI', out, W, sc.render.resolution_y, [round(v, 4) for v in lo], [round(v, 4) for v in hi])
