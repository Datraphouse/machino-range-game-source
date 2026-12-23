import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','pack_series2.py'): shutil.copy(f,f+'.pre_fgx')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  fng: { label'); j=s.index('\n',i); L=s[i:j]
def sb(p,b):
    global L
    L,n=re.subn(p,b,L); assert n==1,p
sb(r", anchor: \[[^\]]*\]",', rcol: 0x7fe8ff, anchor: [-802.0, -130.0]'); sb(r"lt: \[[^\]]*\]",'lt: [-537.8, -47.8]'); sb(r"sight: \[[^\]]*\]",'sight: [-840, 104]')
sb(r"groups: \{[^}]*\}, hide: \[[^\]]*\]","groups: { Barrel: 'upper', Gas: 'upper', Shell: 'upper', Laser: 'upper', Rear: 'upper', Sight: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Core: 'lower', Action: 'lower', Lower: 'lower', Frame: 'lower', Trigger: 'lower', Stock: 'attach', Mag: 'attach', Bipod: 'attach' }, hide: []")
s=s[:i]+L+s[j:]; wr('src/anim.js',s); print(L)
f=rd('src/fp.js'); f=f.replace("NOTUN = new Set(['fal'","NOTUN = new Set(['fng', 'fal'",1); assert "['fng', 'fal'" in f; wr('src/fp.js',f)
o=rd('src/optics3d.js'); assert o.count("['fal', 'dom', 'dog', 'cyc', 'cob'")==1; o=o.replace("['fal', 'dom', 'dog', 'cyc', 'cob'","['fng', 'fal', 'dom', 'dog', 'cyc', 'cob'"); print([l[:200] for l in o.split('\n') if re.search(r'\bfng\b',l)][:4]); wr('src/optics3d.js',o)
t=rd('pack_series2.py'); t,k=re.subn(r"'fng': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'fal'","GLBN = {'fng': 'fgx.glb', 'fal'"),("GUNS = {'fal'","GUNS = {'fng': 'assets_uc_fgx', 'fal'"),("FULLRES = {'fal'","FULLRES = {'fng', 'fal'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
