import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','pack_series2.py'): shutil.copy(f,f+'.pre_wkx')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  wke: { label'); j=s.index('\n',i); L=s[i:j]
def sb(p,b):
    global L
    L,n=re.subn(p,b,L); assert n==1,p
sb(r", anchor: \[[^\]]*\]",', rcol: 0x58fff0, anchor: [-671.8, -109.4]'); sb(r"lt: \[[^\]]*\]",'lt: [-271.6, -32.4]'); sb(r"sight: \[[^\]]*\]",'sight: [-386.0, 73.0]')
sb(r"muzzle: \[[^\]]*\]",'muzzle: [5, 0]')
sb(r"groups: \{[^}]*\}(, hide: \[[^\]]*\])?","groups: { Brake: 'upper', Barrel: 'upper', Handguard: 'upper', Cells: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Receiver: 'lower', Clamp: 'lower', Action: 'lower', Sight: 'lower', Trigger: 'lower', Magwell: 'attach', Mag: 'attach', Grip: 'attach', Stock: 'attach' }, hide: []")
wr('src/anim.js',s[:i]+L+s[j:])
for f,a,b in (('src/fp.js',"NOTUN = new Set(['vsp'","NOTUN = new Set(['wke', 'vsp'"),('src/optics3d.js',"['vsp', 'thc', 'tmk', 'shi'","['wke', 'vsp', 'thc', 'tmk', 'shi'")):
    t=rd(f); assert t.count(a)==1,a; wr(f,t.replace(a,b))
t=rd('pack_series2.py'); t,k=re.subn(r"'wke': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'vsp'","GLBN = {'wke': 'wkx.glb', 'vsp'"),("GUNS = {'vsp'","GUNS = {'wke': 'assets_uc_wkx', 'vsp'"),("FULLRES = {'vsp'","FULLRES = {'wke', 'vsp'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
