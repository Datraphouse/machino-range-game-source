import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','pack_series2.py'): shutil.copy(f,f+'.pre_tmx')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  tmk: { label'); j=s.index('\n',i); L=s[i:j]
def sb(p,b):
    global L
    L,n=re.subn(p,b,L); assert n==1,p
sb(r", anchor: \[[^\]]*\]",', rcol: 0x58fff0, anchor: [-585.0, -125.3]'); sb(r"lt: \[[^\]]*\]",'lt: [-239.5, -108.0]'); sb(r"sight: \[[^\]]*\]",'sight: [-529.0, 96.0]')
sb(r"parts: \{[^}]*\}","parts: { Mag: 'mag', Trigger: 'trigger' }")
sb(r"groups: \{[^}]*\}(, hide: \[[^\]]*\])?","groups: { Barrel: 'upper', Hood: 'upper', Guard: 'upper', Optic: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Frame: 'lower', Mag: 'lower', Trigger: 'lower', Under: 'lower', Receiver: 'attach', Side: 'attach', Stock: 'attach', Bipod: 'attach' }, hide: []")
wr('src/anim.js',s[:i]+L+s[j:])
for f,a,b in (('src/fp.js',"NOTUN = new Set(['shi'","NOTUN = new Set(['tmk', 'shi'"),('src/fp.js',"shi: [-0.02, 0.08, -0.24] }","shi: [-0.02, 0.08, -0.24], tmk: [-0.02, 0.08, -0.22] }"),('src/optics3d.js',"['shi', 'rbz', 'rwb', 'pnk'","['tmk', 'shi', 'rbz', 'rwb', 'pnk'")):
    t=rd(f); assert t.count(a)==1,a; wr(f,t.replace(a,b))
t=rd('pack_series2.py'); t,k=re.subn(r"'tmk': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'shi'","GLBN = {'tmk': 'tmx.glb', 'shi'"),("GUNS = {'shi'","GUNS = {'tmk': 'assets_uc_tmx', 'shi'"),("FULLRES = {'shi'","FULLRES = {'tmk', 'shi'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
