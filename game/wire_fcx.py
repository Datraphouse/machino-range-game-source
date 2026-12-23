import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','pack_series2.py'): shutil.copy(f,f+'.pre_fcx')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  fal: { label'); j=s.index('\n',i); L=s[i:j]
def sb(p,b):
    global L
    L,n=re.subn(p,b,L); assert n==1,p
sb(r", anchor: \[[^\]]*\]",', rcol: 0x7fe8ff, anchor: [-1126.9, -134.1]'); sb(r"lt: \[[^\]]*\]",'lt: [-725.5, -62.9]'); sb(r"sight: \[[^\]]*\]",'sight: [-1083, 100]')
sb(r"groups: \{[^}]*\}, hide: \[[^\]]*\]","groups: { Brake: 'upper', Hand: 'upper', Side: 'upper', Scope: 'upper', GlowCyan: 'upper', OpticFrostHolo: 'upper', OpticGlass: 'upper', PlasmaPanel: 'upper', Receiver: 'lower', Fore: 'lower', Frame: 'lower', Trigger: 'lower', Tube: 'lower', Stock: 'attach', Mag: 'attach', Bipod: 'attach' }, hide: []")
s=s[:i]+L+s[j:]; wr('src/anim.js',s); print(L)
f=rd('src/fp.js'); f=f.replace("NOTUN = new Set(['dom'","NOTUN = new Set(['fal', 'dom'",1); assert "['fal', 'dom'" in f; wr('src/fp.js',f)
o=rd('src/optics3d.js'); assert o.count("['dom', 'dog', 'cyc', 'cob'")==1; o=o.replace("'dlt', 'fal', 'gsx'","'dlt', 'gsx'"); print([l[:200] for l in o.split('\n') if re.search(r'\bfal\b',l)][:4]); wr('src/optics3d.js',o.replace("['dom', 'dog', 'cyc', 'cob'","['fal', 'dom', 'dog', 'cyc', 'cob'"))
t=rd('pack_series2.py'); t,k=re.subn(r"'fal': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'dom'","GLBN = {'fal': 'fcx.glb', 'dom'"),("GUNS = {'dom'","GUNS = {'fal': 'assets_uc_fcx', 'dom'"),("FULLRES = {'dom'","FULLRES = {'fal', 'dom'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
