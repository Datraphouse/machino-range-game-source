# addpack.py file ... : gz the given dist files into ONE new pack, point vfs_index.json at it (url = PENDING<n> until uploaded). Sheets (.webp) ship as page files.
import json,gzip,os,sys,zipfile
os.chdir(os.path.dirname(os.path.abspath(__file__))); A='../game/dist/anim'; I=json.load(open('vfs_index.json')); gz=set(I['gz']); assert 'PENDING' not in json.dumps(I['urls']); N=len(I['packs']); p=f'pack{N}.zip'; assert not os.path.exists(p)
src={k:open(f'{A}/{k}','rb').read() for k in sys.argv[1:]}
import mq; RAW=dict(src); CM=lambda k:k.endswith('.glb') and not k.startswith(('rls_','machino','mx_','s1_','h1_')) and '/' not in k
for k in src:      # gun models go up in compact form (game/src/mq.js unpacks them); checked against the original here
    if CM(k) and (e:=mq.enc(src[k])) is not None: w=mq.check(src[k],e); assert w[0]<.02 and w[2]<.15,(k,w); src[k]=e
with zipfile.ZipFile(p,'w',zipfile.ZIP_STORED) as z:
    for k,b in src.items(): z.writestr(zipfile.ZipInfo(k),gzip.compress(b,9,mtime=0)); gz.add(k)
R=open(p,'rb').read()
with zipfile.ZipFile(p) as z:
    for m in z.infolist():
        h=m.header_offset; o=h+30+int.from_bytes(R[h+26:h+28],'little')+int.from_bytes(R[h+28:h+30],'little'); assert gzip.decompress(R[o:o+m.file_size])==src[m.filename]; I['files'][m.filename]=[[N,o,m.file_size]]
I['gz']=sorted(gz); I['packs'].append(len(R)); I['urls'].append(f'PENDING{N}'); json.dump(I,open('vfs_index.json','w')); print(p,len(R),'bytes',list(src))
L={n for f in I['files'].values() for n,_,_ in f}; ROOM=1073741824-sum(os.path.getsize(f'pack{n}.zip') for n in L if os.path.exists(f'pack{n}.zip')); print('cloud room left if every unused pack is deleted: %.0f MB'%(ROOM/1e6)); assert ROOM>40e6,'CLOUD NEARLY FULL: run compact.py plan before uploading'
