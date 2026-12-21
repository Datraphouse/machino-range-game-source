# blender -b <id>.blend --factory-startup --python glassview.py -- out.jpg dx dy dz [scale cx cz] : workbench view with glass parts see-through, glow in colour
import bpy, sys
from mathutils import Vector
a=sys.argv[sys.argv.index('--')+1:]; sc=bpy.context.scene; ms=[o for o in sc.objects if o.type=='MESH' and not o.hide_render]
for o in ms:
    o.color=(1,1,1,1)
    for s in o.material_slots:
        m=s.material
        if m and o.name.startswith('OpticFrost'): m.diffuse_color=(.8,.9,1,.16)
        elif m and o.name.startswith('Glow2'): m.diffuse_color=(1,.15,.04,1)
        elif m and o.name.startswith('Glow'): m.diffuse_color=(1,.5,.08,1)
p=[o.matrix_world@Vector(c) for o in ms for c in o.bound_box]; lo=Vector([min(q[i] for q in p) for i in range(3)]); hi=Vector([max(q[i] for q in p) for i in range(3)]); c=(lo+hi)/2; L=(hi.x-lo.x)*1.04
if len(a)>4: L=float(a[4]); c=Vector((float(a[5]),0,float(a[6])))
sc.render.engine='BLENDER_WORKBENCH'; sh=sc.display.shading; sh.light='STUDIO'; sh.color_type='MATERIAL'; sh.show_cavity=True; sh.cavity_type='BOTH'; sh.show_specular_highlight=True
sc.render.resolution_x,sc.render.resolution_y=1500,800; sc.render.resolution_percentage=100; sc.render.film_transparent=False; sc.world=sc.world or bpy.data.worlds.new('w'); sc.world.color=(.8,.8,.8); sc.render.image_settings.file_format='JPEG'
cam=bpy.data.objects.new('gv',bpy.data.cameras.new('gv')); sc.collection.objects.link(cam); sc.camera=cam; cam.data.type='ORTHO'; cam.data.ortho_scale=L; cam.data.clip_start=.001; cam.data.clip_end=100
v=Vector([float(x) for x in a[1:4]]).normalized(); cam.location=c+v*3; cam.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler(); sc.render.filepath=a[0]; bpy.ops.render.render(write_still=True)
