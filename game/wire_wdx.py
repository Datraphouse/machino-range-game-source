import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','pack_series2.py'): shutil.copy(f,f+'.pre_wdx')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  wdm: { label'); j=s.index('\n',i); L=s[i:j]
def sb(p,b):
    global L
    L,n=re.subn(p,b,L); assert n==1,p
sb(r", anchor: \[[^\]]*\]",', rcol: 0x58fff0, anchor: [-767.2, -91.6]'); sb(r"lt: \[[^\]]*\]",'lt: [-426.1, -70.0]'); sb(r"sight: \[[^\]]*\]",'sight: [-608.0, 94.0]')
sb(r"muzzle: \[[^\]]*\]",'muzzle: [0, 0]')
sb(r"groups: \{[^}]*\}(, hide: \[[^\]]*\])?","groups: { Brake: 'upper', Barrel: 'upper', Canopy: 'upper', Shroud: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Handguard: 'lower', Gas: 'lower', Receiver: 'lower', Bolt: 'lower', Magwell: 'lower', Mag: 'lower', Trigger: 'lower', Chassis: 'attach', Stock: 'attach', Scope: 'attach' }, hide: []"); sb(r"mech: '[^']*'","mech: 'boltaction'"); sb(r"parts: \{[^}]*\}","parts: { Mag: 'mag', Trigger: 'trigger', Bolt: 'bolt' }")
wr('src/anim.js',s[:i]+L+s[j:])
for f,a,b in (('src/fp.js',"NOTUN = new Set(['wke'","NOTUN = new Set(['wdm', 'wke'"),('src/optics3d.js',"['wke', 'vsp', 'thc', 'tmk', 'shi'","['wdm', 'wke', 'vsp', 'thc', 'tmk', 'shi'")):
    t=rd(f); assert t.count(a)==1,a; wr(f,t.replace(a,b))
t=rd('pack_series2.py'); t,k=re.subn(r"'wdm': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'wke'","GLBN = {'wdm': 'wdx.glb', 'wke'"),("GUNS = {'wke'","GUNS = {'wdm': 'assets_uc_wdx', 'wke'"),("FULLRES = {'wke'","FULLRES = {'wdm', 'wke'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
