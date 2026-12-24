import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','pack_series2.py'): shutil.copy(f,f+'.pre_mtx')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  mam: { label'); j=s.index('\n',i); L=s[i:j]
def sb(p,b):
    global L
    L,n=re.subn(p,b,L); assert n==1,p
sb(r", anchor: \[[^\]]*\]",', rcol: 0x58fff0, anchor: [-524.4, -151.2]'); sb(r"lt: \[[^\]]*\]",'lt: [-251.5, -129.4]'); sb(r"sight: \[[^\]]*\]",'sight: [-394.5, 100.0]')
sb(r"parts: \{[^}]*\}","carry: { GlowCyanMag: 'Mag', OpticFrostMag: 'Mag' }, parts: { Mag: 'mag', Trigger: 'trigger' }")
sb(r"groups: \{[^}]*\}(, hide: \[[^\]]*\])?","groups: { Barrel: 'upper', Rail: 'upper', Body: 'upper', Sight: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Tube: 'lower', Coupler: 'lower', Receiver: 'lower', Stock: 'lower', Trigger: 'lower', Frame: 'attach', Mag: 'attach', Grip: 'attach', GlowCyanMag: 'attach', OpticFrostMag: 'attach' }, hide: []")
wr('src/anim.js',s[:i]+L+s[j:]); print(L)
f=rd('src/fp.js'); assert f.count("NOTUN = new Set(['lzb'")==1; wr('src/fp.js',f.replace("NOTUN = new Set(['lzb'","NOTUN = new Set(['mam', 'lzb'"))
o=rd('src/optics3d.js'); assert o.count("['lzb', 'kbl', 'hyl', 'hgl', 'hns', 'fng'")==1; wr('src/optics3d.js',o.replace("['lzb', 'kbl', 'hyl', 'hgl', 'hns', 'fng'","['mam', 'lzb', 'kbl', 'hyl', 'hgl', 'hns', 'fng'")); print([l[:200] for l in o.split('\n') if re.search(r'\bmam\b',l)][:4])
t=rd('pack_series2.py'); t,k=re.subn(r"'mam': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'lzb'","GLBN = {'mam': 'mtx.glb', 'lzb'"),("GUNS = {'lzb'","GUNS = {'mam': 'assets_uc_mtx', 'lzb'"),("FULLRES = {'lzb'","FULLRES = {'mam', 'lzb'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
