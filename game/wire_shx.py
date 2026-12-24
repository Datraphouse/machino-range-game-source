import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','pack_series2.py'): shutil.copy(f,f+'.pre_shx')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  shi: { label'); j=s.index('\n',i); L=s[i:j]
def sb(p,b):
    global L
    L,n=re.subn(p,b,L); assert n==1,p
sb(r", anchor: \[[^\]]*\]",', rcol: 0x58fff0, anchor: [-562.5, -126.8]'); sb(r"lt: \[[^\]]*\]",'lt: [-345.0, -55.5]'); sb(r"sight: \[[^\]]*\]",'sight: [-459.5, 78.0]')
sb(r"parts: \{[^}]*\}","parts: { Mag: 'mag', Trigger: 'trigger' }")
sb(r"groups: \{[^}]*\}(, hide: \[[^\]]*\])?","groups: { Barrel: 'upper', Handguard: 'upper', Power: 'upper', Ammo: 'upper', Optic: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Frame: 'lower', Trigger: 'lower', Receiver: 'attach', Cheek: 'attach', Mag: 'attach' }, hide: []")
wr('src/anim.js',s[:i]+L+s[j:])
for f,a,b in (('src/fp.js',"NOTUN = new Set(['rbz'","NOTUN = new Set(['shi', 'rbz'"),('src/fp.js',"RLF = { mam: [-0.02, 0.07, -0.2] }","RLF = { mam: [-0.02, 0.07, -0.2], shi: [-0.02, 0.08, -0.24] }"),('src/optics3d.js',"['rbz', 'rwb', 'pnk'","['shi', 'rbz', 'rwb', 'pnk'")):
    t=rd(f); assert t.count(a)==1,a; wr(f,t.replace(a,b))
t=rd('pack_series2.py'); t,k=re.subn(r"'shi': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'rbz'","GLBN = {'shi': 'shx.glb', 'rbz'"),("GUNS = {'rbz'","GUNS = {'shi': 'assets_uc_shx', 'rbz'"),("FULLRES = {'rbz'","FULLRES = {'shi', 'rbz'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
