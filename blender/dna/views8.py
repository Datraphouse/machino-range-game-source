# All-direction study renders + depth metrics for a weapon (reference study only, never saved).
# blender -b --factory-startup --disable-autoexec <gun.blend> --python views8.py -- <out_dir> <tag>
# Also works on our own GLB/blend: pass "glb=<path>" to import a glb into an empty scene.
import bpy, os, sys, json, math
from mathutils import Vector

argv = sys.argv[sys.argv.index('--') + 1:]
OUT, TAG = argv[0], argv[1]
os.makedirs(OUT, exist_ok=True)
for a in argv[2:]:
    if a.startswith('glb='):
        for o in list(bpy.data.objects): bpy.data.objects.remove(o)
        bpy.ops.import_scene.gltf(filepath=a[4:])
    if a.startswith('hide='):
        for o in bpy.data.objects:
            if o.name.startswith(tuple(a[5:].split(','))): o.hide_render = True

def wb(o):
    lo = Vector((1e9,) * 3); hi = -lo
    for c in o.bound_box:
        w = o.matrix_world @ Vector(c); lo = Vector(map(min, lo, w)); hi = Vector(map(max, hi, w))
    return lo, hi
keep = []
for o in bpy.data.objects:
    if o.type != 'MESH' or o.hide_render: continue
    lo, hi = wb(o); d = hi - lo
    if o.name.lower().startswith(('plane', 'background', 'floor', 'pedestal')) or max(d) > 1.9 or len(o.data.polygons) < 2:
        o.hide_render = True; continue
    keep.append((o, lo, hi))
lo = Vector((1e9,) * 3); hi = -lo
for o, a, b in keep: lo = Vector(map(min, lo, a)); hi = Vector(map(max, hi, b))
c = (lo + hi) / 2; d = hi - lo; S = max(d)
L = max((0, 1), key=lambda i: d[i]); Wd = 1 - L   # long axis and width axis (Z is up)

# ---------- metrics ----------
dg = bpy.context.evaluated_depsgraph_get()
tris = []  # (centroid, normal, area)
for o, _, _ in keep:
    ev = o.evaluated_get(dg); me = ev.to_mesh(); mw = o.matrix_world; nm = mw.to_3x3().inverted().transposed()
    for p in me.polygons:
        cen = mw @ p.center; n = (nm @ p.normal).normalized()
        sc = mw.to_scale(); a = p.area * abs(sc.x * sc.y * sc.z) ** (2 / 3)
        tris.append((cen, n, a))
    ev.to_mesh_clear()
tot = sum(t[2] for t in tris) or 1
side = sum(a for cen, n, a in tris if abs(n[Wd]) > 0.95) / tot           # flat side-facing area
oblique = sum(a for cen, n, a in tris if 0.25 < abs(n[Wd]) < 0.95) / tot  # chamfers / angled planes
# width profile: per 20 slices along length, width at top-third, mid, bottom-third of local height
prof = []
N = 20
for i in range(N):
    a0 = lo[L] + d[L] * i / N; a1 = a0 + d[L] / N
    pts = [cen for cen, n, a in tris if a0 <= cen[L] < a1]
    if not pts: prof.append(None); continue
    zl = min(p.z for p in pts); zh = max(p.z for p in pts)
    row = []
    for b0, b1 in ((0.66, 1.01), (0.33, 0.66), (0, 0.33)):
        q = [p[Wd] for p in pts if zl + (zh - zl) * b0 <= p.z <= zl + (zh - zl) * b1]
        row.append(round((max(q) - min(q)) * 1000, 1) if q else 0)
    prof.append(row)
ws = [max(r) for r in prof if r]
# how many distinct width steps along length (change > 8% of max width)
steps = sum(1 for i in range(1, len(ws)) if abs(ws[i] - ws[i - 1]) > 0.08 * max(ws))
# in-slice taper: top vs mid width ratio (a slab has ~1.0 everywhere)
taper = [round(r[0] / r[1], 2) for r in prof if r and r[1] > 0]
met = {'tag': TAG, 'len_mm': round(d[L] * 1000), 'h_mm': round(d.z * 1000), 'w_mm': round(d[Wd] * 1000),
       'w_over_h': round(d[Wd] / d.z, 3), 'side_flat_frac': round(side, 3), 'oblique_frac': round(oblique, 3),
       'width_steps': steps, 'top_mid_taper_mean': round(sum(taper) / max(1, len(taper)), 2),
       'width_profile_mm_top_mid_bot': prof, 'tris': sum(len(o.data.polygons) for o, _, _ in keep)}
