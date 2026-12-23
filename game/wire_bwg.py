import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','pack_series2.py'): shutil.copy(f,f+'.pre_bwg')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  bdg: { label'); j=s.index('\n',i); L=s[i:j]
def sb(p,b):
    global L
    L,n=re.subn(p,b,L); assert n==1,p
sb(r"anchor: \[[^\]]*\]",'anchor: [-701, -152]'); sb(r"\blt: \[[^\]]*\]",'lt: [-538, -112]'); sb(r"sight: \[[^\]]*\]",'sight: [-567.6, 95]'); sb(r"parts: \{ Mag: 'mag'","magAx: [1, 0, 0], magW: 0.07, carry: { GlowDrum: 'Magazine' }, parts: { Magazine: 'mag'"); sb(r"gcol: 0x40e0ff,",'gcol: 0x40e0ff, rcol: 0x50f0ff,')
sb(r"groups: \{[^}]*\}, hide: \[[^\]]*\]","groups: { Barrel: 'upper', Cables: 'upper', Housing: 'upper', Optic: 'upper', OpticGlass: 'upper', GlowCyan: 'upper', GlowDrum: 'upper', Magazine: 'lower', Body: 'lower', Foregrip: 'lower', Trigger: 'lower', Grip: 'attach', Stock: 'attach', Butt: 'attach' }, hide: []")
s=s[:i]+L+s[j:]; wr('src/anim.js',s); print(L)
f=rd('src/fp.js'); f=f.replace("NOTUN = new Set(['bby'","NOTUN = new Set(['bdg', 'bby'",1); assert "['bdg', 'bby'" in f; wr('src/fp.js',f)
o=rd('src/optics3d.js'); assert o.count("['bby', 'atm', 'anr', 'lot'")==1; print([l[:200] for l in o.split('\n') if re.search(r'\bbdg\b',l)][:4]); wr('src/optics3d.js',o.replace("['bby', 'atm', 'anr', 'lot'","['bdg', 'bby', 'atm', 'anr', 'lot'"))
t=rd('pack_series2.py'); t,k=re.subn(r"'bdg': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'bby'","GLBN = {'bdg': 'bwg.glb', 'bby'"),("GUNS = {'bby'","GUNS = {'bdg': 'assets_uc_bwg', 'bby'"),("FULLRES = {'bby'","FULLRES = {'bdg', 'bby'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
