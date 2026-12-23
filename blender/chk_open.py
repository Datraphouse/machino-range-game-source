import bpy,bmesh,collections
for o in bpy.data.objects:
    if o.type!='MESH': continue
    b=bmesh.new(); b.from_mesh(o.data); n=sum(1 for e in b.edges if len(e.link_faces)==1); L=sum(e.calc_length() for e in b.edges if len(e.link_faces)==1)*1000
    if n: print('OPEN',o.name,n,'edges',round(L),'mm')
