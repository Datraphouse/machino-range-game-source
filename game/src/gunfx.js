// Cinematic / realistic gun VFX (see research/gun_vfx.md):
//  muzzle  = hot star core + directional flame petals (1-2 frames) + reddish intermediate disc + light pulse + forward sparks,
//            smoke that starts just AFTER the flash, barrel wisps after sustained fire
//  shells  = lathed brass/hull casings, off-centre tumble, short hot glow, bounce + settle
//  impacts = 1-frame pop, surface dust puff, debris chips (wood splinters / concrete chunks), metal-only spark streaks, lingering decal
import * as THREE from 'three';

const R = Math.random, rr = (a, b) => a + (b - a) * R();
function cv(w, h, draw) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; }
function noise2(seed) { let s = seed * 9301 + 49297; return () => { s = (s * 9301 + 49297) % 233280; return s / 233280; }; }

// ---- procedural textures (4 variations each)
const STAR = [0, 1, 2, 3].map((v) => cv(128, 128, (x, w) => { const n = noise2(v + 3), c = w / 2, spikes = 5 + v;
  x.globalCompositeOperation = 'lighter';
  for (let i = 0; i < spikes; i++) { const a = (i / spikes) * Math.PI * 2 + n() * 0.5, L = c * (0.55 + 0.45 * n()), wd = 0.09 + 0.08 * n();
    const g = x.createLinearGradient(c, c, c + Math.cos(a) * L, c + Math.sin(a) * L); g.addColorStop(0, 'rgba(255,240,200,0.95)'); g.addColorStop(0.35, 'rgba(255,170,60,0.75)'); g.addColorStop(1, 'rgba(255,80,10,0)');
    x.fillStyle = g; x.beginPath(); x.moveTo(c + Math.cos(a - wd) * 6, c + Math.sin(a - wd) * 6); x.lineTo(c + Math.cos(a) * L, c + Math.sin(a) * L); x.lineTo(c + Math.cos(a + wd) * 6, c + Math.sin(a + wd) * 6); x.fill(); }
  const g = x.createRadialGradient(c, c, 0, c, c, c * 0.42); g.addColorStop(0, 'rgba(255,255,245,1)'); g.addColorStop(0.4, 'rgba(255,220,150,0.85)'); g.addColorStop(1, 'rgba(255,120,30,0)');
  x.fillStyle = g; x.fillRect(0, 0, w, w); }));
const PETAL = [0, 1, 2, 3].map((v) => cv(64, 256, (x, w, h) => { const n = noise2(v + 11); x.globalCompositeOperation = 'lighter';
  for (let k = 0; k < 26; k++) { const y = h * (0.05 + 0.9 * n() ** 0.7), r = (w * 0.45) * (1 - y / h) * (0.4 + 0.6 * n()) + 2, cx = w / 2 + (n() - 0.5) * w * 0.35 * (y / h);
    const g = x.createRadialGradient(cx, h - y, 0, cx, h - y, r); const hot = 1 - y / h;
    g.addColorStop(0, `rgba(255,${180 + 70 * hot | 0},${80 + 140 * hot | 0},${0.5 + 0.4 * hot})`); g.addColorStop(1, 'rgba(255,90,10,0)'); x.fillStyle = g; x.fillRect(0, 0, w, h); } }));
const SMOKE = [0, 1, 2].map((v) => cv(128, 128, (x, w) => { const n = noise2(v + 21);
  for (let k = 0; k < 22; k++) { const cx = w * (0.3 + 0.4 * n()), cy = w * (0.3 + 0.4 * n()), r = w * (0.12 + 0.2 * n()); const g = x.createRadialGradient(cx, cy, 0, cx, cy, r);
    const l = 200 + 40 * n() | 0; g.addColorStop(0, `rgba(${l},${l},${l - 6},0.22)`); g.addColorStop(1, `rgba(${l},${l},${l},0)`); x.fillStyle = g; x.fillRect(0, 0, w, w); } }));
