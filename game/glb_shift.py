# python glb_shift.py file.glb Node x0 x1 z0 z1 ymin dy   (gun mm) : slide the vertices of one mesh that sit in a box sideways; used for small sight fixes after the bake
import sys, json, struct, numpy as np
f,node=sys.argv[1:3]; x0,x1,z0,z1,ym,dy=map(float,sys.argv[3:9]); b=bytearray(open(f,'rb').read()); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); off=20+n+8
nd=next(q for q in j['nodes'] if q.get('name')==node); print({k:nd.get(k) for k in ('translation','rotation','scale')}, j.get('extensionsUsed'))
for p in j['meshes'][nd['mesh']]['primitives']:
    a=j['accessors'][p['attributes']['POSITION']]; v=j['bufferViews'][a['bufferView']]; st=v.get('byteStride',12); s=off+v.get('byteOffset',0)+a.get('byteOffset',0); assert a['componentType']==5126
    P=np.stack([np.frombuffer(bytes(b[s+i*st:s+i*st+12]),'<f4') for i in range(a['count'])]); t=np.array(nd.get('translation',[0,0,0])); G=(P+t)*1000; print('min',G.min(0),'max',G.max(0))
    m=(G[:,0]>x0)&(G[:,0]<x1)&(G[:,1]>z0)&(G[:,1]<z1)&(np.abs(G[:,2])>ym); print('moved',m.sum(),'side z',G[m][:,2].min() if m.any() else None,G[m][:,2].max() if m.any() else None)
    if len(sys.argv)>9:
        for i in np.nonzero(m)[0]: P[i,2]+=np.sign(P[i,2])*dy/1000; b[s+i*st:s+i*st+12]=P[i].astype('<f4').tobytes()
if len(sys.argv)>9: open(f,'wb').write(b); print('written')
