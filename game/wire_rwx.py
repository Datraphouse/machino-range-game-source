import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','pack_series2.py'): shutil.copy(f,f+'.pre_rwx')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  rwb: { label'); j=s.index('\n',i); L=s[i:j]
def sb(p,b):
    global L
    L,n=re.subn(p,b,L); assert n==1,p
sb(r", anchor: \[[^\]]*\]",', rcol: 0x58d8ff, anchor: [-632.0, -106.8]'); sb(r"lt: \[[^\]]*\]",'lt: [-315.4, -78]'); sb(r"muzzle: \[[^\]]*\]",'muzzle: [0, 0]'); sb(r"sight: \[[^\]]*\]",'sight: [-507.4, 67.9]'); sb(r"mag: 6,","mag: 6, rk: 'shells',")
sb(r"groups: \{[^}]*\}(, hide: \[[^\]]*\])?","groups: { Brake: 'upper', Shroud: 'upper', Chin: 'upper', Barrel: 'upper', Optic: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Receiver: 'lower', Pump: 'lower', Grip: 'attach', Stock: 'attach', Trigger: 'attach' }, hide: []")
wr('src/anim.js',s[:i]+L+s[j:])
for f,a,b in (('src/fp.js',"NOTUN = new Set(['pnk'","NOTUN = new Set(['rwb', 'pnk'"),('src/optics3d.js',"['pnk', 'ops', 'mna'","['rwb', 'pnk', 'ops', 'mna'")):
    t=rd(f); assert t.count(a)==1,a; wr(f,t.replace(a,b))
t=rd('pack_series2.py'); t,k=re.subn(r"'rwb': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'pnk'","GLBN = {'rwb': 'rwx.glb', 'pnk'"),("GUNS = {'pnk'","GUNS = {'rwb': 'assets_uc_rwx', 'pnk'"),("FULLRES = {'pnk'","FULLRES = {'rwb', 'pnk'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
