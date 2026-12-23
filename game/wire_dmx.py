import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','pack_series2.py'): shutil.copy(f,f+'.pre_dmx')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  dom: { label'); j=s.index('\n',i); L=s[i:j]
def sb(p,b):
    global L
    L,n=re.subn(p,b,L); assert n==1,p
sb(r", anchor: \[[^\]]*\]",', rcol: 0x7fe8ff, anchor: [-695.7, -149.4]'); sb(r"lt: \[[^\]]*\]",'lt: [-310.4, -65.5]'); sb(r"sight: \[[^\]]*\]",'sight: [-690, 69.5]')
sb(r"groups: \{[^}]*\}, hide: \[[^\]]*\]","groups: { Barrel: 'upper', Block: 'upper', Body: 'upper', Lamp: 'upper', Receiver: 'upper', Optic: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Fore: 'lower', Cells: 'lower', Frame: 'lower', Trigger: 'lower', GlassTubesCell: 'lower', Stock: 'attach', Mag: 'attach' }, hide: []")
s=s[:i]+L+s[j:]; wr('src/anim.js',s); print(L)
f=rd('src/fp.js'); f=f.replace("NOTUN = new Set(['dog', 'cyc'","NOTUN = new Set(['dom', 'dog', 'cyc'",1); assert "['dom', 'dog', 'cyc'" in f; wr('src/fp.js',f)
o=rd('src/optics3d.js'); assert o.count("['dog', 'cyc', 'cob', 'bdg', 'bby', 'atm'")==1; print([l[:200] for l in o.split('\n') if re.search(r'\bdom\b',l)][:4]); wr('src/optics3d.js',o.replace("['dog', 'cyc', 'cob', 'bdg', 'bby', 'atm'","['dom', 'dog', 'cyc', 'cob', 'bdg', 'bby', 'atm'"))
t=rd('pack_series2.py'); t,k=re.subn(r"'dom': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'dog'","GLBN = {'dom': 'dmx.glb', 'dog'"),("GUNS = {'dog'","GUNS = {'dom': 'assets_uc_dmx', 'dog'"),("FULLRES = {'dog'","FULLRES = {'dom', 'dog'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
