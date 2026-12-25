import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py','src/gunfx.js']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_lbs\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,t): open(f,'w',encoding='utf8',newline='').write(t)
a=rd(F[0]); L=re.search(r'^  lbs: \{[^\r\n]*',a,re.M).group(0)
N='''  lbs: { label: "LIL BESSIE — Old Gatler belt-fed heavy MG", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.0, cls: 'lmg', gcol: 0x30e0c0, fcol: 0xff7a2a, gcol2: 0x0c6a5c, anchor: [-890, -80], lt: [-487, -102], muzzle: [0, 0], sight: [-803, 104], auto: 0.075, flash: 0.55, mag: 100, rate: 0.075, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' },
    belt: { pitch: 27.8, stub: 285, at: [54, 28], magc: [0, -150, -47], path: [[-2, 27, 0], [26, 27.5, 0], [54, 28, 0], [193, 30.5, 0], [212, 25, 2], [224, 10, 5], [222, -10, 9], [207, -25, 13], [182, -34, 17], [157, -42, 20], [137, -57, 20], [128, -80, 20], [126, -112, 20]] },
    groups: { Barrel: 'upper', Body: 'upper', Flag: 'upper', Clamps: 'upper', Under: 'upper', Forend: 'upper', GlowCyan: 'upper', Glow2: 'upper', OpticGlass: 'upper', Receiver: 'lower', Rear: 'lower', Trigger: 'lower', Grip: 'lower', Stock: 'lower', Belt: 'lower', Sight: 'lower', Rope: 'attach', Mag: 'attach' }, hide: [] },'''
a=a.replace(L,N)
def sub(x,y,n=1):
    global a; assert x in a,x[:60]; a=a.replace(x,y,n)
if "belt.js" not in a:
    sub("import { unpackGLB } from './mq.js';","import { unpackGLB } from './mq.js';\nimport { beltInit, beltTick } from './belt.js';")
    sub("    gunRoots[name] = { root, parts: moving };","    if (cfg.belt) beltInit(name, cfg.belt, root, man.getObjectByName('SOCKET_' + name + '_Mag'));\n    gunRoots[name] = { root, parts: moving };")
    sub("  stepGrenades(dt);\n","  { const g = S.gun, c = GUNS[g]; if (c && c.belt) beltTick(g, dt, S.ammo[g], c.mag, S.busy && S.reloadKind === g && S.time - S.reloadT < S.reloadDur ? (S.time - S.reloadT) : -1, RSTY.lmg, S.airborne ? 0 : Math.hypot(S.vel.x, S.vel.z), [bones[g + '_mag'], fp && fp.vb[g + '_mag']]); }   // visible ammo belts\n  stepGrenades(dt);\n")
    sub("onBounce: (n, v) => { if (n <= 2","onBounce: (n, v) => { if (n <= 2") 
    sub("kind === 'pistol' ? 1.15 : 1); } }); return; }","kind === 'pistol' ? 1.15 : 1); } }); if (GUNS[g].belt) GFX.shell(scene, p.clone().addScaledVector(up, -0.03), S.fp ? right : new THREE.Vector3(-1, 0, 0).applyQuaternion(man.quaternion), up, back, 'link', { pow: S.fp ? 0.5 : 0.7, life: 3 }); return; }   // belt guns also drop the empty link")
wr(F[0],a); print('tier',re.findall(r"\blbs: *'\w+'",a))
for f in F[1:3]:
    t=rd(f); k="['lkc', 'lbt', 'krk'"; assert k in t; t=t.replace(k,"['lbs', 'lkc', 'lbt', 'krk'")
    if f==F[1]: k="if (FPG.lkc) Object"; assert k in t; t=t.replace(k,"if (FPG.lbs) Object.assign(FPG.lbs, { near: 0.03 });\n"+k,1); t=t.replace("lbs: ['rifle', 'ar', 0]","lbs: ['rifle', 'lmg', 0]")
    else: t=t.replace("'lbs', 'ltl', 'mse'","'ltl', 'mse'")
    wr(f,t)
t=rd(F[3]); t=t.replace("STYLE = { lkc: 'irons'","STYLE = { lbs: 'irons', lkc: 'irons'",1); assert "lbs: 'irons'" in t; wr(F[3],t)
t=rd(F[4]); t=re.sub(r"(?<=[ ,{])'lbs': '[^']*', ?",'',t)
for x,y in (("GLBN = {'lkc'","GLBN = {'lbs': 'lsq.glb', 'lkc'"),("GUNS = {'lkc'","GUNS = {'lbs': 'assets_uc_lsq', 'lkc'"),("FULLRES = {'lkc'","FULLRES = {'lbs', 'lkc'")): assert x in t,x; t=t.replace(x,y)
wr(F[4],t)
t=rd(F[5])
if 'link:' not in t:
    t=t.replace("const CASE = {","const CASE = {\n  link: (() => { const s = new THREE.Shape(); s.moveTo(-0.011, -0.005); s.lineTo(0.011, -0.005); s.lineTo(0.011, 0.002); s.lineTo(0.007, 0.006); s.lineTo(-0.007, 0.006); s.lineTo(-0.011, 0.002); const h = new THREE.Path(); h.absarc(0, 0, 0.0035, 0, 6.283, true); s.holes.push(h); return new THREE.ExtrudeGeometry(s, { depth: 0.012, bevelEnabled: false }); })(),",1)
    t=t.replace("const hull = new","const linkM = new THREE.MeshStandardMaterial({ color: 0x8a8e92, metalness: 1, roughness: 0.32 });\nconst hull = new",1).replace("mats = kind === 'shell' ? [hull]","mats = kind === 'link' ? [linkM.clone()] : kind === 'shell' ? [hull]",1).replace("hot: kind !== 'shell'","hot: kind !== 'shell' && kind !== 'link'",1)
    wr(F[5],t)
print('ok')
