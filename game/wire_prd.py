import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_prd\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,t): open(f,'w',encoding='utf8',newline='').write(t)
a=rd(F[0]); L=re.search(r'^  prd: \{[^\r\n]*',a,re.M).group(0); G={'upper':['Suppressor','Barrel','Handguard','Pod','Fore','Bipod','GlowCyan'],'lower':['Housing','Upper','Optic','Bolt','Glow3','OpticGlass','GlassTubes'],'attach':['Frame','Stock','Magazine','Trigger','Glow2']}
N='''  prd: { label: "PRECISION DEFINED — holo-screen plasma marksman", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.9, cls: 'marksman', gcol: 0x9040ff, fcol: 0xa050ff, gcol2: 0xb070ff, gcol3: 0xb888ff, shell: 0x9a70f0, anchor: [-775, -84], lt: [-420, -55], muzzle: [0, 0], sight: [-588, 130], auto: 0, flash: 1.4, mag: 10, rate: 2.5, mech: 'none', parts: { Trigger: 'trigger', Magazine: 'mag' }, carry: { Glow2: 'Magazine' }, groups: { %s }, hide: [] },'''%', '.join("%s: '%s'"%(p,g) for g,P in G.items() for p in P)
a=a.replace(L,N); wr(F[0],a)
for f in F[1:3]:
    t=rd(f)
    if "['prd', 'pdw', 'ptb'" not in t: k="['pdw', 'ptb', 'ptl'"; assert k in t,f; t=t.replace(k,"['prd', 'pdw', 'ptb', 'ptl'")
    if f==F[1]:
        k="if (FPG.pdw) Object.assign(FPG.pdw, { near: 0.03 });"; assert k in t
        if 'FPG.prd)' not in t: t=t.replace(k,k+"\nif (FPG.prd) Object.assign(FPG.prd, { near: 0.03, scope: 0 });")
        t=t.replace("if (g === 'pdw' && /^Glow3/","if ((g === 'pdw' || g === 'prd') && /^Glow3/").replace("g === 'ptl' || g === 'ptb') && o.name === 'OpticGlass'","g === 'ptl' || g === 'ptb' || g === 'prd') && o.name === 'OpticGlass'")
    wr(f,t)
t=rd(F[3]); print('style was',re.findall(r"\bprd: *'\w+'",t)); t=re.sub(r"\bprd: *'\w+', ?",'',t).replace("STYLE = { pdw: 'dot'","STYLE = { prd: 'dot', pdw: 'dot'"); assert "prd: 'dot'" in t; wr(F[3],t)
t=rd(F[4]); t=re.sub(r"(?<=[ ,{])'prd': '[^']*', ?",'',t); t=re.sub(r"(?<=[{ ])'prd', ",'',t)
for x,y in (("GLBN = {'pdw'","GLBN = {'prd': 'prq.glb', 'pdw'"),("GUNS = {'pdw'","GUNS = {'prd': 'assets_uc_prq', 'pdw'"),("FULLRES = {'pdw'","FULLRES = {'prd', 'pdw'")): assert x in t,x; t=t.replace(x,y)
wr(F[4],t); print('ok')
