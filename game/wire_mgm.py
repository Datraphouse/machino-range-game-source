import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_mgm\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,t): open(f,'w',encoding='utf8',newline='').write(t)
a=rd(F[0]); L=re.search(r'^  mgm: \{[^\r\n]*',a,re.M).group(0)
N='''  mgm: { label: "MAGIC MISSILE — arcane shoulder rocket launcher", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.0, cls: 'launcher', gcol: 0x9a4aff, fcol: 0x9a4aff, gcol2: 0xd8b860, anchor: [-466, -122], lt: [-222, -128], muzzle: [0, -5], sight: [-360, 70], auto: 0, flash: 2.0, mag: 4, rate: 0.9, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Blade: 'upper', Fin: 'upper', Front: 'upper', Shield: 'upper', GlowCyan: 'upper', Glow2: 'upper', Keel: 'lower', Grip: 'lower', Trigger: 'lower', Fore: 'lower', Body: 'attach', Chamber: 'attach', Collar: 'attach', Tube: 'attach' }, hide: [] },'''
a=a.replace(L,N); assert ' mgm: -28,' in a; a=a.replace(' mgm: -28,','',1); wr(F[0],a)
for f in F[1:3]:
    t=rd(f); k="['lcf', 'lhu', 'lbs', 'lkc'"; assert k in t,f; t=t.replace(k,"['mgm', 'lcf', 'lhu', 'lbs', 'lkc'")
    if f==F[1]:
        k="mgm: ['rifle', 'ar', 0]"; assert k in t; t=t.replace(k,"mgm: ['rifle', 'launcher', 0]")
        k="'knm', 'krk', 'bnm'];"; assert k in t; t=t.replace(k,"'knm', 'krk', 'mgm', 'bnm'];",1)
    wr(f,t)
t=rd(F[3]); print('style',re.findall(r"\bmgm: *'\w+'",t)); nl='\r\n' if '\r\n' in t else '\n'
if not re.search(r"\bmgm: *'",t): k="krk: 'holo',"; assert k in t; t=t.replace(k,k+" mgm: 'holo',",1)
L=re.search(r"^  krk: \{ shape[^\r\n]*",t,re.M).group(0)
t=t.replace(L,L+nl+"  mgm: { shape: 'eye', frame: '#d8b050', trim: '#4a2a78', glow: '#b060ff', ret: 'sigil', brand: 'ORMOLU ELISE', hud: 'analog', pod: 'side', extra: 'dial' },")
k="    else if (kind === 'crater')"; assert k in t
t=t.replace(k,"""    else if (kind === 'sigil') {   // Magic Missile: slow-turning seven-point star inside a rune ring, spark on the aim point
      x.beginPath(); x.arc(cx, cy, R * 0.29, 0, 7); x.stroke();
      x.beginPath(); for (let k = 0; k <= 7; k++) { const a = t * 0.25 - Math.PI / 2 + k * 3 * Math.PI * 2 / 7; const X = cx + Math.cos(a) * R * 0.22, Y = cy + Math.sin(a) * R * 0.22; k ? x.lineTo(X, Y) : x.moveTo(X, Y); } x.stroke();
      for (let k = 0; k < 14; k++) { const a = -t * 0.15 + k * Math.PI / 7, r0 = R * 0.305, r1 = R * (k % 2 ? 0.325 : 0.345); x.beginPath(); x.moveTo(cx + Math.cos(a) * r0, cy + Math.sin(a) * r0); x.lineTo(cx + Math.cos(a + (k % 3 - 1) * 0.05) * r1, cy + Math.sin(a + (k % 3 - 1) * 0.05) * r1); x.stroke(); } dot(2.2); }
"""+k,1); wr(F[3],t)
t=rd(F[4]); print(re.findall(r"'mgm': '[^']*'",t)); t=re.sub(r"(?<=[ ,{])'mgm': '[^']*', ?",'',t)
for x,y in (("GLBN = {'lcf'","GLBN = {'mgm': 'mmq.glb', 'lcf'"),("GUNS = {'lcf'","GUNS = {'mgm': 'assets_uc_mmq', 'lcf'"),("FULLRES = {'lcf'","FULLRES = {'mgm', 'lcf'")): assert x in t,x; t=t.replace(x,y)
wr(F[4],t); print('ok')
