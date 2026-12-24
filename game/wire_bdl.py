import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py']
for f in F:
    if not os.path.exists(f+'.pre_bdl') : shutil.copy(f,re.sub(r'(\.\w+)$',r'.pre_bdl\1',f))
a=open('src/anim.js',encoding='utf8').read()
L=re.search(r'^  bdl: \{.*$',a,re.M).group(0)
N='''  bdl: { label: "BOOMDILE — croc-jaw scrap rocket launcher", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'launcher', gcol: 0xff7a20, fcol: 0xff7a20, gcol2: 0x7aff50, env: 0.75, magAx: [0, 0, -1], magH: 0.117, anchor: [-746, -128], lt: [-262, -150], muzzle: [0, 0], sight: [-636, 146], auto: 0, flash: 2.6, mag: 1, rate: 1.0, mech: 'none', parts: { Trigger: 'trigger', Drum: 'mag' }, groups: { Muzzle: 'upper', Body: 'upper', Shroud: 'upper', GlowCyan: 'upper', GlowAlt: 'upper', Rope: 'lower', Straps: 'lower', Tags: 'lower', Caps: 'lower', Forend: 'lower', Grip: 'lower', Trigger: 'lower', Drum: 'attach', Rear: 'attach', Stock: 'attach', Sight: 'attach', OpticGlass: 'attach' }, hide: [] },'''
a=a.replace(L,N); open('src/anim.js','w',encoding='utf8',newline='').write(a)
for f in F[1:3]+[F[4]]:
    t=open(f,encoding='utf8').read(); 
    if f.endswith('.py'):
        for x,y in (("GLBN = {'bls'","GLBN = {'bdl': 'bdi.glb', 'bls'"),("GUNS = {'bls'","GUNS = {'bdl': 'assets_uc_bdi', 'bls'"),("FULLRES = {'bls'","FULLRES = {'bdl', 'bls'")): assert x in t; t=re.sub(r"(?<=[ ,{])'bdl': '[^']*', ?",'',t); t=t.replace(x,y)
    else: assert "['bls', 'bkc'" in t; t=t.replace("['bls', 'bkc'","['bdl', 'bls', 'bkc'")
    open(f,'w',encoding='utf8',newline='').write(t)
