import re,shutil,os
F=['src/anim.js','src/fp.js','src/optics3d.js','src/sights.js','pack_series2.py','src/rls_parts.js','src/sfx.js']
for f in F:
    b=re.sub(r'(\.\w+)$',r'.pre_krk\1',f)
    if not os.path.exists(b): shutil.copy(f,b)
rd=lambda f: open(f,encoding='utf8',newline='').read()
def wr(f,t): open(f,'w',encoding='utf8',newline='').write(t)
a=rd(F[0]); L=re.search(r'^  knm: \{[^\r\n]*',a,re.M).group(0); nl='\r\n' if '\r\n' in a else '\n'
N='''  krk: { label: "KRAKATOA — Volcanic Longblast rocket launcher", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.0, cls: 'launcher', gcol: 0xff7a1c, fcol: 0xff6a14, gcol2: 0xff4010, anchor: [-638, -122], lt: [-345, -128], muzzle: [-10, 0], sight: [-519, 82], auto: 0, flash: 2.0, mag: 1, rate: 1.1, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Tube: 'upper', Wrap: 'upper', GlowCyan: 'upper', Glow2: 'upper', Tray: 'lower', Keel: 'lower', Receiver: 'lower', Trigger: 'lower', Grip: 'lower', Foregrip: 'lower', Cheek: 'lower', Yoke: 'attach', Hood: 'attach', Scopes: 'attach' }, hide: [] },'''
assert '  krk: {' not in a; a=a.replace(L,L+nl+N); k="knm: 'legendary',"; assert k in a; a=a.replace(k,k+" krk: 'legendary',",1); wr(F[0],a)
t=rd(F[1]); k="knm: ['rifle', 'launcher', 0],"; assert k in t; t=t.replace(k,k+" krk: ['rifle', 'launcher', 0],",1); k="'bab', 'knm', 'bnm'];"; assert k in t; t=t.replace(k,"'bab', 'knm', 'krk', 'bnm'];",1); k="['knm', 'kgp', 'jsm'"; assert k in t; t=t.replace(k,"['krk', 'knm', 'kgp', 'jsm'"); k="if (FPG.knm) Object"; assert k in t; t=t.replace(k,"if (FPG.krk) Object.assign(FPG.krk, { near: 0.03 });\n"+k,1); wr(F[1],t)
t=rd(F[2]); k="['knm', 'kgp', 'jsm'"; assert k in t; wr(F[2],t.replace(k,"['krk', 'knm', 'kgp', 'jsm'"))
t=rd(F[3]); k="knm: 'holo',"; assert k in t; t=t.replace(k,k+" krk: 'holo',",1); L=re.search(r"^  knm: \{ shape[^\r\n]*",t,re.M).group(0)
t=t.replace(L,L+nl+"  krk: { shape: 'round', frame: '#2a211c', trim: '#a8744a', glow: '#ff7a1c', ret: 'crater', brand: 'VOLCANIC LONGBLAST', hud: 'analog', pod: 'side', extra: 'dial' },")
k="    else if (kind === 'kanji')"; assert k in t; t=t.replace(k,"""    else if (kind === 'crater') {   // Krakatoa: broken crater rim, three lava fissures running to the aim point, embers drifting up
      for (let k = 0; k < 9; k++) { const a = k * 0.698 + 0.1, r = R * (0.27 + 0.012 * Math.sin(k * 2.7)); x.beginPath(); x.arc(cx, cy, r, a, a + 0.48); x.stroke(); }
      for (let k = 0; k < 3; k++) { const a = Math.PI / 2 + k * 2.094; x.beginPath(); for (let i = 0; i <= 6; i++) { const r = R * (0.25 - i * 0.031), q = a + (i % 2 ? 0.1 : -0.1) * (1 - i / 6); i ? x.lineTo(cx + Math.cos(q) * r, cy + Math.sin(q) * r) : x.moveTo(cx + Math.cos(q) * r, cy + Math.sin(q) * r); } x.stroke(); }
      for (let k = 0; k < 7; k++) { const f = (t * 0.35 + k * 0.143) % 1; x.globalAlpha *= 1; x.beginPath(); x.arc(cx + Math.sin(k * 5.1 + f * 4) * R * 0.2, cy + R * (0.2 - f * 0.45), 1.5 * (1 - f) + 0.4, 0, 7); x.fill(); } dot(2.2); }
"""+k,1); wr(F[3],t)
t=rd(F[4]); 
for x,y in (("GLBN = {'knm'","GLBN = {'krk': 'krq.glb', 'knm'"),("GUNS = {'knm'","GUNS = {'krk': 'assets_uc_krq', 'knm'"),("FULLRES = {'knm'","FULLRES = {'krk', 'knm'")): assert x in t,x; t=t.replace(x,y)
wr(F[4],t)
t=rd(F[5]); k="g === 'knm' ||"; assert k in t; wr(F[5],t.replace(k,"g === 'knm' || g === 'krk' ||").replace('knm carries its own side display','knm and krk carry their own side sights'))
t=rd(F[6]); k="  // ---- Mythic guns: real recordings"; assert k in t
t=t.replace(k,"""  // KRAKATOA: slow deep launch thump, long tube whoosh, room tail and a low lava burn under it
  krk: { real: 1, files: { boom: 'wav', whoosh: 'wav', tail: 'wav', burn: 'ogg', out: 'wav', load: 'wav', close: 'wav', equip: 'wav', impact: 'wav' },
    shot: [['boom', 0.84, 0.95, 0, 0], ['whoosh', 0.72, 0.55, 0.015, 0], ['tail', 0.8, 0.4, 0.02, 2800], ['burn', 0.7, 0.12, 0.03, 0]],
    magout: [['out', 0.75, 0.8, 0, 0]], magin: [['load', 0.78, 0.9, 0, 0]], rack: [['close', 0.8, 0.9, 0, 0]], equip: [['equip', 0.8, 0.65, 0, 0], ['burn', 0.9, 0.08, 0.1, 0]],
    impact: [['impact', 0.8, 0.95, 0, 0]] },
"""+k,1); wr(F[6],t); print('ok')
