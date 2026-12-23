import bpy,bmesh
o=bpy.data.objects['Foregrip']; b=bmesh.new(); b.from_mesh(o.data)
f=[e for e in b.edges if len(e.link_faces)==1]; s=max(v.co.x for v in b.verts); print('CHK xmax',s,'open near spur tip',sum(e.calc_length() for e in f if e.verts[0].co.x>s-.06))
