# Colour "look" pass: render the gun in full colour from the camera fitted to the reference photo, warped onto the
# reference canvas pixel-for-pixel. blender -b <blend> --python look.py -- <gid>  -> renders/look/<gid>_model.png (+ _mask.png)
# then: python look_sheet.py <gid>  -> side-by-side, overlay, edge and zoomed part sheet
import bpy, os, sys, numpy as np
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gun_trace.py')).read()
exec(compile(src.split('# shaded beauty-ish')[0], 'gun_trace_head', 'exec'))
LOOK = os.path.join(ROOT, 'renders', 'look'); os.makedirs(LOOK, exist_ok=True)
for eng in ('BLENDER_EEVEE_NEXT', 'BLENDER_EEVEE', 'CYCLES'):
    try: sc.render.engine = eng; break
    except TypeError: pass
if sc.render.engine == 'CYCLES': sc.cycles.samples = 48
sc.view_settings.view_transform = 'AgX' if 'AgX' in [i.identifier for i in bpy.types.ColorManagedViewSettings.bl_rna.properties['view_transform'].enum_items] else 'Filmic'
w = sc.world; w.use_nodes = True; nt = w.node_tree
bg = next(n for n in nt.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (0.85, 0.85, 0.85, 1); bg.inputs[1].default_value = 0.9
for nm, rot, e in (('k1', (0.9, 0.2, 0.6), 4.0), ('k2', (1.2, -0.3, -2.4), 1.5)):
    L = bpy.data.lights.new(nm, 'SUN'); L.energy = e; o = bpy.data.objects.new(nm, L); sc.collection.objects.link(o); o.rotation_euler = rot
if len(ARGS) > 1:                                   # baked blend: show the atlas colour maps
    for m in bpy.data.materials:
        if m.name.startswith('ATLAS_'):
            m.use_nodes = True; t = m.node_tree; b = next(n for n in t.nodes if n.type == 'BSDF_PRINCIPLED')
            tx = t.nodes.new('ShaderNodeTexImage'); tx.image = bpy.data.images.load(os.path.join(ROOT, 'game', ARGS[1], m.name[6:] + '_color.png'))
            t.links.new(tx.outputs[0], b.inputs['Base Color']); b.inputs['Metallic'].default_value = 0.2; b.inputs['Roughness'].default_value = 0.6
FR = 1600; MS = FR / 360.0
sc.render.resolution_x = FR; sc.render.resolution_y = int(FR * RH / RW); sc.render.film_transparent = True
place(P); sc.render.filepath = TMP; bpy.ops.render.render(write_still=True)
IMG = load_png(TMP)
S = s / FS; gy, gx = np.mgrid[0:RH, 0:RW]
u = (((gx - c[0] / FS) / S + Mc[0]) * MS).astype(int); v = (((gy - c[1] / FS) / S + Mc[1]) * MS).astype(int)
ok = (u >= 0) & (u < IMG.shape[1]) & (v >= 0) & (v < IMG.shape[0])
OUTI = np.zeros((RH, RW, 4), np.float32); OUTI[ok] = IMG[v[ok], u[ok]]
im = bpy.data.images.new('lk', RW, RH, alpha=True); im.pixels.foreach_set(OUTI[::-1].ravel())
im.filepath_raw = os.path.join(LOOK, GID + '_model.png'); im.file_format = 'PNG'; im.save()
print('LOOK', GID, RW, RH)
