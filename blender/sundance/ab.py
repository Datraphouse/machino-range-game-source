# blender -b --factory-startup --python ab.py -- a.glb b.glb out.png : smooth clay, same camera, before | after close-ups (belt, chest, shins)
import bpy, sys, math; from mathutils import Vector
a, b, out = sys.argv[sys.argv.index('--') + 1:]; S = bpy.context.scene; bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene
S.render.engine = 'BLENDER_WORKBENCH'; S.display.shading.light = 'MATCAP'; S.display.shading.studio_light = 'metal_carpaint.exr'; S.display.shading.color_type = 'SINGLE'; S.display.shading.single_color = (.6, .6, .6); S.display.render_aa = '8'; S.render.resolution_x = S.render.resolution_y = 620
c = bpy.data.objects.new('c', bpy.data.cameras.new('c')); S.collection.objects.link(c); S.camera = c; c.data.type = 'ORTHO'
for k, f in enumerate((a, b)):
    [bpy.data.objects.remove(o) for o in list(S.objects) if o != c]; bpy.ops.import_scene.gltf(filepath=f)
    for o in S.objects:
        if o.type not in ('MESH', 'CAMERA'): o.hide_render = True
        if o.type == 'MESH' and not o.name.startswith('M2_'): o.hide_render = True
    for j, (z, h, az) in enumerate(((1.34, .56, 20), (1.05, .44, 25), (.36, .74, 40), (1.42, .30, 75))):
        q = math.radians(az); d = Vector((math.sin(q), -math.cos(q), 0)); t = Vector((.28 if j == 3 else .12 if j == 2 else 0, 0, z)); c.location = t + d * 3; c.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler(); c.data.ortho_scale = h; S.render.filepath = f'{out}_{k}{j}.png'; bpy.ops.render.render(write_still=True)
