import bpy
for n in ('Grip','Foregrip','Stock','Receiver'):
    for o in bpy.data.objects:
        if o.type=='MESH' and o.name.endswith(n):
            ys=[v.co.y for v in o.data.vertices]; print('SIDE',o.name,'pos',sum(y>1e-4 for y in ys),'neg',sum(y<-1e-4 for y in ys),round(max(ys),4),round(min(ys),4))