json.dump(met, open(os.path.join(OUT, f'{TAG}.json'), 'w'), indent=0)
print('METRICS', json.dumps({k: v for k, v in met.items() if k != 'width_profile_mm_top_mid_bot'}))

# ---------- renders ----------
sc = bpy.context.scene
for e in ('BLENDER_EEVEE_NEXT', 'BLENDER_EEVEE'):
    try: sc.render.engine = e; break
    except TypeError: pass
try: sc.eevee.taa_render_samples = 32
except Exception: pass
sc.render.resolution_x, sc.render.resolution_y = 900, 600
w = bpy.data.worlds.new('study'); w.use_nodes = True
bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (0.13, 0.135, 0.14, 1); bg.inputs[1].default_value = 0.6
sc.world = w
for o in list(bpy.data.objects):
    if o.type in ('LIGHT', 'CAMERA'): bpy.data.objects.remove(o)
def light(name, loc, en, size):
    Lt = bpy.data.lights.new(name, 'AREA'); Lt.energy = en * S * S * 4; Lt.size = S * size
    ob = bpy.data.objects.new(name, Lt); sc.collection.objects.link(ob); ob.location = c + Vector(loc) * S
    ob.rotation_euler = (c - ob.location).to_track_quat('-Z', 'Y').to_euler()
light('key', (-1.2, 0.6, 1.4), 45, 1.2); light('fill', (1.5, 0.4, 0.5), 18, 1.5); light('rim', (0.3, -1.6, 0.9), 35, 0.8)
light('under', (0, 0, -1.6), 10, 1.5)
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
# direction helpers in gun space: F = toward muzzle, R = gun's right, U = up
F = Vector((0, 0, 0)); F[L] = -1 if '--muzpos' not in argv else 1
U = Vector((0, 0, 1)); Rv = F.cross(U)
views = [('front', F, 0.9), ('rear', -F, 0.9), ('top', U * 1 + F * 0.001, 1.0), ('under', -U + F * 0.001, 1.0),
         ('q_front_hi', F * 0.7 + Rv * -0.6 + U * 0.45, 1.0), ('q_rear_hi', -F * 0.75 + Rv * -0.55 + U * 0.5, 1.0),
         ('q_front_low', F * 0.6 + Rv * 0.7 - U * 0.3, 1.0), ('q_rear_right', -F * 0.6 + Rv * 0.75 + U * 0.25, 1.0)]
for k, dv, z in views:
    dv = dv.normalized(); cam.data.type = 'PERSP'; cam.data.lens = 50
    cam.location = c + dv * S * 1.45 * z
    if k in ('front', 'rear', 'top', 'under'):
        cam.data.type = 'ORTHO'; cam.location = c + dv * S * 3
        hgt = d.z if k in ('front', 'rear') else d[Wd]; lng = d[Wd] if k in ('front', 'rear') else d[L]
        cam.data.ortho_scale = max(lng * 1.12, hgt * 1.12 * 1.5)
    cam.data.clip_end = S * 20; cam.data.clip_start = S * 0.01
    up = U if abs(dv.dot(U)) < 0.9 else F
    m = (c - cam.location).normalized()
    cam.rotation_euler = m.to_track_quat('-Z', 'Y').to_euler()
    if abs(dv.dot(U)) > 0.9:
        # top/under: roll so the muzzle points to screen-right
        import mathutils
        x = -F if dv.dot(U) > 0 else -F
        zc = -m; y = zc.cross(x).normalized(); x = y.cross(zc)
        cam.rotation_euler = mathutils.Matrix((x, y, zc)).transposed().to_euler()
    f = os.path.join(OUT, f'{TAG}__{k}.jpg'); sc.render.filepath = f
    try: sc.render.image_settings.media_type = 'IMAGE'
    except Exception: pass
    sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 85
    bpy.ops.render.render(write_still=True)
print('DONE', TAG)
