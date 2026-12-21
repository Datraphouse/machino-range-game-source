# Clay + cavity close-ups of every part role, 3 angles each (study renders only; nothing exported).
# blender -b --factory-startup --disable-autoexec gun.blend --python part_closeups.py -- <outdir> <tag>
import bpy, sys, os, math
from mathutils import Vector
argv = sys.argv[sys.argv.index('--') + 1:]; OD, TAG = argv[0], argv[1]; os.makedirs(OD, exist_ok=True)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROLES = [('mag', ['magazine', 'mag', 'ammo', 'drum']), ('scope', ['scope', 'sight', 'red dot']), ('stock', ['stock', 'butt']),
         ('barrel', ['barrel', 'muzzle', 'front', 'handguard']), ('grip', ['grip']), ('body', ['main', 'body', 'frame', 'receiver', 'reciever'])]
def role(o):
    s = (' '.join(m.material.name for m in o.material_slots if m.material) + ' ' + o.name).lower()
    for r, k in ROLES:
        if any(x in s for x in k): return r
def wb(o):
    P = [o.matrix_world @ Vector(c) for c in o.bound_box]
    return Vector([min(p[i] for p in P) for i in range(3)]), Vector([max(p[i] for p in P) for i in range(3)])
sc = bpy.context.scene; keep = []
for o in list(sc.objects):
    if o.type == 'LIGHT' or o.type == 'CAMERA': o.hide_render = True; continue
    if o.type != 'MESH': continue
    lo, hi = wb(o)
    if o.name.lower().startswith(('plane', 'background', 'floor', 'pedestal')) or max(hi - lo) > 1.9 or len(o.data.polygons) < 2: o.hide_render = True; continue
    keep.append(o)
sc.render.engine = 'BLENDER_WORKBENCH'; sh = sc.display.shading
sh.light = 'STUDIO'; sh.color_type = 'SINGLE'; sh.single_color = (0.62, 0.6, 0.56); sh.show_cavity = True; sh.cavity_type = 'BOTH'
sh.cavity_ridge_factor = 1.6; sh.cavity_valley_factor = 1.4; sh.curvature_ridge_factor = 1.5; sh.curvature_valley_factor = 1.2; sh.show_shadows = True
sc.render.resolution_x = sc.render.resolution_y = 520; sc.render.film_transparent = False
sc.world = sc.world or bpy.data.worlds.new('w')
cam = bpy.data.objects.new('cc', bpy.data.cameras.new('cc')); sc.collection.objects.link(cam); sc.camera = cam
cam.data.type = 'ORTHO'
glo, ghi = Vector((1e9,) * 3), Vector((-1e9,) * 3)
for o in keep:
    a, b = wb(o); glo = Vector(map(min, glo, a)); ghi = Vector(map(max, ghi, b))
LA = 0 if (ghi - glo).x > (ghi - glo).y else 1; WA = 1 - LA
def shoot(lo, hi, view, name):
    c = (lo + hi) / 2; d = hi - lo; e = [0, 0, 0]
    if view == 'side': e[WA] = 1
    elif view == 'top': e[2] = 1; e[WA] = 0.02
    else: e[WA] = 0.8; e[2] = 0.55; e[LA] = 0.55
    dv = Vector(e).normalized(); cam.location = c + dv * 3
    cam.rotation_euler = (-dv).to_track_quat('-Z', 'Y').to_euler()
    cam.data.ortho_scale = max(d) * 1.25; cam.data.clip_end = 10
    sc.render.filepath = os.path.join(OD, name); bpy.ops.render.render(write_still=True)
shoot(glo, ghi, 'oblique', f'{TAG}__whole_oblique.png')
done = set()
groups = {}
for o in keep:
    r = role(o)
    if r: groups.setdefault(r, []).append(o)
for r, objs in groups.items():
    lo, hi = Vector((1e9,) * 3), Vector((-1e9,) * 3)
    for o in objs:
        a, b = wb(o); lo = Vector(map(min, lo, a)); hi = Vector(map(max, hi, b))
    if r == 'barrel':  # front 35% only so muzzle detail reads
        span = hi[LA] - lo[LA]; fwd = abs(hi[LA] - ghi[LA]) < abs(lo[LA] - glo[LA])
        if fwd: lo[LA] = hi[LA] - 0.35 * span
        else: hi[LA] = lo[LA] + 0.35 * span
    for v in ('oblique', 'side', 'top'): shoot(lo, hi, v, f'{TAG}__{r}_{v}.png')
print('CLOSEUPS', TAG, list(groups))
