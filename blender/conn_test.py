import bpy
for o in list(bpy.data.objects):
    if o.type == 'MESH' and o.name not in ('Latch', 'Trigger', 'Receiver'): bpy.data.objects.remove(o)
for x in (.4, .41): bpy.ops.mesh.primitive_cube_add(size=.005, location=(x, 0, .3))
