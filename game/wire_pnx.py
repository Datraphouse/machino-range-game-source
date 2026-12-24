import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','src/rls_parts.js','pack_series2.py'): shutil.copy(f,f+'.pre_pnx')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  pnk: { label'); j=s.index('\n',i); L=s[i:j]
def sb(p,b):
    global L
    L,n=re.subn(p,b,L); assert n==1,p
sb(r", anchor: \[[^\]]*\]",', rcol: 0x58fff0, anchor: [-417.8, -161.5]'); sb(r"lt: \[[^\]]*\]",'lt: [-108.8, -176.4]'); sb(r"muzzle: \[[^\]]*\]",'muzzle: [7, 0]'); sb(r"sight: \[[^\]]*\]",'sight: [-202.6, 88.0]')
sb(r"groups: \{[^}]*\}(, hide: \[[^\]]*\])?","groups: { Cage: 'upper', Housing: 'upper', Bay: 'upper', Optic: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Tube: 'lower', Frame: 'lower', Foregrip: 'lower', Grip: 'attach', Stock: 'attach', Trigger: 'attach' }, hide: []")
wr('src/anim.js',s[:i]+L+s[j:])
for f,a,b in (('src/fp.js',"NOTUN = new Set(['ops'","NOTUN = new Set(['pnk', 'ops'"),('src/optics3d.js',"['ops', 'mna', 'mse'","['pnk', 'ops', 'mna', 'mse'"),('src/rls_parts.js',"NO_BAKE = new Set(['ops'","NO_BAKE = new Set(['pnk', 'ops'")):
    t=rd(f); assert t.count(a)==1,a; wr(f,t.replace(a,b))
t=rd('pack_series2.py'); t,k=re.subn(r"'pnk': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'ops'","GLBN = {'pnk': 'pnx.glb', 'ops'"),("GUNS = {'ops'","GUNS = {'pnk': 'assets_uc_pnx', 'ops'"),("FULLRES = {'ops'","FULLRES = {'pnk', 'ops'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
