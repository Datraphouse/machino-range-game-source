import re,shutil,os
F=['src/anim.js','src/fp.js','pack_series2.py']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_pru\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,t): open(f,'w',encoding='utf8',newline='').write(t)
a=rd(F[0]); L=re.search(r'^  pru: \{[^\r\n]*',a,re.M).group(0)
N='''  pru: { label: "PROPER USE — Vulcan IV launcher", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.95, cls: 'launcher', gcol: 0xa84cff, fcol: 0xb060ff, gcol2: 0xb060ff, anchor: [-733, -158], lt: [-402, -160], muzzle: [0, 0], sight: [-655, 118.6], auto: 0, flash: 2.8, mag: 1, rate: 0.8, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Muzzle: 'upper', Tube: 'upper', Barrel: 'upper', Cover: 'upper', Rail: 'lower', Sight: 'lower', Struts: 'lower', Keel: 'lower', GlowCyan: 'lower', Trigger: 'lower', Foregrip: 'attach', Box: 'attach', Receiver: 'attach', Spine: 'attach', Grip: 'attach', OpticGlass: 'attach' }, hide: [] },'''
wr(F[0],a.replace(L,N)); t=rd(F[2])
for x,y in (("GLBN = {'phm'","GLBN = {'pru': 'puq.glb', 'phm'"),("GUNS = {'phm'","GUNS = {'pru': 'assets_uc_puq', 'phm'"),("FULLRES = {'phm'","FULLRES = {'pru', 'phm'")): assert x in t,x; t=t.replace(x,y)
wr(F[2],t); print('ok')
