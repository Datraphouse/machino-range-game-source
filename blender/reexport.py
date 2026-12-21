# blender -b <gun>_baked.blend --python reexport.py -- <glb path>: drop decal meshes (the photo projection carries the markings) and stray helpers, re-export
import bpy, sys
out = sys.argv[sys.argv.index('--') + 1]
kill = [o for o in bpy.data.objects if o.type == 'MESH' and (o.name.startswith(('Decal', 'Rune', 'GlowText', 'GlowStrip')) or o.name in ('fs', 'gb') or o.name.startswith('led') or max(o.dimensions) > 2.0)]
print('DROP', [o.name for o in kill])
for o in kill: bpy.data.objects.remove(o)
bpy.ops.object.select_all(action='DESELECT')
bpy.ops.export_scene.gltf(filepath=out, export_format='GLB', export_apply=True, export_yup=True, export_image_format='NONE', export_animations=False, export_tangents=False)
bpy.ops.wm.save_mainfile()
