# addpack.py file ... : gz the given dist files into ONE new pack, point vfs_index.json at it (url = PENDING<n> until uploaded). Sheets (.webp) ship as page files.
import json,gzip,os,sys,zipfile
os.chdir(os.path.dirname(os.path.abspath(__file__))); A='../game/dist/anim'; I=json.load(open('vfs_index.json')); gz=set(I['gz']); assert 'PENDING' not in json.dumps(I['urls']); N=len(I['packs']); p=f'pack{N}.zip'; assert not os.path.exists(p)
src={k:open(f'{A}/{k}','rb').read() for k in sys.argv[1:]}
with zipfile.ZipFile(p,'w',zipfile.ZIP_STORED) as z:
    for k,b in src.items(): z.writestr(zipfile.ZipInfo(k),gzip.compress(b,9,mtime=0)); gz.add(k)
R=open(p,'rb').read()
with zipfile.ZipFile(p) as z:
    for m in z.infolist():
        h=m.header_offset; o=h+30+int.from_bytes(R[h+26:h+28],'little')+int.from_bytes(R[h+28:h+30],'little'); assert gzip.decompress(R[o:o+m.file_size])==src[m.filename]; I['files'][m.filename]=[[N,o,m.file_size]]
I['gz']=sorted(gz); I['packs'].append(len(R)); I['urls'].append(f'PENDING{N}'); json.dump(I,open('vfs_index.json','w')); print(p,len(R),'bytes',list(src))