const DECAL = {
  wood: cv(64, 64, (x, w) => { const c = w / 2; let g = x.createRadialGradient(c, c, 0, c, c, c); g.addColorStop(0, 'rgba(10,6,3,1)'); g.addColorStop(0.18, 'rgba(25,14,6,0.95)'); g.addColorStop(0.3, 'rgba(120,80,40,0.7)'); g.addColorStop(0.5, 'rgba(200,160,100,0.35)'); g.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = g; x.fillRect(0, 0, w, w);
    x.strokeStyle = 'rgba(60,35,15,0.6)'; for (let i = 0; i < 7; i++) { const a = R() * 6.28; x.beginPath(); x.moveTo(c, c); x.lineTo(c + Math.cos(a) * c * rr(0.4, 0.9), c + Math.sin(a) * c * rr(0.4, 0.9)); x.stroke(); } }),
  concrete: cv(64, 64, (x, w) => { const c = w / 2; const g = x.createRadialGradient(c, c, 0, c, c, c); g.addColorStop(0, 'rgba(15,15,15,1)'); g.addColorStop(0.2, 'rgba(40,40,40,0.9)'); g.addColorStop(0.45, 'rgba(90,88,84,0.45)'); g.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = g; x.fillRect(0, 0, w, w); }),
  metal: cv(64, 64, (x, w) => { const c = w / 2; const g = x.createRadialGradient(c, c, 0, c, c, c * 0.8); g.addColorStop(0, 'rgba(8,8,8,1)'); g.addColorStop(0.22, 'rgba(30,30,32,1)'); g.addColorStop(0.3, 'rgba(210,205,195,0.85)'); g.addColorStop(0.55, 'rgba(120,110,100,0.35)'); g.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = g; x.fillRect(0, 0, w, w); }),
};
const SURF = { wood: { dust: 0xb59a74, chip: 0x8a6a42, chips: 9, sparks: 1, chipL: 2.6 }, concrete: { dust: 0x9a968e, chip: 0x777570, chips: 7, sparks: 2, chipL: 1 }, metal: { dust: 0x8a8a8a, chip: 0x55585c, chips: 2, sparks: 14, chipL: 1 } };

// ---- reference-style muzzle star: crisp hand-drawn points with a solid centre (white art, tinted by the material)
const POINTS = [0, 1, 2, 3].map((v) => cv(128, 128, (x, w) => { const n = noise2(v * 7 + 5), c = w / 2, N = 7 + v % 3; x.fillStyle = '#fff'; x.beginPath();
  for (let i = 0; i < N * 2; i++) { const a = i / (N * 2) * Math.PI * 2 + (n() - 0.5) * 0.18, r = i % 2 ? c * (0.24 + 0.08 * n()) : c * (0.55 + 0.43 * n()); x[i ? 'lineTo' : 'moveTo'](c + Math.cos(a) * r, c + Math.sin(a) * r); } x.closePath(); x.shadowColor = '#fff'; x.shadowBlur = 5; x.fill(); }));
