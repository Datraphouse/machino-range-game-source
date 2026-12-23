import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','pack_series2.py'): shutil.copy(f,f+'.pre_bbx')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  bby: { label'); j=s.index('\n',i); L=s[i:j]
def sb(p,b):
    global L
    L,n=re.subn(p,b,L); assert n==1,p
sb(r"anchor: \[[^\]]*\]",'anchor: [-597, -153]'); sb(r"\blt: \[[^\]]*\]",'lt: [-175, -127]'); sb(r"sight: \[[^\]]*\]",'sight: [-446, 114.3]'); sb(r"parts: \{ Mag: 'mag'","magAx: [1, 0, 0], magW: 0.1, carry: { OpticGlassDrum: 'Magazine' }, parts: { Magazine: 'mag'"); sb(r"gcol: 0x40e0ff,",'gcol: 0x40e0ff, gcol2: 0x2f86ff, rcol: 0x40f0e8,')
sb(r"groups: \{[^}]*\}, hide: \[[^\]]*\]","groups: { Barrel: 'upper', Ridge: 'upper', Optic: 'upper', OpticGlass: 'upper', OpticGlassDrum: 'upper', GlowCyan: 'upper', GlowBlue: 'upper', Module: 'lower', Console: 'lower', Magazine: 'lower', Frame: 'lower', Trigger: 'lower', Stock: 'attach', Top: 'attach', Butt: 'attach' }, hide: []")
s=s[:i]+L+s[j:]; wr('src/anim.js',s); print(L)
f=rd('src/fp.js'); f=f.replace("NOTUN = new Set(['atm'","NOTUN = new Set(['bby', 'atm'",1); assert "['bby', 'atm'" in f; print(re.findall(r"\bbby\b[^,]{0,80},",f)); wr('src/fp.js',f)
o=rd('src/optics3d.js'); assert o.count("['atm', 'anr', 'lot'")==1; print([l[:200] for l in o.split('\n') if re.search(r'\bbby\b',l)][:4]); wr('src/optics3d.js',o.replace("['atm', 'anr', 'lot'","['bby', 'atm', 'anr', 'lot'"))
t=rd('pack_series2.py'); t,k=re.subn(r"'bby': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'atm'","GLBN = {'bby': 'bbx.glb', 'atm'"),("GUNS = {'atm'","GUNS = {'bby': 'assets_uc_bbx', 'atm'"),("FULLRES = {'atm'","FULLRES = {'bby', 'atm'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
