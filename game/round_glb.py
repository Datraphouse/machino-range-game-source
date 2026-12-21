# round_glb.py id.. : round vertex floats (pos 1/128 mm, normal 1/512, uv 1/16384) so gzip shrinks the file; format unchanged
import sys,json,struct,gzip,shutil,os,numpy as np
os.makedirs('glb_preround',exist_ok=True)
for g in sys.argv[1:]:
    p=f'dist/anim/{g}.glb'; shutil.copy(p,f'glb_preround/{g}.glb'); b=open(p,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); o=20+n+8; B=bytearray(b); done=set()
    for m in j['meshes']:
        for q in m['primitives']:
            for k,i in q['attributes'].items():
                a=j['accessors'][i]
                if i in done or a['componentType']!=5126: continue
                done.add(i); v=j['bufferViews'][a['bufferView']]; c={'VEC2':2,'VEC3':3,'VEC4':4}[a['type']]; assert v.get('byteStride',4*c)==4*c; s=o+v.get('byteOffset',0)+a.get('byteOffset',0); e=s+a['count']*4*c
                S={'POSITION':131072,'NORMAL':512,'TANGENT':512}.get(k,16384); A=np.round(np.frombuffer(bytes(B[s:e]),'<f4')*S)/S+0.0; A=A.astype('<f4'); B[s:e]=A.tobytes()
                if k=='POSITION': A=A.reshape(-1,3); a['min']=A.min(0).tolist(); a['max']=A.max(0).tolist()
    s=json.dumps(j,separators=(',',':')).encode(); s+=b' '*(-len(s)%4); body=bytes(B[20+n:]); out=struct.pack('<4sII',b'glTF',2,20+len(s)+len(body))+struct.pack('<II',len(s),0x4E4F534A)+s+body
    open(p,'wb').write(out); print(g,round(len(gzip.compress(b,9))/1e6,2),'->',round(len(gzip.compress(out,9))/1e6,2))
