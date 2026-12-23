import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','pack_series2.py'): shutil.copy(f,f+'.pre_aga')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  atm: { label'); j=s.index('\n',i); L=s[i:j]
def sb(p,b):
    global L
    L,n=re.subn(p,b,L); assert n==1,p
sb(r"anchor: \[[^\]]*\]",'anchor: [-706, -131]'); sb(r"\blt: \[[^\]]*\]",'lt: [-300, -80]'); sb(r"sight: \[[^\]]*\]",'sight: [-473, 122.1]'); sb(r"parts: \{ Mag: 'mag'","parts: { Magazine: 'mag'"); sb(r"gcol: 0x40e0ff,",'gcol: 0x40e0ff, rcol: 0x40f0e8,')
sb(r"groups: \{[^}]*\}, hide: \[[^\]]*\]","groups: { Barrel: 'upper', Hub: 'upper', Rods: 'upper', Shell: 'upper', GlowCyan: 'upper', Optic: 'upper', OpticGlass: 'upper', Receiver: 'lower', Plumbing: 'lower', PlasmaPipes: 'lower', PlasmaOrbs: 'lower', Truss: 'lower', Trigger: 'lower', Magazine: 'lower', Stock: 'attach', Can: 'attach', Butt: 'attach', Grip: 'attach' }, hide: []")
s=s[:i]+L+s[j:]; wr('src/anim.js',s); print(L)
f=rd('src/fp.js'); f=f.replace("NOTUN = new Set(['anr', 'lot'","NOTUN = new Set(['atm', 'anr', 'lot'",1); assert "['atm', 'anr'" in f; print(re.findall(r"\batm\b[^,]{0,80},",f)); wr('src/fp.js',f)
o=rd('src/optics3d.js'); assert o.count("['anr', 'lot', 'ltm', 'icn'")==1; wr('src/optics3d.js',o.replace("['anr', 'lot', 'ltm', 'icn'","['atm', 'anr', 'lot', 'ltm', 'icn'")); print([l[:160] for l in o.split('\n') if re.search(r'\batm\b',l)][:4])
t=rd('pack_series2.py'); t,k=re.subn(r"'atm': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'anr'","GLBN = {'atm': 'aga.glb', 'anr'"),("GUNS = {'anr'","GUNS = {'atm': 'assets_uc_aga', 'anr'"),("FULLRES = {'anr'","FULLRES = {'atm', 'anr'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
