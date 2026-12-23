import re,shutil
for f in ('src/anim.js','src/fp.js','src/optics3d.js','pack_series2.py'): shutil.copy(f,f+'.pre_anx')
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,s): open(f,'w',encoding='utf8',newline='').write(s)
s=rd('src/anim.js'); i=s.index('  anr: { label'); j=s.index('\n',i); L=s[i:j]
for a,b in (('anchor: [-775.8, -110.0]','anchor: [-767.5, -112]'),('lt: [-405.1, -77.0]','lt: [-335, -92]'),('sight: [-719.0, 95.1]','sight: [-687, 117.2]'),("parts: { Mag: 'mag'","parts: { Magazine: 'mag'"),('gcol: 0x40e0ff,','gcol: 0x40e0ff, rcol: 0x40f0e8,')): assert a in L,a; L=L.replace(a,b)
g="groups: { Barrel: 'upper', Body: 'upper', Shell: 'upper', Rear: 'upper', GlowCyan: 'upper', Foregrip: 'lower', Wing: 'lower', Well: 'lower', Trigger: 'lower', Optic: 'lower', OpticGlass: 'lower', Stock: 'attach', Frame: 'attach', Grip: 'attach', Magazine: 'attach' }, hide: []"
L,n=re.subn(r"groups: \{[^}]*\}, hide: \[\]",g,L); assert n==1; s=s[:i]+L+s[j:]; wr('src/anim.js',s)
f=rd('src/fp.js'); f=f.replace("NOTUN = new Set(['lot'","NOTUN = new Set(['anr', 'lot'",1); assert "['anr', 'lot'" in f; print(re.findall(r"\banr\b[^,]{0,80},",f)); wr('src/fp.js',f)
o=rd('src/optics3d.js'); assert o.count("['lot', 'ltm', 'icn'")==1; wr('src/optics3d.js',o.replace("['lot', 'ltm', 'icn'","['anr', 'lot', 'ltm', 'icn'")); print([l[:160] for l in o.split('\n') if re.search(r'\banr\b',l)][:4])
t=rd('pack_series2.py'); t,k=re.subn(r"'anr': ?'[^']*',? ?",'',t); print('removed',k)
for a,b in (("GLBN = {'lot'","GLBN = {'anr': 'anx.glb', 'lot'"),("GUNS = {'lot'","GUNS = {'anr': 'assets_uc_anx', 'lot'"),("FULLRES = {'lot'","FULLRES = {'anr', 'lot'")): assert a in t,a; t=t.replace(a,b,1)
wr('pack_series2.py',t)
