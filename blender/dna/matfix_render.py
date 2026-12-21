# Relink each weapon's own textures into its own materials, save the weapon, render study photos.
# blender -b --factory-startup --disable-autoexec <gun.blend> --python matfix_render.py -- <out_dir> <tag> [nosave]
import bpy, os, sys, json, math
from mathutils import Vector

argv = sys.argv[sys.argv.index('--') + 1:]
OUT, TAG = argv[0], argv[1]
SAVE = 'nosave' not in argv
blend = bpy.data.filepath
here = os.path.dirname(blend)
# weapon root = folder under the rarity folder
parts = here.replace('\\', '/').split('/')
for r in ('Common', 'Uncommon', 'Rare', 'Legendary', 'Exotic'):
    if r in parts:
        i = len(parts) - 1 - parts[::-1].index(r); root = '/'.join(parts[:i + 2]); rar_root = '/'.join(parts[:i + 1]); break
else:
    root = here; rar_root = here

idx = {}
def index(d):
    for dp, dn, fn in os.walk(d):
        for f in fn:
            idx.setdefault(f.lower(), os.path.join(dp, f))
index(root)
rep = {'relinked': 0, 'missing': [], 'ok': 0}
LIB = {}
def find(name):
    import re
    n = re.sub(r'\.\d{3}$', '', name.lower())
    if n in idx: return idx[n]
    if not LIB:
        dl = os.path.dirname(os.path.dirname(rar_root))
        for r in ('Common', 'Uncommon', 'Rare', 'Legendary', 'Exotic'):
            for d in os.listdir(dl):
                if d.startswith(r + '-2026'):
                    for dp, dn, fn in os.walk(os.path.join(dl, d)):
                        for f in fn: LIB.setdefault(f.lower(), os.path.join(dp, f))
    if n in LIB: return LIB[n]
    if 'iridescence' in n:
        for k, v in idx.items():
            if 'iridescence' in k: return v
    return None
for im in bpy.data.images:
    if im.source not in ('FILE', 'SEQUENCE', 'TILED'): continue
    if im.packed_file: rep['ok'] += 1; continue
    p = bpy.path.abspath(im.filepath, library=im.library)
    if p and os.path.isfile(p): rep['ok'] += 1; continue
    f = find(os.path.basename(im.filepath.replace('\\', '/'))) or find(im.name)
    if not f and im.name.lower().startswith('iridescence'): f = find('iridescence lookup.dds')
    if f:
        im.filepath = f; im.reload(); rep['relinked'] += 1
    else:
        rep['missing'].append(im.name)
# images not in use don't matter
used = set()
for m in bpy.data.materials:
    if m.use_nodes and m.node_tree:
        for n in m.node_tree.nodes:
            if n.type == 'TEX_IMAGE' and n.image: used.add(n.image.name)
for g in bpy.data.node_groups:
    for n in g.nodes:
        if n.type == 'TEX_IMAGE' and n.image: used.add(n.image.name)
rep['missing'] = [m for m in rep['missing'] if m in used and 'warning' not in m.lower()]

# weapon meshes (drop display planes / stands / far junk)
meshes = [o for o in bpy.data.objects if o.type == 'MESH' and not o.hide_render]
def dims(o):
    lo = Vector((1e9,) * 3); hi = -lo
    for c in o.bound_box:
        w = o.matrix_world @ Vector(c); lo = Vector(map(min, lo, w)); hi = Vector(map(max, hi, w))
    return lo, hi
keep = []
for o in meshes:
    lo, hi = dims(o); d = hi - lo
    if o.name.lower().startswith(('plane', 'background', 'floor', 'pedestal')) or max(d) > 1.9 or len(o.data.polygons) < 2:
        o.hide_render = True; continue
    keep.append((o, lo, hi))
