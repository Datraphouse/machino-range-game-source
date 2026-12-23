import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','pack_series2.py'): shutil.copy(f,f+'.pre_kbx')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  kbl: { label'); j=s.index('\n',i); L=s[i:j]
def sb(p,b):
    global L
    L,n=re.subn(p,b,L); assert n==1,p
sb(r", anchor: \[[^\]]*\]",', rcol: 0x58fff0, anchor: [-524.5, -96.9]'); sb(r"lt: \[[^\]]*\]",'lt: [-128.0, -97.7]'); sb(r"sight: \[[^\]]*\]",'sight: [-328.4, 112.8]')
sb(r"carry: \{[^}]*\}","carry: { GlowCyanDrum: 'Drum', OpticFrostDrum: 'Drum' }")
sb(r"groups: \{[^}]*\}(, hide: \[[^\]]*\])?","groups: { Barrel: 'upper', Rail: 'upper', Housing: 'upper', Holo: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Receiver: 'lower', Grip: 'lower', Foregrip: 'lower', Stock: 'lower', Trigger: 'lower', Drum: 'attach', Bracket: 'attach', GlowCyanDrum: 'attach', OpticFrostDrum: 'attach' }, hide: []")
wr('src/anim.js',s[:i]+L+s[j:]); print(L)
f=rd('src/fp.js'); assert f.count("NOTUN = new Set(['hyl'")==1; wr('src/fp.js',f.replace("NOTUN = new Set(['hyl'","NOTUN = new Set(['kbl', 'hyl'"))
o=rd('src/optics3d.js'); assert o.count("['hyl', 'hgl', 'hns', 'fng'")==1; wr('src/optics3d.js',o.replace("['hyl', 'hgl', 'hns', 'fng'","['kbl', 'hyl', 'hgl', 'hns', 'fng'")); print([l[:200] for l in o.split('\n') if re.search(r'\bkbl\b',l)][:4])
t=rd('pack_series2.py'); t,k=re.subn(r"'kbl': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'hyl'","GLBN = {'kbl': 'kbx.glb', 'hyl'"),("GUNS = {'hyl'","GUNS = {'kbl': 'assets_uc_kbx', 'hyl'"),("FULLRES = {'hyl'","FULLRES = {'kbl', 'hyl'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
