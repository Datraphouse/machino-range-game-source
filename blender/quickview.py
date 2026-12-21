# blender -b <id>.blend --factory-startup --python quickview.py -- outprefix [Part,Part to isolate]  : fast workbench side + 3/4 views
import bpy, sys
from mathutils import Vector
a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; only=a[1].split(',') if len(a)>1 else None
sc=bpy.context.scene; ms=[o for o in sc.objects if o.type=='MESH' and not o.hide_render]
if only:
    for o in ms: o.hide_render = o.name not in only
    ms=[o for o in ms if o.name in only]
pts=[o.matrix_world@Vector(c) for o in ms for c in o.bound_box]; lo=Vector([min(p[i] for p in pts) for i in range(3)]); hi=Vector([max(p[i] for p in pts) for i in range(3)]); c=(lo+hi)/2; L=max(hi.x-lo.x,(hi.z-lo.z)*1.79,(hi.y-lo.y)*1.1)*(1.28 if only else 1)
print('PARTS',[(o.name,[round(v*1000) for v in o.dimensions]) for o in ms]); print('BOUNDS',lo,hi)
sc.render.engine='BLENDER_WORKBENCH'; sc.display.shading.light='STUDIO'; sc.display.shading.color_type='MATERIAL'; sc.display.shading.show_cavity=True; sc.display.shading.show_shadows=False
for m in bpy.data.materials:
    if m.node_tree:
        n=next((x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'),None)
        if n and not n.inputs['Base Color'].is_linked: m.diffuse_color=n.inputs['Base Color'].default_value
sc.render.resolution_x,sc.render.resolution_y=1000,560; sc.render.resolution_percentage=100; sc.render.film_transparent=False; sc.render.image_settings.file_format='JPEG'
cam=bpy.data.objects.new('qv',bpy.data.cameras.new('qv')); sc.collection.objects.link(cam); sc.camera=cam; cam.data.type='ORTHO'; cam.data.ortho_scale=L*1.08; cam.data.clip_start=.001; cam.data.clip_end=100
for n,d in (('side',(0,1,0)),('q',(.75,.9,.35))):
    v=Vector(d).normalized(); cam.location=c+v*L*3; cam.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler(); sc.render.filepath=f'{out}_{n}.jpg'; bpy.ops.render.render(write_still=True)
