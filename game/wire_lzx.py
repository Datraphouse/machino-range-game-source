import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','pack_series2.py'): shutil.copy(f,f+'.pre_lzx')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  lzb: { label'); j=s.index('\n',i); L=s[i:j]
def sb(p,b):
    global L
    L,n=re.subn(p,b,L); assert n==1,p
sb(r", anchor: \[[^\]]*\]",', rcol: 0x58fff0, anchor: [-578.8, -102.8]'); sb(r"lt: \[[^\]]*\]",'lt: [-205.9, -69.9]'); sb(r"sight: \[[^\]]*\]",'sight: [-349.5, 138.0]')
sb(r"parts: \{[^}]*\}","carry: { GlowCyanBat: 'Battery', OpticFrostBat: 'Battery' }, parts: { Battery: 'mag', Trigger: 'trigger' }")
sb(r"groups: \{[^}]*\}(, hide: \[[^\]]*\])?","groups: { Barrel: 'upper', Rail: 'upper', Cradle: 'upper', Block: 'upper', Cells: 'upper', Sight: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Receiver: 'lower', Lens: 'lower', Grip: 'lower', Stock: 'lower', Trigger: 'lower', Frame: 'attach', Battery: 'attach', GlowCyanBat: 'attach', OpticFrostBat: 'attach' }, hide: []")
wr('src/anim.js',s[:i]+L+s[j:]); print(L)
f=rd('src/fp.js'); assert f.count("NOTUN = new Set(['kbl'")==1; wr('src/fp.js',f.replace("NOTUN = new Set(['kbl'","NOTUN = new Set(['lzb', 'kbl'"))
o=rd('src/optics3d.js'); assert o.count("['kbl', 'hyl', 'hgl', 'hns', 'fng'")==1; wr('src/optics3d.js',o.replace("['kbl', 'hyl', 'hgl', 'hns', 'fng'","['lzb', 'kbl', 'hyl', 'hgl', 'hns', 'fng'")); print([l[:200] for l in o.split('\n') if re.search(r'\blzb\b',l)][:4])
t=rd('pack_series2.py'); t,k=re.subn(r"'lzb': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'kbl'","GLBN = {'lzb': 'lzx.glb', 'kbl'"),("GUNS = {'kbl'","GUNS = {'lzb': 'assets_uc_lzx', 'kbl'"),("FULLRES = {'kbl'","FULLRES = {'lzb', 'kbl'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
