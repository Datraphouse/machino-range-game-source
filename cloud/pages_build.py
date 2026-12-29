# pages_build.py OUT : public GitHub Pages copy of the cloud build. Same files as the cloud index, regrouped into one small content-hashed pack per gun
# (p/<group>.<hash>.bin), so an update only changes the packs that changed and visitors only fetch the guns they use.
import json,os,sys,glob,hashlib,gzip,collections
OUT=os.path.abspath(sys.argv[1]); H=os.path.dirname(os.path.abspath(__file__)); os.chdir(H); DIST='../game/dist/anim'
I=json.load(open('vfs_index.json')); gz=set(I['gz']); FH={}
def rd(p,o,l):
    f=FH.get(p) or FH.setdefault(p,open(f'pack{p}.zip','rb')); f.seek(o); b=f.read(l); assert len(b)==l,(p,o,l); return b
get=lambda k:b''.join(rd(*e) for e in I['files'][k])
loose=[k.replace(os.sep,'/') for k in glob.glob('*.webp')+glob.glob('assets_map/*.webp') if k.replace(os.sep,'/') not in I['files']]
guns={k[:-4] for k in I['files'] if k.endswith('.glb') and '/' not in k}
def group(k):
    if k.startswith('assets_map/'): return 'map'
    if k.startswith('sfx/'): return 'sfx-'+(k.split('/')[1] if k.count('/')>1 else 'base')
    g=k.split('.')[0].split('_')[0]; return g if g in guns or g in ('s1','h1') else 'core'
G=collections.defaultdict(list)
for k in sorted(list(I['files'])+loose): G[group(k)].append(k)
os.makedirs(OUT+'/p',exist_ok=True); X={'gz':sorted(gz),'packs':[],'urls':[],'files':{}}; keep=set(); CAP=24<<20
def flush(name,buf,ent):
    b=b''.join(buf); n=f'{name}.{hashlib.sha256(b).hexdigest()[:10]}.bin'; i=len(X['urls']); X['urls'].append('p/'+n); X['packs'].append(len(b)); keep.add(n)
    if not os.path.exists(f'{OUT}/p/{n}'): open(f'{OUT}/p/{n}','wb').write(b)
    for k,o,l in ent: X['files'][k]=[[i,o,l]]
for g,ks in sorted(G.items()):
    buf=[];ent=[];o=0;part=0
    for k in ks:
        b=get(k) if k in I['files'] else open(k,'rb').read()
        if buf and o+len(b)>CAP: flush(f'{g}{part or ""}',buf,ent); buf=[];ent=[];o=0;part+=1
        buf.append(b); ent.append((k,o,len(b))); o+=len(b)
    flush(f'{g}{part or ""}',buf,ent)
for n in os.listdir(OUT+'/p'):
    if n not in keep: os.remove(f'{OUT}/p/{n}')
json.dump(X,open(OUT+'/vfs_index.json','w'),separators=(',',':'))
open('anim.js','wb').write(open(DIST+'/anim.js','rb').read())      # always the current build
for n in ('index.html','anim.js','vfs.js'): open(f'{OUT}/{n}','wb').write(open(n,'rb').read().replace(b'<script>window.__NOBR=true</script>',b'') if n=='index.html' else open(n,'rb').read())     # the public page keeps the battle royale: online matches only work there
open(OUT+'/.nojekyll','w').close()
open(OUT+'/README.md','w').write('# Machino Range\n\nPlayable build: https://datraphouse.github.io/machino-range/\n\nBrowser shooting range. Developers: press F2 in the game (or add ?debug to the link) for wireframe, texture and lighting views, collision boxes, free camera, slow motion and performance numbers. This repo only holds the built game; the source is in machino-range-game-source.\n\nSound credits: Free Firearm Sound Library (CC0), Kenney (CC0), OpenGameArt CC0 packs, Sonniss GDC game audio bundles. Character animations: Adobe Mixamo. Assets are part of the game and are not offered for separate reuse.\n')
# verify every file byte for byte against its source, and against the local game
bad=stale=0; miss=[]
for k,[[i,o,l]] in X['files'].items():
    with open(f"{OUT}/{X['urls'][i]}",'rb') as f: f.seek(o); b=f.read(l)
    if b!=(get(k) if k in I['files'] else open(k,'rb').read()): bad+=1
    if k in gz: b=gzip.decompress(b)
    p=f'{DIST}/{k}'
    if not os.path.exists(p): miss.append(k)
    elif open(p,'rb').read()!=b: stale+=1
print('packs',len(X['urls']),'MB',round(sum(X['packs'])/1e6),'biggest MB',round(max(X['packs'])/1e6,1),'files',len(X['files']),'corrupt',bad,'differs from local',stale,'not in local',miss)
local=[os.path.relpath(os.path.join(r,f),DIST).replace(os.sep,'/') for r,_,fs in os.walk(DIST) for f in fs]
print('local only',[k for k in local if k not in X['files'] and not k.endswith(('.js','.html'))][:60])
assert not bad
