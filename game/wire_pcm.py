import re,shutil,os
F=['src/anim.js','src/optics3d.js','pack_series2.py','src/adsfit.json']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_pcm\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,t): open(f,'w',encoding='utf8',newline='').write(t)
a=rd(F[0]); L=re.search(r'^  pcm: \{[^\r\n]*',a,re.M).group(0)
G={'upper':['Barrel','Front','Guard','Ribs','Cover'],'lower':['Receiver','Optic','Badge','Well','GlowCyan','Glow2','Trigger','Mag'],'attach':['Grip','Stock','Butt','OpticGlass']}
g=', '.join(f"{n}: '{k}'" for k,v in G.items() for n in v)
N='''  pcm: { label: "PEACEMAKER — navy SWAT badge assault rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.0, cls: 'ar', gcol: 0x58b8ff, fcol: 0x58b8ff, gcol2: 0xf4f8ff, anchor: [-677, -98], lt: [-330, -47], muzzle: [0, 0], sight: [-624.6, 55.6], auto: 0.09, flash: 0.45, mag: 30, rate: 0.09, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { '''+g+''' }, hide: [] },'''
wr(F[0],a.replace(L,N)); t=rd(F[2])
for x,y in (("GLBN = {'pru'","GLBN = {'pcm': 'pcq.glb', 'pru'"),("GUNS = {'pru'","GUNS = {'pcm': 'assets_uc_pcq', 'pru'"),("FULLRES = {'pru'","FULLRES = {'pcm', 'pru'")): assert x in t,x; t=t.replace(x,y)
wr(F[2],t); o=rd(F[1]); x="|| ['prd', 'pdw'"; assert x in o; wr(F[1],o.replace(x,"|| ['pcm', 'prd', 'pdw'")); print('ok')
