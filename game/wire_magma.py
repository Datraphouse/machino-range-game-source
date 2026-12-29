def ed(f,L):
    s=open(f,encoding='utf8',newline='').read()
    for a,b in L: assert s.count(a)==1,(f,s.count(a),a[:90]); s=s.replace(a,b)
    open(f,'w',encoding='utf8',newline='').write(s)
ed('src/boomfx.js',[("return { blast, tick,","return { blast, tick, add,")])
import re
s=open('src/sfx.js',encoding='utf8',newline='').read(); i=s.index("  mgc: { real: 1, files:"); j=s.index("  mdw: { real: 1",i)
s=s[:i]+"""  mgc: { real: 1, files: { shot: 'magma_shot.wav', roar: 'magma_roar.wav', tail: 'magma_tail.wav', splat0: 'magma_splat0.wav', splat1: 'magma_splat1.wav', splat2: 'magma_splat2.wav', out: 'magma_out.wav', load: 'magma_load.wav', rack: 'magma_rack.wav', equip: 'magma_equip.wav' },   // Magma Cannon (Sonniss GDC): wet volcanic thump, roaring globs, Kilauea lava crackle; mud splat + sizzle where they land (mkmagma.py)
    shot: [['shot', 1.0, 1.15, 0, 0], ['roar', 1.0, 0.5, 0.05, 0], ['tail', 1.0, 0.38, 0.22, 0]],
    magout: [['out', 1.0, 0.85, 0, 0]], magin: [['load', 1.0, 0.95, 0, 0]], rack: [['rack', 1.0, 0.95, 0, 0]], equip: [['equip', 1.0, 0.7, 0, 0]],
    impact: [['splat0', 1.0, 0.8, 0, 0]] },
"""+s[j:]
a="export function sfxMyth(g, act)"; assert s.count(a)==1
s=s.replace(a,"""let SPLN = -1;
export function sfxSplat(d = 10, pan = 0, vol = 1) { if (!AC) return false; let i; do { i = Math.floor(Math.random() * 3); } while (i === SPLN); SPLN = i; const buf = MYB['mgc_splat' + i]; if (!buf) return false;   // lava hitting something: heard from where it lands
  const s = AC.createBufferSource(), a = AC.createGain(), f = AC.createBiquadFilter(), P = AC.createStereoPanner(); s.buffer = buf; s.playbackRate.value = rnd(0.06); a.gain.value = vol / (1 + Math.pow(d / 22, 1.4)); f.type = 'lowpass'; f.frequency.value = 18000 / (1 + Math.pow(d / 30, 1.5)); P.pan.value = Math.max(-0.75, Math.min(0.75, pan * 0.8));
  s.connect(f).connect(a).connect(P).connect(gdest(0.25)); s.start(AC.currentTime + Math.min(0.3, d / 343)); return true; }
"""+a); open('src/sfx.js','w',encoding='utf8',newline='').write(s)
ed('src/anim.js',[
("sfxBoom, audioStart } from './sfx.js';","sfxBoom, sfxSplat, audioStart } from './sfx.js'; import { createMagmaFX } from './magmafx.js';"),
("const BPV = new THREE.Vector3();","""const MAGMA = { mgc: 1 };                                  // guns that throw globs of molten rock: they arc, drip fire, explode and leave cooling lava (magmafx.js)
const LAVA = window.__lava = createMagmaFX(scene, { ground: groundAt, boom: BOOM, light: lightGet, free: lightPut, glow: solarCore, low: () => QUAL === 'low' });
let lavaT = -9;
function magmaShot(g, o, fwd) { const a = beamStart(g, new THREE.Vector3()), spd = 46, gs = 0.62; LAVA.spit(a, fwd);
  for (let i = 0; i < 5; i++) { const d = i ? dirAt(fwd, (3.0 - 1.1 * adsAmt()) * (0.8 + 0.4 * Math.random()), (i - 1) / 4 * 6.283 + 0.785 + (Math.random() - 0.5) * 0.5) : fwd.clone(), sp = spd * (i ? 0.9 + 0.2 * Math.random() : 1), r = flight(o, d, sp, gs), K = i ? 0.42 : 0.8;   // the big glob goes where you aim, four small ones around it
    LAVA.fire({ o: o.clone(), d, spd: sp, g: 750 * HU * gs, T: Math.max(r.t, 0.05), a, r: i ? 0.05 + 0.02 * Math.random() : 0.105, lit: !i, done: () => { const p = r.point, n = hitN(r) || (r.ground ? new THREE.Vector3(0, 1, 0) : null), dist = p.distanceTo(camera.position), first = S.time - lavaT > 0.1; if (first) lavaT = S.time;
      blast(p, g, K, { n, quiet: i > 0, snd: null }); if (n) LAVA.splat(p, n, K * 1.15); if (first || !i) sfxSplat(dist, BPV.copy(p).applyMatrix4(camera.matrixWorldInverse).x / Math.max(1, dist), i ? 0.6 : 1);
      impact(g, r); if (!i) for (let k = 0; k < 3; k++) if (r.h && !r.h.object.userData.world) impact(g, r); splash(g, p, r.h && r.h.object, i ? 1.6 : 3); } }); } }
const BPV = new THREE.Vector3();"""),
("  const n = shotgun ? 9 : 1, R = [];","  if (MAGMA[g]) return magmaShot(g, o, fwd);\n  const n = shotgun ? 9 : 1, R = [];"),
("stepSolars(dt); stepShells(dt);","stepSolars(dt); LAVA.tick(dt); stepShells(dt);"),
("|| g === 'trusted' || MICRO.includes(g);\n","|| g === 'trusted' || MICRO.includes(g) || !!MAGMA[g];\n"),
])
print('ok')
