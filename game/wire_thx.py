import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','pack_series2.py'): shutil.copy(f,f+'.pre_thx')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  thc: { label'); j=s.index('\n',i); L=s[i:j]
def sb(p,b):
    global L
    L,n=re.subn(p,b,L); assert n==1,p
sb(r", anchor: \[[^\]]*\]",', rcol: 0x58fff0, anchor: [-565.6, -130.5]'); sb(r"lt: \[[^\]]*\]",'lt: [-193.5, -162.1]'); sb(r"sight: \[[^\]]*\]",'sight: [-206.0, 103.5]')
sb(r"magAx: \[[^\]]*\], magH: [\d.]+, carry: \{[^}]*\}","magAx: [1, 0, 0], magW: 0.085, carry: { GlowDrum: 'Drum' }")
sb(r"groups: \{[^}]*\}(, hide: \[[^\]]*\])?","groups: { Head: 'upper', Body: 'upper', Rail: 'upper', Sight: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Barrel: 'lower', Drum: 'lower', GlowDrum: 'lower', Shell: 'lower', Trigger: 'lower', Chin: 'attach', Foregrip: 'attach', Frame: 'attach', Stock: 'attach' }, hide: []")
wr('src/anim.js',s[:i]+L+s[j:])
for f,a,b in (('src/fp.js',"NOTUN = new Set(['tmk'","NOTUN = new Set(['thc', 'tmk'"),('src/optics3d.js',"['tmk', 'shi', 'rbz'","['thc', 'tmk', 'shi', 'rbz'")):
    t=rd(f); assert t.count(a)==1,a; wr(f,t.replace(a,b))
t=rd('pack_series2.py'); t,k=re.subn(r"'thc': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'tmk'","GLBN = {'thc': 'thx.glb', 'tmk'"),("GUNS = {'tmk'","GUNS = {'thc': 'assets_uc_thx', 'tmk'"),("FULLRES = {'tmk'","FULLRES = {'thc', 'tmk'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
