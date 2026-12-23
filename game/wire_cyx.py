import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','pack_series2.py'): shutil.copy(f,f+'.pre_cyx')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  cyc: { label'); j=s.index('\n',i); L=s[i:j]
def sb(p,b):
    global L
    L,n=re.subn(p,b,L); assert n==1,p
sb(r'CYCLONE — top-break revolver','CYCLONE — heavy revolver'); sb(r"anchor: \[[^\]]*\]",'anchor: [-389.5, -87.2]'); sb(r"ltf: \[[^\]]*\]",'ltf: [-0.0004, 0.2350, -0.0800]'); sb(r"sight: \[[^\]]*\]",'sight: [-247.4, 57.7], rcol: 0xff4a30'); sb(r"muzzle: \[[^\]]*\]",'muzzle: [-2, 0]')
sb(r"groups: \{[^}]*\}, hide: \[[^\]]*\]","groups: { Shroud: 'upper', Cover: 'upper', Optic: 'upper', OpticGlass: 'upper', Frame: 'lower', Cylinder: 'lower', Trigger: 'lower', Hammer: 'lower', Guard: 'lower', Tube: 'attach', Gear: 'attach', Grip: 'attach' }, hide: []")
s=s[:i]+L+s[j:]; wr('src/anim.js',s); print(L)
f=rd('src/fp.js'); f=f.replace("NOTUN = new Set(['cob'","NOTUN = new Set(['cyc', 'cob'",1); assert "['cyc', 'cob'" in f; wr('src/fp.js',f)
o=rd('src/optics3d.js'); assert o.count("['cob', 'bdg', 'bby', 'atm'")==1; print([l[:200] for l in o.split('\n') if re.search(r'\bcyc\b',l)][:4]); wr('src/optics3d.js',o.replace("['cob', 'bdg', 'bby', 'atm'","['cyc', 'cob', 'bdg', 'bby', 'atm'"))
t=rd('pack_series2.py'); t,k=re.subn(r"'cyc': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'cob'","GLBN = {'cyc': 'cyx.glb', 'cob'"),("GUNS = {'cob'","GUNS = {'cyc': 'assets_uc_cyx', 'cob'"),("FULLRES = {'cob'","FULLRES = {'cyc', 'cob'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
