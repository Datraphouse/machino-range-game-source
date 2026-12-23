import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','pack_series2.py'): shutil.copy(f,f+'.pre_cax')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  cob: { label'); j=s.index('\n',i); L=s[i:j]
def sb(p,b):
    global L
    L,n=re.subn(p,b,L); assert n==1,p
sb(r"anchor: \[[^\]]*\]",'anchor: [-664, -138]'); sb(r"\blt: \[[^\]]*\]",'lt: [-235, -64]'); sb(r"sight: \[[^\]]*\]",'sight: [-527.4, 62.6]'); sb(r"gcol: 0x40e0ff,",'gcol: 0x40e0ff, rcol: 0x50f0ff,')
sb(r"groups: \{[^}]*\}, hide: \[[^\]]*\]","groups: { Barrel: 'upper', Shroud: 'upper', Optic: 'upper', OpticGlass: 'upper', Receiver: 'lower', GlowCyan: 'lower', Trigger: 'lower', Grip: 'lower', Tube: 'attach', Pump: 'attach', Stock: 'attach', Butt: 'attach' }, hide: []")
s=s[:i]+L+s[j:]; wr('src/anim.js',s); print(L)
f=rd('src/fp.js'); f=f.replace("NOTUN = new Set(['bdg'","NOTUN = new Set(['cob', 'bdg'",1); assert "['cob', 'bdg'" in f; wr('src/fp.js',f)
o=rd('src/optics3d.js'); assert o.count("['bdg', 'bby', 'atm', 'anr', 'lot'")==1; print([l[:200] for l in o.split('\n') if re.search(r'\bcob\b',l)][:4]); wr('src/optics3d.js',o.replace("['bdg', 'bby', 'atm', 'anr', 'lot'","['cob', 'bdg', 'bby', 'atm', 'anr', 'lot'"))
t=rd('pack_series2.py'); t,k=re.subn(r"'cob': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'bdg'","GLBN = {'cob': 'cax.glb', 'bdg'"),("GUNS = {'bdg'","GUNS = {'cob': 'assets_uc_cax', 'bdg'"),("FULLRES = {'bdg'","FULLRES = {'cob', 'bdg'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