const GLOW = cv(128, 128, (x, w) => { const c = w / 2, g = x.createRadialGradient(c, c, 0, c, c, c); g.addColorStop(0, 'rgba(255,255,255,0.9)'); g.addColorStop(0.25, 'rgba(255,255,255,0.4)'); g.addColorStop(0.6, 'rgba(255,255,255,0.1)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, w, w); });
const FLARE = cv(256, 16, (x, w, h) => { for (let i = 0; i < w; i++) { const u = 1 - Math.abs(i / w * 2 - 1), g = x.createLinearGradient(0, 0, 0, h), a = u * u; g.addColorStop(0, 'rgba(255,255,255,0)'); g.addColorStop(0.5, `rgba(255,255,255,${a})`); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(i, 0, 1, h); } });
const ARC = [0, 1, 2, 3].map((v) => cv(128, 128, (x, w) => { const n = noise2(v * 13 + 9); x.strokeStyle = '#fff'; x.shadowColor = '#fff'; x.shadowBlur = 6; x.lineJoin = 'round';
  for (let b = 0; b < 2; b++) { let px = w * 0.08, py = w * (0.35 + 0.3 * n()); x.lineWidth = b ? 2.5 : 5; x.beginPath(); x.moveTo(px, py); for (let i = 1; i <= 7; i++) { px = w * (0.08 + 0.84 * i / 7); py = w * (0.5 + (n() - 0.5) * 0.5); x.lineTo(px, py); } x.stroke(); } }));
const needleGeo = (() => { const a = new THREE.CylinderGeometry(0.12, 1, 0.75, 6, 1).translate(0, 0.625, 0), g = new THREE.CylinderGeometry(1, 0.05, 0.25, 6, 1).translate(0, 0.125, 0); const P = [], I = []; let o = 0; for (const q of [g, a]) { P.push(...q.attributes.position.array); I.push(...[...q.index.array].map((i) => i + o)); o += q.attributes.position.count; } const G = new THREE.BufferGeometry(); G.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); G.setIndex(I); return G.rotateX(Math.PI / 2); })();

// ---- casings: lathe profiles (metres), origin pushed toward the base so the tumble pivots off-centre
function lathe(prof, k) { const g = new THREE.LatheGeometry(prof.map(([r, y]) => new THREE.Vector2(r * k, y * k)), 10); g.translate(0, -prof[prof.length - 1][1] * k * 0.32, 0); return g; }
const CASE = {
  link: (() => { const s = new THREE.Shape(); s.moveTo(-0.011, -0.005); s.lineTo(0.011, -0.005); s.lineTo(0.011, 0.002); s.lineTo(0.007, 0.006); s.lineTo(-0.007, 0.006); s.lineTo(-0.011, 0.002); const h = new THREE.Path(); h.absarc(0, 0, 0.0035, 0, 6.283, true); s.holes.push(h); return new THREE.ExtrudeGeometry(s, { depth: 0.012, bevelEnabled: false }); })(),
  rifle: lathe([[0, 0], [0.0062, 0], [0.0062, 0.0015], [0.0055, 0.002], [0.0057, 0.034], [0.0042, 0.039], [0.0032, 0.041], [0.0032, 0.047], [0, 0.047]], 1),
  pistol: lathe([[0, 0], [0.0049, 0], [0.0049, 0.0012], [0.0045, 0.0016], [0.0048, 0.019], [0.0046, 0.0195], [0, 0.0195]], 1),
  big: lathe([[0, 0], [0.0075, 0], [0.0075, 0.002], [0.0068, 0.0026], [0.007, 0.05], [0.0052, 0.058], [0.0042, 0.06], [0.0042, 0.068], [0, 0.068]], 1),
  shell: lathe([[0, 0], [0.0112, 0], [0.0112, 0.0016], [0.0104, 0.0022], [0.0104, 0.066], [0.0096, 0.07], [0, 0.07]], 1),
};
const brass = new THREE.MeshStandardMaterial({ color: 0xc9a040, metalness: 1, roughness: 0.28, emissive: 0x000000 });
const linkM = new THREE.MeshStandardMaterial({ color: 0x8a8e92, metalness: 1, roughness: 0.32 });
const hull = new THREE.MeshStandardMaterial({ color: 0xa82418, metalness: 0.1, roughness: 0.55 });

export function createGunFX(opts = {}) {
  const P = [], lights = new Map(), DEC = [], RAY = new THREE.Raycaster();
  const addP = (o) => { P.push(o); return o; };
  const light = (scene) => { if (!lights.has(scene)) { const L = new THREE.PointLight(0xffb060, 0, 7, 2); scene.add(L); lights.set(scene, { L, t: 0 }); } return lights.get(scene); };
  const sprite = (scene, tex, col, blend, op) => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, color: col, blending: blend, transparent: true, depthWrite: false, opacity: op, toneMapped: blend !== THREE.AdditiveBlending })); s.frustumCulled = false; s.renderOrder = 6; scene.add(s); return s; };
  const plane = new THREE.PlaneGeometry(1, 1).translate(0, 0.5, 0);
  const streakGeo = new THREE.BoxGeometry(1, 1, 1).translate(0, 0, 0.5);

  // ---------- muzzle flash: pos (world of that scene), dir (unit bore), k = size (m), col tint, fp = first person scene
  // RULE (user's reference video, 2026-12-22): every gun shows, from the exact barrel tip: a small white-hot star with coloured points held 2 frames,
  // a thin bright needle leaving the bore toward the crosshair (a fan of them for shotguns), a few sparks and lingering smoke.
  // Energy guns use their own colour plus a sideways lens streak and electric wisps. o.at() = live muzzle position, so it stays on the tip during recoil.
  function muzzle(scene, pos, dir, o = {}) {
    const k = o.k || 0.12, E = !!o.energy, life = E ? 0.075 : 0.05, tier = [0.85, 1, 1.2][R() * 3 | 0], hue = new THREE.Color(o.col || 0xff9a4a), fx = { at: o.at };
    const add = (m, x) => addP({ o: m, t: 0, life, kind: 'star', s0: m.scale.clone(), ...fx, ...x });
    const rot = R() * 6.28, v = R() * 4 | 0;
    // soft glow, coloured points, white centre (normal blending: stays readable against a bright sky)
    const g = sprite(scene, GLOW, hue, THREE.AdditiveBlending, 0.75); g.scale.setScalar(k * 3.2 * tier); add(g, { off: dir.clone().multiplyScalar(k * 0.2), life: life * 1.5 });
    const a = sprite(scene, POINTS[v], hue.clone().lerp(new THREE.Color(0xffffff), 0.12), THREE.NormalBlending, 1); a.material.toneMapped = false; a.material.rotation = rot; a.scale.setScalar(k * 1.75 * tier); add(a, { off: dir.clone().multiplyScalar(k * 0.3) });
    const b = sprite(scene, POINTS[v], new THREE.Color(0xffffff), THREE.NormalBlending, 1); b.material.toneMapped = false; b.material.rotation = rot; b.renderOrder = 7; b.scale.setScalar(k * 1.05 * tier); add(b, { off: dir.clone().multiplyScalar(k * 0.34) });
    const up = Math.abs(dir.y) > 0.9 ? new THREE.Vector3(1, 0, 0) : new THREE.Vector3(0, 1, 0), side = new THREE.Vector3().crossVectors(dir, up).normalize(), vup = new THREE.Vector3().crossVectors(side, dir);
    // heavy guns push a short tongue of fire out of the bore as well
    if (o.big && !E) { const q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), dir);
      for (let i = 0; i < 2; i++) { const m = new THREE.Mesh(plane, new THREE.MeshBasicMaterial({ map: PETAL[R() * 4 | 0], color: hue.clone().lerp(new THREE.Color(0xffd0a0), 0.4), blending: THREE.AdditiveBlending, transparent: true, depthWrite: false, side: THREE.DoubleSide, toneMapped: false }));
        m.scale.set(k * 0.8, k * rr(1.8, 2.6), 1); m.quaternion.copy(q).multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), i * Math.PI / 2 + R())); m.frustumCulled = false; m.renderOrder = 6; scene.add(m); add(m, { off: new THREE.Vector3() }); } }
    if (o.brake) for (const sg of [1, -1]) { const m = new THREE.Mesh(plane, new THREE.MeshBasicMaterial({ map: PETAL[R() * 4 | 0], color: hue, blending: THREE.AdditiveBlending, transparent: true, depthWrite: false, side: THREE.DoubleSide, toneMapped: false }));
      m.scale.set(k * 0.4, k * rr(0.9, 1.3), 1); m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), side.clone().multiplyScalar(sg).addScaledVector(dir, 0.35).normalize()); m.frustumCulled = false; scene.add(m); add(m, { off: dir.clone().multiplyScalar(-k * 0.1) }); }
    if (E) { // sideways lens streak + jagged electric wisps that flicker round the tip
      const f = sprite(scene, FLARE, hue.clone().lerp(new THREE.Color(0xffffff), 0.35), THREE.AdditiveBlending, 0.95); f.scale.set(k * 6.5 * tier, k * 0.42, 1); add(f, { life: life * 1.3, off: dir.clone().multiplyScalar(k * 0.3) });
      for (let i = 0; i < 4; i++) { const w = sprite(scene, ARC[R() * 4 | 0], hue.clone().lerp(new THREE.Color(0xffffff), i % 2 ? 0.55 : 0.15), THREE.NormalBlending, 1); w.material.toneMapped = false; w.material.rotation = R() * 6.28; w.scale.setScalar(k * rr(1.3, 2.3));
        add(w, { t: -i * 0.016, life: rr(0.05, 0.1), flick: 1, off: dir.clone().multiplyScalar(k * rr(0.1, 0.9)).addScaledVector(side, k * rr(-0.8, 0.8)).addScaledVector(vup, k * rr(-0.6, 0.6)) }); } }
    // the round itself, right at the bore: thin tapered needles racing off toward the crosshair
    const n = o.needles || 1, fan = o.fan || 0, L = (o.nlen || 0.4);
    if (!o.noNeedle) for (let i = 0; i < n; i++) { const an = i / n * 6.283 + rot, sp = n > 1 ? fan * rr(0.35, 1) : 0, d = dir.clone().addScaledVector(side, Math.cos(an) * sp).addScaledVector(vup, Math.sin(an) * sp).normalize(), ln = L * (n > 1 ? rr(0.55, 1) : 1), wd = (o.nw || 0.0035) * (n > 1 ? 0.7 : 1);
      for (const [c, w, op, ro] of [[hue, 2.6, 0.75, 7], [new THREE.Color(0xffffff).lerp(hue, E ? 0.18 : 0.08), 1, 1, 8]]) { const m = new THREE.Mesh(needleGeo, new THREE.MeshBasicMaterial({ color: c, transparent: true, opacity: op, depthWrite: false, toneMapped: false })); m.frustumCulled = false; m.renderOrder = ro; m.scale.set(wd * w, wd * w, ln); m.lookAt(d); m.visible = true; scene.add(m);
        addP({ o: m, t: 0, life: 0.067, kind: 'needle', d, s: k * 0.35, v: L * 13, len: ln, op, p0: pos.clone(), ...fx }); } }
    // light pulse
    const Ls = light(scene); Ls.L.position.copy(pos).addScaledVector(dir, k * 0.5); Ls.L.color.copy(hue.clone().lerp(new THREE.Color(0xffc890), E ? 0 : 0.5)); Ls.L.intensity = (o.fp ? 26 : 90) * k; Ls.t = life * 1.2; Ls.i0 = Ls.L.intensity;
    // sparks thrown forward out of the bore
    for (let i = 0; i < (o.sparks ?? 5); i++) spk(scene, pos.clone().addScaledVector(dir, k * 0.2), dir.clone().multiplyScalar(rr(2, 7) * (o.fp ? 0.6 : 1)).addScaledVector(side, rr(-1.6, 1.6)).addScaledVector(vup, rr(-0.8, 1.8)), i % 3 ? (o.sparkCol || 0xffb050) : 0xffffff, rr(0.08, 0.26), k * 0.022, 0.8);
  }
  // smoke in the world, a beat after the flash; drifts forward then rises and spreads
  function smoke(scene, pos, dir, o = {}) {
    const n = o.n || 3, k = o.k || 0.2;
    for (let i = 0; i < n; i++) { const s = sprite(scene, SMOKE[R() * 3 | 0], new THREE.Color(o.col || 0xd8d6d0), THREE.NormalBlending, 0); s.material.rotation = R() * 6;
      s.position.copy(pos).addScaledVector(dir, k * rr(0.4, 1.6)); s.visible = false;
      addP({ o: s, t: -rr(0.025, 0.06), life: rr(1.1, 2.1) * (o.life || 1), kind: 'smoke', v: dir.clone().multiplyScalar(rr(0.6, 1.8)).add(new THREE.Vector3(rr(-0.15, 0.15), rr(0.1, 0.3), rr(-0.15, 0.15))), s0: k * rr(0.5, 0.9), s1: k * rr(2.8, 4.5), op: (o.op || 0.32) * rr(0.7, 1) }); }
  }
  function wisp(scene, pos) { const s = sprite(scene, SMOKE[R() * 3 | 0], new THREE.Color(0xcfcfcf), THREE.NormalBlending, 0); s.position.copy(pos);
    addP({ o: s, t: 0, life: rr(1.2, 1.8), kind: 'smoke', v: new THREE.Vector3(rr(-0.05, 0.05), rr(0.25, 0.45), rr(-0.05, 0.05)), s0: 0.015, s1: rr(0.08, 0.14), op: 0.18 }); }
  // spark streak (stretched box along velocity)
  function spk(scene, pos, v, col, life, w = 0.004, grav = 1) {
    const m = new THREE.Mesh(streakGeo, new THREE.MeshBasicMaterial({ color: col, blending: THREE.AdditiveBlending, transparent: true, depthWrite: false, toneMapped: false })); m.position.copy(pos); m.frustumCulled = false; scene.add(m);
    addP({ o: m, t: 0, life, kind: 'spark', v, w: Math.max(0.0015, w), grav });
  }
  // ---------- shells
  function shell(scene, pos, right, up, back, kind = 'rifle', o = {}) {
    const geo = CASE[kind] || CASE.rifle, mats = kind === 'link' ? [linkM.clone()] : kind === 'shell' ? [hull] : [brass.clone()];
    const m = new THREE.Mesh(geo, mats[0]); m.castShadow = false; m.position.copy(pos); m.rotation.set(R() * 6, R() * 6, R() * 6); scene.add(m);
    if (kind === 'shell') { const base = new THREE.Mesh(new THREE.CylinderGeometry(0.0113, 0.0113, 0.016, 10).translate(0, -0.07 * 0.32 + 0.008, 0), brass); m.add(base); }
    const v = right.clone().multiplyScalar(rr(1.6, 2.6) * (o.pow || 1)).addScaledVector(up, rr(1.2, 2.2)).addScaledVector(back, rr(0.2, 0.7));
    addP({ o: m, t: 0, life: o.life || 5, kind: 'shell', v, w: new THREE.Vector3(rr(-30, 30), rr(-8, 8), rr(-30, 30)), hot: kind !== 'shell' && kind !== 'link', ground: o.ground ?? 0.012, onBounce: o.onBounce, b: 0 });
  }
  // ---------- impact
  function impact(scene, p, n, surface = 'concrete', o = {}) {
    const S = SURF[surface] || SURF.concrete, k = o.k || 1;
    // 1-frame pop
    const pop = sprite(scene, STAR[R() * 4 | 0], new THREE.Color(surface === 'metal' ? 0xfff0d0 : 0xffd8a0), THREE.AdditiveBlending, 0.9); pop.position.copy(p).addScaledVector(n, 0.01); pop.scale.setScalar(rr(0.05, 0.09) * k); pop.material.rotation = R() * 6;
    addP({ o: pop, t: 0, life: 0.035, kind: 'flash', s0: pop.scale.x });
    // dust puff: a fast inner puff + a slower secondary cloud
    for (let i = 0; i < (o.dust ?? 3); i++) { const s = sprite(scene, SMOKE[R() * 3 | 0], new THREE.Color(S.dust), THREE.NormalBlending, 0); s.position.copy(p).addScaledVector(n, 0.02); s.material.rotation = R() * 6;
      addP({ o: s, t: -i * 0.04, life: rr(0.5, 1.1) * (i ? 1.4 : 1), kind: 'smoke', v: n.clone().multiplyScalar(rr(0.6, 1.6) / (i + 1)).add(new THREE.Vector3(rr(-0.2, 0.2), rr(0, 0.25), rr(-0.2, 0.2))), s0: 0.04 * k, s1: rr(0.22, 0.42) * k * (i ? 1.3 : 1), op: (surface === 'metal' ? 0.25 : 0.5) * (i ? 0.6 : 1), drag: 3 }); }
    // debris chips
    for (let i = 0; i < Math.min(S.chips, o.chips ?? 99) * k; i++) { const sz = rr(0.004, 0.012) * k, c = new THREE.Mesh(new THREE.BoxGeometry(sz, sz, sz * S.chipL * rr(0.6, 1.4)), new THREE.MeshStandardMaterial({ color: new THREE.Color(S.chip).multiplyScalar(rr(0.7, 1.2)), roughness: 0.9 }));
      c.position.copy(p).addScaledVector(n, 0.01); c.rotation.set(R() * 6, R() * 6, R() * 6); c.castShadow = false; scene.add(c);
      addP({ o: c, t: 0, life: rr(0.8, 1.6), kind: 'shell', v: n.clone().multiplyScalar(rr(1.5, 4)).add(new THREE.Vector3(rr(-1.5, 1.5), rr(0.5, 2.5), rr(-1.5, 1.5))), w: new THREE.Vector3(rr(-25, 25), rr(-25, 25), rr(-25, 25)), ground: 0.004, b: 0 }); }
    // sparks: metal sprays, other surfaces barely
    const ns = (o.sparks ?? S.sparks) | 0;
    for (let i = 0; i < ns; i++) spk(scene, p, n.clone().multiplyScalar(rr(2, 6)).add(new THREE.Vector3(rr(-1, 1), rr(-0.2, 1.4), rr(-1, 1)).multiplyScalar(rr(2, 4))), i % 4 ? (o.sparkCol || 0xffc060) : 0xfff2d0, rr(0.12, 0.32), 0.003, 1);
    // decal on the hit object
    if (o.obj) decal(o.obj, p, n, surface, k);
  }
  function decal(obj, p, n, surface, k) {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshStandardMaterial({ map: DECAL[surface] || DECAL.concrete, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4, roughness: 0.9 }));
    const s = rr(0.055, 0.085) * k; m.scale.set(s, s, 1); m.position.copy(p).addScaledVector(n, 0.002); m.lookAt(p.clone().add(n)); m.rotateZ(R() * 6);
    obj.updateMatrixWorld(); obj.attach(m); DEC.push({ m, t: 0 }); if (DEC.length > 90) { const d = DEC.shift(); d.m.removeFromParent(); d.m.material.dispose(); }
  }

  const tmpV = new THREE.Vector3();
  function tick(dt, cam) {
    for (const [sc, Ls] of lights) { if (Ls.t > 0) { Ls.t -= dt; Ls.L.intensity = Ls.t > 0 ? Ls.i0 * Math.min(1, Ls.t / 0.02) : 0; } }
    for (let i = P.length - 1; i >= 0; i--) { const q = P[i]; q.t += dt; if (q.t < 0) continue; const u = q.t / q.life, o = q.o;
      if (q.kind === 'flash') { o.visible = true; if (o.material.opacity !== undefined) o.material.opacity = 1 - u * u; if (q.s0) o.scale.setScalar(q.s0 * (1 + 0.35 * u)); }
      else if (q.kind === 'star') { o.visible = !(q.flick && R() < 0.25); if (q.at && q.off) q.at(o.position).add(q.off); else if (q.off && !q.set) { o.position.add(q.off); q.set = 1; }
        const e = u < 0.62 ? 1 : 1 - (u - 0.62) / 0.38; o.scale.copy(q.s0).multiplyScalar(0.55 + 0.45 * e); }
      else if (q.kind === 'needle') { q.s += q.v * dt; if (q.at) q.at(q.p0); o.position.copy(q.p0).addScaledVector(q.d, Math.max(0.01, q.s - q.len)); o.scale.z = Math.min(q.len, q.s); o.lookAt(tmpV.copy(o.position).add(q.d)); o.material.opacity = q.op * (u < 0.7 ? 1 : (1 - u) / 0.3); }
      else if (q.kind === 'smoke') { o.visible = true; q.v.multiplyScalar(Math.exp(-(q.drag || 1.6) * dt)); q.v.y += 0.12 * dt; o.position.addScaledVector(q.v, dt);
        o.scale.setScalar(q.s0 + (q.s1 - q.s0) * (1 - (1 - u) ** 2)); o.material.opacity = q.op * Math.min(1, u * 8) * (1 - u) ** 1.5; o.material.rotation += dt * 0.3; }
      else if (q.kind === 'spark') { q.v.y -= 9.8 * q.grav * dt; q.v.multiplyScalar(Math.exp(-2.5 * dt)); o.position.addScaledVector(q.v, dt);
        const sp = q.v.length(); o.lookAt(tmpV.copy(o.position).add(q.v)); o.scale.set(q.w, q.w, Math.max(q.w, sp * 0.012)); o.material.opacity = 1 - u; }
      else if (q.kind === 'shell') { q.v.y -= 9.8 * dt; o.position.addScaledVector(q.v, dt); o.rotation.x += q.w.x * dt; o.rotation.y += q.w.y * dt; o.rotation.z += q.w.z * dt;
        if (o.position.y < q.ground) { o.position.y = q.ground; if (q.v.y < -0.4 && q.b < 4) { q.b++; if (q.onBounce) q.onBounce(q.b, -q.v.y); } q.v.y = Math.abs(q.v.y) * 0.32; q.v.x *= 0.45; q.v.z *= 0.45; q.w.multiplyScalar(0.45);
          if (Math.abs(q.v.y) < 0.15) { q.v.set(0, 0, 0); q.w.multiplyScalar(0.2); o.rotation.x = Math.PI / 2; } }
        if (q.hot && o.material.emissive) { const h = Math.max(0, 1 - q.t / 0.25); o.material.emissive.setRGB(1.0 * h, 0.35 * h, 0.05 * h); }
        if (u > 0.85 && o.material.transparent !== true) { o.material.transparent = true; } if (o.material.transparent) o.material.opacity = Math.max(0, (1 - u) / 0.15); }
      if (u >= 1) { o.removeFromParent(); if (o.material && o.material !== hull && o.material !== brass) o.material.dispose(); P.splice(i, 1); } }
    for (const d of DEC) { d.t += dt; if (d.t > 25) d.m.material.opacity = Math.max(0, 1 - (d.t - 25) / 5); }
  }
  return { muzzle, smoke, wisp, spark: spk, shell, impact, decal, tick, P, DEC };
}
