import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','pack_series2.py'): shutil.copy(f,f+'.pre_vsx')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  vsp: { label'); j=s.index('\n',i); L=s[i:j]
def sb(p,b):
    global L
    L,n=re.subn(p,b,L); assert n==1,p
sb(r", anchor: \[[^\]]*\]",', rcol: 0x58fff0, anchor: [-857.5, -79.7]'); sb(r"lt: \[[^\]]*\]",'lt: [-581.1, -72.0]'); sb(r"sight: \[[^\]]*\]",'sight: [-905.0, 92.5]')
sb(r"mech: 'none'","mech: 'boltaction'")
sb(r"groups: \{[^}]*\}(, hide: \[[^\]]*\])?","groups: { Brake: 'upper', Barrel: 'upper', Canopy: 'upper', Plate: 'upper', Scope: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Clamp: 'lower', Receiver: 'lower', Mag: 'lower', Trigger: 'lower', Bolt: 'lower', Mount: 'lower', Chassis: 'attach', Grip: 'attach', Stock: 'attach' }, hide: []")
wr('src/anim.js',s[:i]+L+s[j:])
for f,a,b in (('src/fp.js',"NOTUN = new Set(['thc'","NOTUN = new Set(['vsp', 'thc'"),('src/optics3d.js',"['thc', 'tmk', 'shi'","['vsp', 'thc', 'tmk', 'shi'")):
    t=rd(f); assert t.count(a)==1,a; wr(f,t.replace(a,b))
t=rd('pack_series2.py'); t,k=re.subn(r"'vsp': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'thc'","GLBN = {'vsp': 'vsx.glb', 'thc'"),("GUNS = {'thc'","GUNS = {'vsp': 'assets_uc_vsx', 'thc'"),("FULLRES = {'thc'","FULLRES = {'vsp', 'thc'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
