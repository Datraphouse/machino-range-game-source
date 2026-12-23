import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','pack_series2.py'): shutil.copy(f,f+'.pre_lox')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  lot: { label'); j=s.index('\n',i); L=s[i:j]
for a,b in (('anchor: [-371.9, -49.2]','anchor: [-374.9, -90]'),('lt: [-253.5, -64.8]','lt: [-244, -92]'),('sight: [-351.8, 75.4]','sight: [-362.6, 66.5]'),("parts: { Mag: 'mag'","parts: { Magazine: 'mag'"),('gcol: 0x40e0ff,','gcol: 0x40e0ff, rcol: 0x40f0e8,')): assert a in L,a; L=L.replace(a,b)
g="groups: { Barrel: 'upper', Housing: 'upper', Bracket: 'upper', GlowCyan: 'upper', Receiver: 'lower', Optic: 'lower', OpticGlass: 'lower', Trigger: 'lower', Stock: 'attach', Grip: 'attach', Foregrip: 'attach', Magazine: 'attach' }, hide: []"
L,n=re.subn(r"groups: \{[^}]*\}, hide: \[\]",g,L); assert n==1; s=s[:i]+L+s[j:]; wr('src/anim.js',s)
f=rd('src/fp.js'); f=f.replace("NOTUN = new Set(['ltm'","NOTUN = new Set(['lot', 'ltm'",1); assert "['lot', 'ltm'" in f; print(re.findall(r"\blot\b[^,]{0,80},",f)); wr('src/fp.js',f)
o=rd('src/optics3d.js'); assert o.count("['ltm', 'icn', 'dyb'")==1; wr('src/optics3d.js',o.replace("['ltm', 'icn', 'dyb'","['lot', 'ltm', 'icn', 'dyb'")); print([l[:160] for l in o.split('\n') if re.search(r'\blot\b',l)][:4])
t=rd('pack_series2.py'); t,k=re.subn(r"'lot': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'ltm'","GLBN = {'lot': 'lox.glb', 'ltm'"),("GUNS = {'ltm'","GUNS = {'lot': 'assets_uc_lox', 'ltm'"),("FULLRES = {'ltm'","FULLRES = {'lot', 'ltm'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