nomat = [o.name for o, _, _ in keep if not any(s.material for s in o.material_slots)]
rep['no_material_parts'] = nomat
if nomat:
    fb = bpy.data.materials.new('STUDY_fallback_worn_metal'); fb.use_nodes = True
    pb = next(n for n in fb.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    pb.inputs['Base Color'].default_value = (0.32, 0.33, 0.34, 1); pb.inputs['Metallic'].default_value = 0.85; pb.inputs['Roughness'].default_value = 0.42
    for o, _, _ in keep:
        if o.name in nomat:
            if o.material_slots: 
                for sl in o.material_slots: sl.material = fb
            else: o.data.materials.append(fb)
rep['materials'] = sorted({s.material.name for o, _, _ in keep for s in o.material_slots if s.material})
if SAVE:
    bpy.ops.wm.save_mainfile(filepath=blend)  # Blender keeps the previous file as .blend1
    rep['saved'] = blend

# ---- study renders (separate scene state, not saved) ----
lo = Vector((1e9,) * 3); hi = -lo
for o, a, b in keep: lo = Vector(map(min, lo, a)); hi = Vector(map(max, hi, b))
c = (lo + hi) / 2; d = hi - lo
long_ax = max(range(3), key=lambda i: d[i])
sc = bpy.context.scene
for e in ('BLENDER_EEVEE_NEXT', 'BLENDER_EEVEE'):
    try: sc.render.engine = e; break
    except TypeError: pass
try: sc.eevee.taa_render_samples = 48
except Exception: pass
sc.render.resolution_x, sc.render.resolution_y = 1400, 760
sc.render.film_transparent = False
sc.view_settings.view_transform = 'AgX' if 'AgX' in [i.identifier for i in bpy.types.ColorManagedViewSettings.bl_rna.properties['view_transform'].enum_items] else 'Filmic'
w = bpy.data.worlds.new('study'); w.use_nodes = True
bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (0.11, 0.115, 0.12, 1); bg.inputs[1].default_value = 0.5
sc.world = w
for o in list(bpy.data.objects):
    if o.type in ('LIGHT', 'CAMERA'): bpy.data.objects.remove(o)
S = max(d)
def light(name, loc, en, size):
    L = bpy.data.lights.new(name, 'AREA'); L.energy = en * S * S * 4; L.size = S * size
    ob = bpy.data.objects.new(name, L); sc.collection.objects.link(ob); ob.location = c + Vector(loc) * S
    dvec = c - ob.location; ob.rotation_euler = dvec.to_track_quat('-Z', 'Y').to_euler()
light('key', (-1.2, 0.6, 1.4), 45, 1.2)
light('fill', (1.5, 0.4, 0.5), 15, 1.5)
light('rim', (0.3, -1.6, 0.9), 35, 0.8)
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
cam.data.type = 'ORTHO'
views = {}
# muzzle -Y: side from -X puts muzzle on the right
if long_ax == 1:
    views['side'] = (Vector((-1, 0, 0)), 'ORTHO')
    views['q34'] = (Vector((-0.75, -0.55, 0.38)), 'PERSP')
    views['top'] = (Vector((0, 0, 1)), 'ORTHO')
else:
    views['side'] = (Vector((0, -1, 0)) if long_ax == 0 else Vector((-1, 0, 0)), 'ORTHO')
    views['q34'] = (Vector((-0.6, -0.6, 0.45)), 'PERSP')
shots = []
for k, (dv, typ) in views.items():
    dv = dv.normalized(); cam.data.type = typ
    if typ == 'ORTHO':
        cam.data.ortho_scale = S * 1.12; cam.location = c + dv * S * 3
    else:
        cam.data.lens = 50; cam.location = c + dv * S * 1.55
    cam.data.clip_end = S * 20; cam.data.clip_start = S * 0.01
    cam.rotation_euler = (c - cam.location).to_track_quat('-Z', 'Y').to_euler()
    if k == 'top': cam.rotation_euler = (0, 0, math.pi / 2 if long_ax == 1 else 0)
    f = os.path.join(OUT, f'{TAG}__{k}.jpg'); sc.render.filepath = f
    try: sc.render.image_settings.media_type = 'IMAGE'
    except Exception: pass
    sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 88
    bpy.ops.render.render(write_still=True); shots.append(f)
rep['shots'] = shots
rep['dims'] = list(d); rep['long_axis'] = 'XYZ'[long_ax]
json.dump(rep, open(os.path.join(OUT, f'{TAG}.json'), 'w'), indent=1)
print('REPORT', json.dumps({k: rep[k] for k in ('relinked', 'ok', 'missing', 'no_material_parts')}))
