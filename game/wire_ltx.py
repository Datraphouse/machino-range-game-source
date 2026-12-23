import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','pack_series2.py'): shutil.copy(f,f+'.pre_ltx')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  ltm: { label'); j=s.index('\n',i); L=s[i:j]
for a,b in (('anchor: [-412.5, -99.2]','anchor: [-391.5, -112]'),('lt: [-312.1, -77.4]','lt: [-268, -98]'),('sight: [-383.7, 73.1]','sight: [-346.4, 86.0]')): assert a in L,a; L=L.replace(a,b)
g="groups: { Barrel: 'upper', Cell: 'upper', Hood: 'upper', Optic: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Frame: 'lower', Foregrip: 'lower', Trigger: 'lower', Receiver: 'attach', Tube: 'attach', Grip: 'attach', Stock: 'attach' }, hide: []"
L,n=re.subn(r"groups: \{[^}]*\}, hide: \[\]",g,L); assert n==1; s=s[:i]+L+s[j:]; wr('src/anim.js',s)
f=rd('src/fp.js'); assert "NOTUN = new Set(['icn'" in f; f=f.replace("NOTUN = new Set(['icn'","NOTUN = new Set(['ltm', 'icn'",1); print('MYTHR',re.findall(r"\bltm: \[\[.*?\]\],",f)); print(re.findall(r"\bltm\b[^,]{0,80},",f)); wr('src/fp.js',f)
o=rd('src/optics3d.js'); assert o.count("['icn', 'dyb', 'pat'")==1; print([l[:200] for l in o.split('\n') if 'ltm' in l][:3]); wr('src/optics3d.js',o.replace("['icn', 'dyb', 'pat'","['ltm', 'icn', 'dyb', 'pat'"))
t=rd('pack_series2.py'); t,k=re.subn(r"'ltm': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'icn'","GLBN = {'ltm': 'ltx.glb', 'icn'"),("GUNS = {'icn'","GUNS = {'ltm': 'assets_uc_ltx', 'icn'"),("FULLRES = {'icn'","FULLRES = {'ltm', 'icn'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
