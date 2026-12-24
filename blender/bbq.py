import bpy,sys
for o in bpy.data.objects:
    if o.type!='MESH': continue
    P=[o.matrix_world@v.co for v in o.data.vertices]
    if not P: continue
    print('BB',o.name,[round(f(p[i] for p in P)*1000) for i in range(3) for f in (min,max)])
    s={}
    for f in o.data.polygons:
        c=o.matrix_world@f.center
        if abs(c.y)>.05 or c.z<-.15 or c.z>.1 or c.x>.02 or c.x<-.52: k=(o.data.materials[f.material_index].name); s.setdefault(k,[0,tuple(round(x*1000) for x in c)]); s[k][0]+=1
    s and print('  OUT',s)
