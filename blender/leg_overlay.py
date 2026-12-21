# Trace overlay: ortho side render of <id>.blend registered to the reference photo (same px->mm mapping as build_<id>.py),
# composited over the photo at 50% plus a silhouette diff (red = ref only, cyan = model only).
# Run: blender -b <id>.blend --python leg_overlay.py -- <id> "<ref path>" PX0 PY0 MMPX [GUI]
#   with GUI (no -b): leaves the reference as a calibrated image empty behind the gun in a side ortho viewport.
import bpy, sys, os, math
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]
gid, ref, PX0, PY0, MMPX = a[0], a[1], float(a[2]), float(a[3]), float(a[4])
gui = len(a) > 5
img = bpy.data.images.load(ref); W, H = img.size
s = 0.001 * MMPX
cx, cz = (PX0 - W / 2) * s, (PY0 - H / 2) * s
sc = bpy.context.scene
# reference as image empty, facing +Y viewer, flipped so photo-left = +X
e = bpy.data.objects.new('REF_' + gid, None); e.empty_display_type = 'IMAGE'; e.data = img
e.empty_display_size = W * s; e.rotation_euler = (math.pi / 2, 0, math.pi)
e.location = (cx, -0.2, cz); e.empty_image_depth = 'BACK'; e.color[3] = 0.55; e.use_empty_image_alpha = True
sc.collection.objects.link(e)
cam = bpy.data.cameras.new('trc'); cam.type = 'ORTHO'; cam.ortho_scale = W * s
co = bpy.data.objects.new('TRACE_CAM', cam); co.location = (cx, 1.5, cz); co.rotation_euler = (math.pi / 2, 0, math.pi)
sc.collection.objects.link(co); sc.camera = co
if gui:
    for ar in bpy.context.screen.areas:
        if ar.type == 'VIEW_3D':
            sp = ar.spaces[0]; sp.shading.type = 'SOLID'; sp.shading.show_xray = True; sp.shading.xray_alpha = 0.6
            sp.region_3d.view_perspective = 'CAMERA'

else:
    e.hide_render = True
    sc.render.resolution_x, sc.render.resolution_y = W, H; sc.render.resolution_percentage = 100
    sc.render.film_transparent = True; sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'
    try: sc.render.engine = 'BLENDER_EEVEE_NEXT'
    except TypeError: sc.render.engine = 'BLENDER_EEVEE'
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'renders', 'trace'); os.makedirs(out, exist_ok=True)
    sc.render.filepath = os.path.join(out, gid + '_ovm.png'); bpy.ops.render.render(write_still=True)
