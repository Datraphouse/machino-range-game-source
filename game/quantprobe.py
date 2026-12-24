# quantprobe.py gun... : how small would a model get with 16-bit positions / uvs and 8-bit normals (nothing is written)
import sys,json,struct,gzip,numpy as np
from collections import Counter
CT={5120:'i1',5121:'u1',5122:'<i2',5123:'<u2',5125:'<u4',5126:'<f4'}; NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}
A=B=0
for g in sys.argv[1:]:
    b=open(f'dist/anim/{g}.glb','rb').read(); n=struct.unpack('<I',b[12:16])[0]; J=json.loads(b[20:20+n]); D=b[28+n:]; out=[json.dumps(J).encode()]; S=Counter(); err=0
    for m in J['meshes']:
        for p in m['primitives']:
            for k,i in list(p['attributes'].items())+[('IDX',p['indices'])]:
                a=J['accessors'][i]; v=J['bufferViews'][a['bufferView']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); c=NC[a['type']]; x=np.frombuffer(D,CT[a['componentType']],a['count']*c,o).reshape(-1,c); S[k]+=x.nbytes
                if k=='IDX' or a['componentType']!=5126: out.append(x.tobytes()); continue
                if k in('NORMAL','TANGENT'): out.append(np.pad(np.round(x*127).astype('i1'),((0,0),(0,4-c))).tobytes()); continue
                lo,hi=x.min(0),x.max(0); q=np.round((x-lo)/np.maximum(hi-lo,1e-9)*65535); 
                if k=='POSITION': err=max(err,float((hi-lo).max())/65535/2*1000)
                out.append(np.pad(q.astype('<u2'),((0,0),(0,c%2))).tobytes())
    z0,z1=len(gzip.compress(b,6)),len(gzip.compress(b''.join(out),6)); A+=z0; B+=z1; print(g,round(len(b)/1e6,2),'gz',round(z0/1e6,2),'->',round(z1/1e6,2),'max shift mm %.5f'%err,dict(S))
print('total',round(A/1e6,1),'->',round(B/1e6,1))
