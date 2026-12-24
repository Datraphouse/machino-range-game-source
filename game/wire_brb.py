import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_brb\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
a=open('src/anim.js',encoding='utf8',newline='').read()
L=re.search(r'^  brb: \{[^\r\n]*',a,re.M).group(0)
N='''  brb: { label: "BREACHER BLASTER — violet-core engraved pump shotgun", base: 'shotgun', bd: 1, leg: 1, lfx: 1, cls: 'pump', gcol: 0xa030ff, fcol: 0xb050ff, gcol2: 0xd890ff, anchor: [-640, -100], lt: [-250, -62], muzzle: [0, 0], sight: [-613, 33], auto: 0, flash: 2.6, mag: 8, rate: 1.0, mech: 'pump', pumpT: 0.036, parts: { Trigger: 'trigger', Pump: 'pump' }, groups: { Muzzle: 'upper', Shroud: 'upper', Body: 'upper', GlowCyan: 'upper', Receiver: 'lower', Grip: 'lower', Trigger: 'lower', Pump: 'lower', MagTube: 'attach', Stock: 'attach', GlassTubes: 'attach' }, hide: [] },'''
a=a.replace(L,N); open('src/anim.js','w',encoding='utf8',newline='').write(a)
for f in F[1:3]+[F[4]]:
    t=open(f,encoding='utf8',newline='').read()
    if f.endswith('.py'):
        t=re.sub(r"(?<=[ ,{])'brb': '[^']*', ?",'',t)
        for x,y in (("GLBN = {'bdl'","GLBN = {'brb': 'brx.glb', 'bdl'"),("GUNS = {'bdl'","GUNS = {'brb': 'assets_uc_brx', 'bdl'"),("FULLRES = {'bdl'","FULLRES = {'brb', 'bdl'")): assert x in t,x; t=t.replace(x,y)
    else: assert "['bdl', 'bls'" in t; t=t.replace("['bdl', 'bls'","['brb', 'bdl', 'bls'")
    open(f,'w',encoding='utf8',newline='').write(t)
t=open('src/sights.js',encoding='utf8',newline='').read(); print('brb' in t)
if not re.search(r"STYLE = \{[^}]*\bbrb:",t): t=t.replace("STYLE = { bdl: 'irons'","STYLE = { brb: 'irons', bdl: 'irons'")
open('src/sights.js','w',encoding='utf8',newline='').write(t)
