# orphans.py <transcript.jsonl> : cloud packs that the live index does not use (read-only)
import json,re,sys,os
last=None
for l in open(sys.argv[1],encoding='utf8'):
    if l.count('opaque_id')>50 and 'max_bytes' in l: last=l
t=last.replace('\\"','"')
A={m[0]:(int(m[1]),m[2],m[3]) for m in re.findall(r'"opaque_id":"(\w+)".*?"size_bytes":(\d+),"sha256":"(\w+)".*?"created_at":"([^"]+)"',t)}
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def used(f):
    I=json.load(open(f)); L={n for s in I['files'].values() for n,_,_ in s}; return I,{I['urls'][n].split('/')[-1]:n for n in L}
O,uo=used('vfs_index.before_699.json'); I,un=used('vfs_index.json')
print('assets',len(A),sum(a[0] for a in A.values())/1e6,'used by live v698',len(uo),'missing from cloud',[n for u,n in uo.items() if u not in A])
allu={u.split('/')[-1]:n for n,u in enumerate(O['urls'])}
r=[(allu.get(k,'?'),k[:8],round(v[0]/1e6,2),v[2][:10]) for k,v in A.items() if k not in uo]
print('unused now',len(r),round(sum(x[2] for x in r),1),'MB'); print(r)
print('also freed once v699 is live',[(n,O['packs'][n]) for u,n in uo.items() if u not in un])
import hashlib
print('FULL'); 
for k,v in A.items():
    if k not in uo:
        n=allu.get(k); f=f'pack{n}.zip'; print(n,k,'local copy', 'same' if os.path.exists(f) and hashlib.sha256(open(f,'rb').read()).hexdigest()==v[1] else 'DIFFERENT/none', 'in v699' if k in un else 'not in v699')
