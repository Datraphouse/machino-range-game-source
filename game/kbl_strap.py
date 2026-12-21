# Kablew: chamfered top strap + front/rear feet so the gun stays one piece while the drum is out. UVs borrowed from a Receiver triangle.
import json, struct, numpy as np
b=open('glb_presplit/kbl.glb','rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); o=20+n; B=bytearray(b[o+8:o+8+struct.unpack('<I',b[o:o+4])[0]])
nd={x['name']:x for x in j['nodes']}; q=j['meshes'][nd['Receiver']['mesh']]['primitives'][0]; print(q, nd['Receiver'])
def rd(i,dt,c):
    a=j['accessors'][i]; v=j['bufferViews'][a['bufferView']]; s=v.get('byteOffset',0)+a.get('byteOffset',0); assert 'byteStride' not in v; return np.frombuffer(bytes(B[s:s+a['count']*c*np.dtype(dt).itemsize]),dt).reshape(-1,c)
ia=j['accessors'][q['indices']]; I=rd(q['indices'],{5123:'<u2',5125:'<u4'}[ia['componentType']],1).reshape(-1,3); P=rd(q['attributes']['POSITION'],'<f4',3); UV=rd(q['attributes']['TEXCOORD_0'],'<f4',2)
print('pos range',P.min(0),P.max(0)); e=P[I]; ar=np.linalg.norm(np.cross(e[:,1]-e[:,0],e[:,2]-e[:,0]),axis=1); nz=np.abs(np.cross(e[:,1]-e[:,0],e[:,2]-e[:,0])[:,1])/np.maximum(ar,1e-12); k=np.argmax(ar*(nz>.9)); T=UV[I[k]]; c=T.mean(0); T=c+(T-c)*.8
V=[];N=[];U=[]
def tri(a,bb,cc):
    a,bb,cc=map(np.array,(a,bb,cc)); m=np.cross(bb-a,cc-a); m=m/np.linalg.norm(m); V.extend([a,bb,cc]); N.extend([m]*3); U.extend(T)
# section in (y across, z up) with 45deg chamfers, swept through stations along x (mm)
def sweep(st):
    R=[]
    for x,w,z0,z1,ch in st: R.append([(x,y,z) for y,z in [(-w+ch,z0),(w-ch,z0),(w,z0+ch),(w,z1-ch),(w-ch,z1),(-w+ch,z1),(-w,z1-ch),(-w,z0+ch)]])
    g=lambda p:(p[0]/1000,p[2]/1000,-p[1]/1000)   # GLB: x forward, y up, z right
    F=[]
    for a,bb in zip(R,R[1:]):
        for i in range(8): k=(i+1)%8; F+= [(a[i],bb[i],bb[k]),(a[i],bb[k],a[k])]
    for r,rev in ((R[0],0),(R[-1],1)):
        for i in range(1,7): F.append((r[0],r[i+1],r[i]) if rev else (r[0],r[i],r[i+1]))
    c0=np.mean([p for r in R for p in r],0)
    for f in F:
        f=[np.array(p,float) for p in f]; ctr=np.mean(f,0); ax=np.array([ctr[0],c0[1],np.interp(ctr[0],[s[0] for s in st],[(s[2]+s[3])/2 for s in st])]); 
        if f is None: continue
        m=np.cross(f[1]-f[0],f[2]-f[0]); d=ctr-ax
        if np.linalg.norm(d[1:])<1e-6: d=np.array([1 if ctr[0]>c0[0] else -1,0,0])
        if abs(m[0])>.99*np.linalg.norm(m): d=np.array([1 if ctr[0]>c0[0] else -1,0,0])
        if m@d<0: f=[f[0],f[2],f[1]]
        h=[np.array(g(p)) for p in f]; m2=np.cross(h[1]-h[0],h[2]-h[0]); d2=np.array(g(d*1000))
        if m2@d2<0: h=[h[0],h[2],h[1]]
        tri(*h)
sweep([(-472,15,66,84,3),(-452,15,69,84,3),(-448,12,70,81,2.5),(-400,12,70,81,2.5),(-396,14,69.5,82.5,2.5),(-364,14,69.5,82.5,2.5),(-360,12,70,81,2.5),(-316,12,70,81,2.5),(-306,15,58,82,3),(-284,15,50,80,3),(-272,13,50,70,3)])
V=np.array(V,'<f4');N=np.array(N,'<f4');U=np.array(U,'<f4'); idx=np.arange(len(V),dtype='<u4')
def put(a,t,ct,tg,mm=0):
    while len(B)%4:B.append(0)
    j['bufferViews'].append({'buffer':0,'byteOffset':len(B),'byteLength':a.nbytes,'target':tg});B.extend(a.tobytes());x={'bufferView':len(j['bufferViews'])-1,'componentType':ct,'count':len(a),'type':t}
    if mm:x.update(min=a.min(0).tolist(),max=a.max(0).tolist())
    j['accessors'].append(x);return len(j['accessors'])-1
pr={'attributes':{'POSITION':put(V,'VEC3',5126,34962,1),'NORMAL':put(N,'VEC3',5126,34962),'TEXCOORD_0':put(U,'VEC2',5126,34962)},'indices':put(idx,'SCALAR',5125,34963),'material':q['material']}
j['meshes'].append({'name':'Strap','primitives':[pr]}); j['nodes'].append({'name':'Strap','mesh':len(j['meshes'])-1}); j['scenes'][0]['nodes'].append(len(j['nodes'])-1)
while len(B)%4:B.append(0)
j['buffers'][0]['byteLength']=len(B); s=json.dumps(j,separators=(',',':')).encode(); s+=b' '*(-len(s)%4)
open('dist/anim/kbl.glb','wb').write(struct.pack('<4sII',b'glTF',2,28+len(s)+len(B))+struct.pack('<II',len(s),0x4E4F534A)+s+struct.pack('<II',len(B),0x004E4942)+bytes(B))
