# Turnaround renderer: blender -b <file.blend> --python turnaround.py -- <outdir> <mos|gun> [clay]
# Same 10 views for the Mos reference and gun 17, framed in gun axes (X = muzzle forward, Z up).
import bpy, sys, os, mathutils
from math import radians
a = sys.argv[sys.argv.index('--') + 1:]; out, kind = a[0], a[1]; clay = 'clay' in a
os.makedirs(out, exist_ok=True)
sc = bpy.context.scene
for o in list(sc.objects):
    if o.type in ('CAMERA', 'LIGHT'): bpy.data.objects.remove(o)
meshes = [o for o in sc.objects if o.type == 'MESH' and not o.hide_render]
if clay:
    cm = bpy.data.materials.new('clay'); cm.use_nodes = True
    b = next(n for n in cm.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value = (0.55, 0.55, 0.56, 1); b.inputs['Roughness'].default_value = 0.55
    for o in meshes:
        o.data.materials.clear(); o.data.materials.append(cm)
# gun-axis basis expressed in this file's world axes
if kind == 'mos': FWD, LEFT, UP = mathutils.Vector((0, -1, 0)), mathutils.Vector((1, 0, 0)), mathutils.Vector((0, 0, 1))
else: FWD, LEFT, UP = mathutils.Vector((1, 0, 0)), mathutils.Vector((0, 1, 0)), mathutils.Vector((0, 0, 1))
pts = [o.matrix_world @ mathutils.Vector(c) for o in meshes for c in o.bound_box]
mn = mathutils.Vector([min(p[i] for p in pts) for i in range(3)]); mx = mathutils.Vector([max(p[i] for p in pts) for i in range(3)])
C = (mn + mx) / 2
sc.render.engine = 'CYCLES'; sc.cycles.samples = 40; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = 1200, 800; sc.render.film_transparent = False
if not sc.world: sc.world = bpy.data.worlds.new('W')
sc.world.use_nodes = True
bg = next(n for n in sc.world.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (0.82, 0.83, 0.85, 1); bg.inputs[1].default_value = 0.9
cam = bpy.data.objects.new('TA_cam', bpy.data.cameras.new('TA_cam')); sc.collection.objects.link(cam); sc.camera = cam
cam.data.type = 'ORTHO'; cam.data.ortho_scale = max(mx - mn) * 1.12; cam.data.clip_end = 20
def light(rot_dir, e):
    L = bpy.data.objects.new('L', bpy.data.lights.new('L', 'SUN')); L.data.energy = e; L.data.angle = 0.3; sc.collection.objects.link(L)
    L.rotation_euler = (-rot_dir).to_track_quat('-Z', 'Y').to_euler()
light((UP * 1.0 + LEFT * 0.6 + FWD * 0.4).normalized(), 2.2)
light((UP * 0.3 - LEFT * 0.8 - FWD * 0.3).normalized(), 1.2)
light((-UP * 0.6 + FWD * 0.2).normalized(), 0.5)
V = {'01_left': LEFT, '02_right': -LEFT, '03_top': UP + FWD * 0.001, '04_bottom': -UP + FWD * 0.001, '05_front': FWD, '06_back': -FWD,
     '07_q_front_left': (FWD + LEFT + UP * 0.5), '08_q_back_left': (-FWD + LEFT + UP * 0.5), '09_q_front_right': (FWD - LEFT + UP * 0.5), '10_q_back_right': (-FWD - LEFT + UP * 0.5)}
for n, d in V.items():
    d = d.normalized(); cam.location = C + d * 2.0
    up = UP if abs(d.dot(UP)) < 0.9 else -FWD if d.dot(UP) > 0 else FWD
    cam.rotation_euler = (C - cam.location).to_track_quat('-Z', 'Y').to_euler()
    # roll so that 'up' is up
    q = (-d).to_track_quat('-Z', 'Y'); yv = q @ mathutils.Vector((0, 1, 0))
    import math
    xv = q @ mathutils.Vector((1, 0, 0)); ang = math.atan2(up.dot(xv) * -1, up.dot(yv))
    cam.rotation_euler = (q @ mathutils.Quaternion((0, 0, 1), -ang)).to_euler()
    sc.render.filepath = os.path.join(out, n + '.png'); bpy.ops.render.render(write_still=True)
print('TA_DONE', out)
