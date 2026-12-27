import re,shutil,os
F=['src/anim.js','src/optics3d.js','pack_series2.py','src/adsfit.json','src/fp.js','src/sights.js']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_pkh\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,t): open(f,'w',encoding='utf8',newline='').write(t)
def sub(f,*R):
    t=rd(f)
    for x,y in R: assert x in t,(f,x); t=t.replace(x,y,1)
    wr(f,t)
a=rd(F[0]); L=re.search(r'^  pkh: \{[^\r\n]*',a,re.M).group(0)
G={'upper':['Barrel','Plate','Housing'],'lower':['Cradle','Optic','Frame','Loop','GlowCyan','Glow2','Glow3'],'attach':['Mag','Grip','Foot','Trigger','OpticGlass']}
g=', '.join(f"{n}: '{k}'" for k,v in G.items() for n in v)
N='''  pkh: { label: "PACKIN HEAT — navy filigree canister energy pistol", base: 'pistol', bd: 1, leg: 1, lfx: 1, env: 1.0, cls: 'carbine', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0xff4038, fcol: 0x2ae0d8, gcol2: 0xe4eeff, gcol3: 0xffdc90, anchor: [-270, -76], muzzle: [0, 0], sight: [-273.0, 30.8], auto: 0, flash: 0.45, mag: 14, rate: 0.2, mech: 'none', magAx: [1, 0, 0], magW: 0.07, parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { '''+g+''' }, hide: [] },'''
wr(F[0],a.replace(L,N))
sub(F[2],("GLBN = {","GLBN = {'pkh': 'pkq.glb', "),("GUNS = {","GUNS = {'pkh': 'assets_uc_pkq', "),("FULLRES = {","FULLRES = {'pkh', "))
sub(F[1],("|| ['pcm', 'prd'","|| ['pkh', 'pcm', 'prd'"))
sub(F[4],("g === 'pcm' || g === 'prd')","g === 'pcm' || g === 'pkh' || g === 'prd')"),("if (FPG.pcm) Object","if (FPG.pkh) Object.assign(FPG.pkh, { near: 0.03, clean: 1 });   // Packin Heat: open reflex, nothing behind the glass but the canister\nif (FPG.pcm) Object"))
sub(F[5],("const STYLE = { pcm: 'own'","const STYLE = { pkh: 'own', pcm: 'own'"))
print('ok')
