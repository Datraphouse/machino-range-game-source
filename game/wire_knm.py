import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py','src/rls_parts.js']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_knm\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
a=open(F[0],encoding='utf8',newline='').read(); L=re.search(r'^  knm: \{[^\r\n]*',a,re.M).group(0)
N='''  knm: { label: "KNIGHTMARE — Thunderhawk turbine rocket launcher", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.0, cls: 'launcher', gcol: 0x40e8ff, fcol: 0x40e8ff, gcol2: 0x7fd8ff, anchor: [-366, -137], lt: [-86, -182], muzzle: [0, 0], sight: [-320, 56], auto: 0, flash: 1.0, mag: 4, rate: 0.9, mech: 'none', parts: { Trigger: 'trigger', Magazine: 'mag' }, groups: { Shell: 'upper', Barrel: 'upper', Rails: 'upper', Bracket: 'upper', Sight: 'upper', Mech: 'upper', GlowCyan: 'upper', Glow2: 'upper', Lower: 'lower', Magazine: 'lower', Trigger: 'lower', Grip: 'lower', Stock: 'lower', Neck: 'attach', Body: 'attach', Turbine: 'attach' }, hide: [] },'''
a=a.replace(L,N); open(F[0],'w',encoding='utf8',newline='').write(a); print('tier',re.findall(r"\bknm: *'?\w+'?",a)[:6])
for f in F[1:3]+[F[4]]:
    t=open(f,encoding='utf8',newline='').read()
    if f.endswith('.py'):
        t=re.sub(r"(?<=[ ,{])'knm': '[^']*', ?",'',t)
        for x,y in (("GLBN = {'kgp'","GLBN = {'knm': 'knq.glb', 'kgp'"),("GUNS = {'kgp'","GUNS = {'knm': 'assets_uc_knq', 'kgp'"),("FULLRES = {'kgp'","FULLRES = {'knm', 'kgp'")): assert x in t,x; t=t.replace(x,y)
    else: k="['kgp', 'jsm', 'jkg'"; assert k in t,f; t=t.replace(k,"['knm', 'kgp', 'jsm', 'jkg'")
    if f=='src/fp.js':
        print('FPG',re.findall(r"[^\n]*FPG\.knm[^\n]*",t)[:3]); k="if (FPG.kgp) Object.assign(FPG.kgp"; assert k in t
        if 'FPG.knm)' not in t: t=t.replace(k,"if (FPG.knm) Object.assign(FPG.knm, { near: 0.03 });\n"+k,1)
    open(f,'w',encoding='utf8',newline='').write(t)
t=open(F[3],encoding='utf8',newline='').read(); k="knm: { shape: 'round', frame: '#2a2c34', trim: '#8a8c98', glow: '#ff3a3a'"; assert k in t; t=t.replace(k,"knm: { shape: 'round', frame: '#3a3830', trim: '#8a9694', glow: '#40d8ff'"); open(F[3],'w',encoding='utf8',newline='').write(t)
t=open(F[5],encoding='utf8',newline='').read(); k="const sk = RLS[g]; if (!sk || box.isEmpty()) return null;"; assert k in t; t=t.replace(k,"const sk = RLS[g]; if (!sk || g === 'knm' || box.isEmpty()) return null;  // knm carries its own side display"); open(F[5],'w',encoding='utf8',newline='').write(t)
