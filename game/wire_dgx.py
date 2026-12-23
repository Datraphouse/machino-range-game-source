import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','pack_series2.py'): shutil.copy(f,f+'.pre_dgx')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  dog: { label'); j=s.index('\n',i); L=s[i:j]
def sb(p,b):
    global L
    L,n=re.subn(p,b,L); assert n==1,p
sb(r", anchor: \[[^\]]*\]",', rcol: 0x7fe8ff, anchor: [-385, -109]'); sb(r"lt: \[[^\]]*\]",'lt: [-176.5, -68]'); sb(r"sight: \[[^\]]*\]",'sight: [-335, 87.7]')
sb(r"groups: \{[^}]*\}, hide: \[[^\]]*\]","groups: { Brake: 'upper', Shell: 'upper', Trim: 'upper', Core: 'upper', Optic: 'upper', PlasmaRing: 'upper', PlasmaRods: 'upper', OpticGlass: 'upper', Leg: 'lower', Frame: 'lower', Fore: 'lower', Trigger: 'lower', Stock: 'attach', Mag: 'attach' }, hide: []")
s=s[:i]+L+s[j:]; s=s.replace("name === 'atm' ? 0.62","name === 'dog' ? 0.75 : name === 'atm' ? 0.62",1); wr('src/anim.js',s); print(L)
f=rd('src/fp.js'); f=f.replace("NOTUN = new Set(['cyc'","NOTUN = new Set(['dog', 'cyc'",1); assert "['dog', 'cyc'" in f; wr('src/fp.js',f)
o=rd('src/optics3d.js'); assert o.count("['cyc', 'cob', 'bdg', 'bby', 'atm'")==1; print([l[:200] for l in o.split('\n') if re.search(r'\bdog\b',l)][:4]); wr('src/optics3d.js',o.replace("['cyc', 'cob', 'bdg', 'bby', 'atm'","['dog', 'cyc', 'cob', 'bdg', 'bby', 'atm'"))
t=rd('pack_series2.py'); t,k=re.subn(r"'dog': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'cyc'","GLBN = {'dog': 'dgx.glb', 'cyc'"),("GUNS = {'cyc'","GUNS = {'dog': 'assets_uc_dgx', 'cyc'"),("FULLRES = {'cyc'","FULLRES = {'dog', 'cyc'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
