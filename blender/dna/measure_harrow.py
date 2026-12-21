import bpy
from mathutils import Vector
obs=[o for o in bpy.data.objects if o.type=='MESH']
dg=bpy.context.evaluated_depsgraph_get()
lo=Vector((9,9,9)); hi=-lo; parts={}
for o in obs:
    e=o.evaluated_get(dg); me=e.to_mesh()
    ps=[o.matrix_world@v.co for v in me.vertices]
    a=Vector([min(p[i] for p in ps) for i in range(3)]); b=Vector([max(p[i] for p in ps) for i in range(3)])
    parts[o.name]=(a,b); lo=Vector(map(min,lo,a)); hi=Vector(map(max,hi,b)); e.to_mesh_clear()
d=hi-lo; L=d.x
tris=sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o in obs)
print('MEAS L %.3f H %.3f W %.3f H/L %.3f W/L %.3f fwd/L %.3f'%(L,d.z,d.y,d.z/L,d.y/L,hi.x/L))
print('MEAS sight_top %.3f mag_bottom %.3f barrel/L %.3f tris %d'%(parts['Sight'][1].z, parts['Magazine'][0].z,(parts['Barrel'][1].x-parts['Barrel'][0].x)/L,tris))
mg=parts['Magazine']; print('MEAS mag_centre_x %.3f'%((mg[0].x+mg[1].x)/2))
