import bpy
for o in bpy.data.objects:
    if o.type!='MESH': continue
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
    n0=len(bpy.data.objects); bpy.ops.mesh.separate(type='LOOSE')
for o in bpy.data.objects:
    if o.type!='MESH': continue
    mw=o.matrix_world; vs=[mw@v.co for v in o.data.vertices]
    ys=[v.y for v in vs]; xs=[v.x for v in vs]; zs=[v.z for v in vs]
    if max(abs(min(ys)),abs(max(ys)))>0.045 or max(ys)-min(ys)>0.07:
        print('FAR', o.name, round(min(xs),3),round(max(xs),3),round(min(ys),3),round(max(ys),3),round(min(zs),3),round(max(zs),3))
