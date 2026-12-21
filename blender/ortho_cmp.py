# blender -b <id>.blend --python ortho_cmp.py -- <id> PX0 PY0 MMPX ref_side.png out.png : ortho near-side render in the ref's px frame, blended over it
import bpy, sys, math
a = sys.argv[sys.argv.index('--') + 1:]; gid, PX0, PY0, MMPX, W, H, out = a[0], float(a[1]), float(a[2]), float(a[3]), int(a[4]), int(a[5]), a[6]
sc = bpy.context.scene
for o in list(sc.objects):
    if o.type in ('CAMERA', 'LIGHT'): bpy.data.objects.remove(o)
    elif o.type == 'MESH' and o.name == 'Case': o.hide_render = True
cd = bpy.data.cameras.new('oc'); cd.type = 'ORTHO'; cd.ortho_scale = max(W, H) * MMPX / 1000
cam = bpy.data.objects.new('oc', cd); sc.collection.objects.link(cam); sc.camera = cam
cam.location = ((PX0 - W / 2) * MMPX / 1000, 2.0, (PY0 - H / 2) * MMPX / 1000); cam.rotation_euler = (math.pi / 2, 0, math.pi)
for e, r in ((3.0, (0.9, 0, 0.6)), (1.5, (0.9, 0, -2.4))):
    ld = bpy.data.lights.new('l', 'SUN'); ld.energy = e; lo = bpy.data.objects.new('l', ld); lo.rotation_euler = r; sc.collection.objects.link(lo)
sc.render.engine = 'BLENDER_EEVEE' if 'BLENDER_EEVEE' in [i.identifier for i in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items] else 'BLENDER_EEVEE_NEXT'
sc.render.resolution_x, sc.render.resolution_y = W, H; sc.render.film_transparent = True; import os; sc.render.filepath = os.path.abspath(out + '.raw.png')
bpy.ops.render.render(write_still=True)
print('RAW', out)
