# retire_pack.py <pack> : live .webp -> page files, everything else live -> one new gz pack; lossless. Leaves the old pack unreferenced (delete needs the user's OK).
import json,gzip,os,sys,zipfile,shutil
os.chdir(os.path.dirname(os.path.abspath(__file__))); K=int(sys.argv[1]); U='C:/Users/USER/Downloads/Armor Wars Royale/cloud_upload'
I=json.load(open('vfs_index.json')); gz=set(I['gz']); assert 'PENDING' not in json.dumps(I['urls']); N=len(I['packs']); web=[]; oth={}
def rd(k): return b''.join((lambda f:(f.seek(o),f.read(s))[1])(open(f'pack{n}.zip','rb')) for n,o,s in I['files'][k])
for k in [k for k,v in I['files'].items() if any(n==K for n,_,_ in v)]:
    b=rd(k)
    if k.endswith('.webp'):
        for r in ('.',U): os.makedirs(os.path.dirname(f'{r}/{k}') or '.',exist_ok=True); open(f'{r}/{k}','wb').write(b)
        web.append(k); del I['files'][k]
    else: oth[k]=b if k in gz else gzip.compress(b,9,mtime=0)
p=f'pack{N}.zip'
with zipfile.ZipFile(p,'w',zipfile.ZIP_STORED) as z:
    for k,b in oth.items(): z.writestr(zipfile.ZipInfo(k),b)
R=open(p,'rb').read(); was={k:(rd(k),k in gz) for k in oth}
with zipfile.ZipFile(p) as z:
    for m in z.infolist():
        h=m.header_offset; o=h+30+int.from_bytes(R[h+26:h+28],'little')+int.from_bytes(R[h+28:h+30],'little'); d=gzip.decompress(R[o:o+m.file_size]); w,g=was[m.filename]
        assert d==(gzip.decompress(w) if g else w); I['files'][m.filename]=[[N,o,m.file_size]]; gz.add(m.filename)
I['gz']=sorted(gz); I['packs'].append(len(R)); I['urls'].append(f'/_blob/sim{N}'); assert not any(n==K for v in I['files'].values() for n,_,_ in v)
json.dump(I,open('vfs_index.json','w')); shutil.copy(p,U); print(p,len(R),list(oth)); print(sum(os.path.getsize(k) for k in web)/1e6,'MB',json.dumps(web)); print('old pack',I['urls'][K],os.path.getsize(f'pack{K}.zip'))
