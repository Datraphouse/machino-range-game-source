import bpy
from mathutils import Vector
for o in bpy.data.objects:
    if o.type!='MESH': continue
    V=[(o.matrix_world@v.co)*1000 for v in o.data.vertices]; print('OBJ',o.name,[(round(min(v[i] for v in V)),round(max(v[i] for v in V))) for i in range(3)], len(V))
    b=[(f.index,o.data.materials[f.material_index].name,[tuple(round(c) for c in V[i]) for i in f.vertices][:3]) for f in o.data.polygons if any(V[i].x>5 or V[i].x<-870 or abs(V[i].y)>45 for i in f.vertices)]
    for x in b[:4]: print('   STRAY',len(b),x)
