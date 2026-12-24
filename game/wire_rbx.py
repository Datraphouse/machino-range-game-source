import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','pack_series2.py'): shutil.copy(f,f+'.pre_rbx')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  rbz: { label'); j=s.index('\n',i); L=s[i:j]
def sb(p,b):
    global L
    L,n=re.subn(p,b,L); assert n==1,p
sb(r", anchor: \[[^\]]*\]",', rcol: 0x6ff0e8, anchor: [-695.7, -137.0]'); sb(r"lt: \[[^\]]*\]",'lt: [-282.0, -104.1]'); sb(r"muzzle: \[[^\]]*\]",'muzzle: [0, 0]'); sb(r"sight: \[[^\]]*\]",'sight: [-623.4, 79.6]'); sb(r"mag: 6,","mag: 6, rk: 'shells',")
sb(r"groups: \{[^}]*\}(, hide: \[[^\]]*\])?","groups: { Brake: 'upper', Shroud: 'upper', Blade: 'upper', Core: 'upper', Optic: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Receiver: 'lower', Cover: 'lower', Pump: 'lower', Grip: 'attach', Stock: 'attach', Trigger: 'attach' }, hide: []")
wr('src/anim.js',s[:i]+L+s[j:])
for f,a,b in (('src/fp.js',"NOTUN = new Set(['rwb'","NOTUN = new Set(['rbz', 'rwb'"),('src/optics3d.js',"['rwb', 'pnk'","['rbz', 'rwb', 'pnk'")):
    t=rd(f); assert t.count(a)==1,a; wr(f,t.replace(a,b))
t=rd('pack_series2.py'); t,k=re.subn(r"'rbz': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'rwb'","GLBN = {'rbz': 'rbx.glb', 'rwb'"),("GUNS = {'rwb'","GUNS = {'rbz': 'assets_uc_rbx', 'rwb'"),("FULLRES = {'rwb'","FULLRES = {'rbz', 'rwb'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
