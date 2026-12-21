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

// ---- casings: lathe profiles (metres), origin pushed toward the base so the tumble pivots off-centre
function lathe(prof, k) { const g = new THREE.LatheGeometry(prof.map(([r, y]) => new THREE.Vector2(r * k, y * k)), 10); g.translate(0, -prof[prof.length - 1][1] * k * 0.32, 0); return g; }
const CASE = {
  rifle: lathe([[0, 0], [0.0062, 0], [0.0062, 0.0015], [0.0055, 0.002], [0.0057, 0.034], [0.0042, 0.039], [0.0032, 0.041], [0.0032, 0.047], [0, 0.047]], 1),
  pistol: lathe([[0, 0], [0.0049, 0], [0.0049, 0.0012], [0.0045, 0.0016], [0.0048, 0.019], [0.0046, 0.0195], [0, 0.0195]], 1),
  big: lathe([[0, 0], [0.0075, 0], [0.0075, 0.002], [0.0068, 0.0026], [0.007, 0.05], [0.0052, 0.058], [0.0042, 0.06], [0.0042, 0.068], [0, 0.068]], 1),
  shell: lathe([[0, 0], [0.0112, 0], [0.0112, 0.0016], [0.0104, 0.0022], [0.0104, 0.066], [0.0096, 0.07], [0, 0.07]], 1),
};
const brass = new THREE.MeshStandardMaterial({ color: 0xc9a040, metalness: 1, roughness: 0.28, emissive: 0x000000 });
const hull = new THREE.MeshStandardMaterial({ color: 0xa82418, metalness: 0.1, roughness: 0.55 });

export function createGunFX(opts = {}) {
  const P = [], lights = new Map(), DEC = [], RAY = new THREE.Raycaster();
  const addP = (o) => { P.push(o); return o; };
  const light = (scene) => { if (!lights.has(scene)) { const L = new THREE.PointLight(0xffb060, 0, 7, 2); scene.add(L); lights.set(scene, { L, t: 0 }); } return lights.get(scene); };
  const sprite = (scene, tex, col, blend, op) => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, color: col, blending: blend, transparent: true, depthWrite: false, opacity: op, toneMapped: blend !== THREE.AdditiveBlending })); s.frustumCulled = false; s.renderOrder = 6; scene.add(s); return s; };
  const plane = new THREE.PlaneGeometry(1, 1).translate(0, 0.5, 0);
  const streakGeo = new THREE.BoxGeometry(1, 1, 1).translate(0, 0, 0.5);

  // ---------- muzzle flash: pos (world of that scene), dir (unit bore), k = size (m), col tint, fp = first person scene
  function muzzle(scene, pos, dir, o = {}) {
    const k = o.k || 0.2, tint = new THREE.Color(o.col || 0xffffff), hot = new THREE.Color(0xffffff).lerp(tint, o.col ? 0.55 : 0), life = 0.034 * (o.long || 1);
    const tier = [0.75, 1, 1.3][R() * 3 | 0];
    // core star
    const s = sprite(scene, STAR[R() * 4 | 0], hot, THREE.AdditiveBlending, 1); s.material.rotation = R() * 6.28; s.position.copy(pos).addScaledVector(dir, k * 0.18); s.scale.setScalar(k * tier);
    addP({ o: s, t: 0, life, kind: 'flash', s0: k * tier });
    // directional petals (crossed planes along the bore), each emitted ~60% of the time, plus one always
    const up = Math.abs(dir.y) > 0.9 ? new THREE.Vector3(1, 0, 0) : new THREE.Vector3(0, 1, 0), q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), dir);
    for (let i = 0; i < 3; i++) { if (i && R() > 0.6) continue;
      const m = new THREE.Mesh(plane, new THREE.MeshBasicMaterial({ map: PETAL[R() * 4 | 0], color: tint.clone().lerp(new THREE.Color(0xffc080), o.col ? 0.3 : 1), blending: THREE.AdditiveBlending, transparent: true, depthWrite: false, side: THREE.DoubleSide, toneMapped: false }));
      const L = k * rr(1.6, 2.6) * tier, W = k * rr(0.45, 0.7) * tier; m.scale.set(W, L, 1); m.position.copy(pos); m.quaternion.copy(q).multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), i * Math.PI / 3 + R()));
      m.frustumCulled = false; m.renderOrder = 6; scene.add(m); addP({ o: m, t: 0, life: life * 1.15, kind: 'flash' }); }
    // side vents (muzzle brakes / energy fins): two short petals out sideways
    if (o.brake) for (const sg of [1, -1]) { const side = new THREE.Vector3().crossVectors(dir, up).normalize().multiplyScalar(sg);
      const m = new THREE.Mesh(plane, new THREE.MeshBasicMaterial({ map: PETAL[R() * 4 | 0], color: 0xffb070, blending: THREE.AdditiveBlending, transparent: true, depthWrite: false, side: THREE.DoubleSide, toneMapped: false }));
      m.scale.set(k * 0.35, k * rr(0.7, 1.1), 1); m.position.copy(pos).addScaledVector(dir, -k * 0.1); m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), side.addScaledVector(dir, 0.35).normalize()); m.frustumCulled = false; scene.add(m); addP({ o: m, t: 0, life, kind: 'flash' }); }
    // intermediate reddish disc a little ahead of the muzzle
    const d = sprite(scene, STAR[0], new THREE.Color(0xff6a2a).lerp(tint, o.col ? 0.5 : 0), THREE.AdditiveBlending, 0.6); d.position.copy(pos).addScaledVector(dir, k * 0.9 * tier); d.scale.setScalar(k * 0.55); d.material.rotation = R() * 6;
    addP({ o: d, t: 0, life: life * 1.4, kind: 'flash', s0: k * 0.55 });
    // light pulse (2 frames)
    const Ls = light(scene); Ls.L.position.copy(pos).addScaledVector(dir, k * 0.4); Ls.L.color.copy(tint.clone().lerp(new THREE.Color(0xffa850), o.col ? 0.25 : 1)); Ls.L.intensity = (o.fp ? 6 : 30) * k * 5; Ls.t = life * 1.3; Ls.i0 = Ls.L.intensity;
    // forward sparks (few, quick)
    for (let i = 0; i < (o.sparks ?? 4); i++) spk(scene, pos, dir.clone().multiplyScalar(rr(6, 14)).add(new THREE.Vector3(rr(-1, 1), rr(-1, 1), rr(-1, 1)).multiplyScalar(2)), o.sparkCol || 0xffb050, rr(0.05, 0.12), k * 0.08, 0.5);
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
    const geo = CASE[kind] || CASE.rifle, mats = kind === 'shell' ? [hull] : [brass.clone()];
    const m = new THREE.Mesh(geo, mats[0]); m.castShadow = false; m.position.copy(pos); m.rotation.set(R() * 6, R() * 6, R() * 6); scene.add(m);
    if (kind === 'shell') { const base = new THREE.Mesh(new THREE.CylinderGeometry(0.0113, 0.0113, 0.016, 10).translate(0, -0.07 * 0.32 + 0.008, 0), brass); m.add(base); }
    const v = right.clone().multiplyScalar(rr(1.6, 2.6) * (o.pow || 1)).addScaledVector(up, rr(1.2, 2.2)).addScaledVector(back, rr(0.2, 0.7));
    addP({ o: m, t: 0, life: o.life || 5, kind: 'shell', v, w: new THREE.Vector3(rr(-30, 30), rr(-8, 8), rr(-30, 30)), hot: kind !== 'shell', ground: o.ground ?? 0.012, onBounce: o.onBounce, b: 0 });
  }
  // ---------- impact
  function impact(scene, p, n, surface = 'concrete', o = {}) {
    const S = SURF[surface] || SURF.concrete, k = o.k || 1;
    // 1-frame pop
    const pop = sprite(scene, STAR[R() * 4 | 0], new THREE.Color(surface === 'metal' ? 0xfff0d0 : 0xffd8a0), THREE.AdditiveBlending, 0.9); pop.position.copy(p).addScaledVector(n, 0.01); pop.scale.setScalar(rr(0.05, 0.09) * k); pop.material.rotation = R() * 6;
    addP({ o: pop, t: 0, life: 0.035, kind: 'flash', s0: pop.scale.x });
    // dust puff: a fast inner puff + a slower secondary cloud
    for (let i = 0; i < 3; i++) { const s = sprite(scene, SMOKE[R() * 3 | 0], new THREE.Color(S.dust), THREE.NormalBlending, 0); s.position.copy(p).addScaledVector(n, 0.02); s.material.rotation = R() * 6;
      addP({ o: s, t: -i * 0.04, life: rr(0.5, 1.1) * (i ? 1.4 : 1), kind: 'smoke', v: n.clone().multiplyScalar(rr(0.6, 1.6) / (i + 1)).add(new THREE.Vector3(rr(-0.2, 0.2), rr(0, 0.25), rr(-0.2, 0.2))), s0: 0.04 * k, s1: rr(0.22, 0.42) * k * (i ? 1.3 : 1), op: (surface === 'metal' ? 0.25 : 0.5) * (i ? 0.6 : 1), drag: 3 }); }
    // debris chips
    for (let i = 0; i < S.chips * k; i++) { const sz = rr(0.004, 0.012) * k, c = new THREE.Mesh(new THREE.BoxGeometry(sz, sz, sz * S.chipL * rr(0.6, 1.4)), new THREE.MeshStandardMaterial({ color: new THREE.Color(S.chip).multiplyScalar(rr(0.7, 1.2)), roughness: 0.9 }));
      c.position.copy(p).addScaledVector(n, 0.01); c.rotation.set(R() * 6, R() * 6, R() * 6); c.castShadow = false; scene.add(c);
      addP({ o: c, t: 0, life: rr(1.5, 3), kind: 'shell', v: n.clone().multiplyScalar(rr(1.5, 4)).add(new THREE.Vector3(rr(-1.5, 1.5), rr(0.5, 2.5), rr(-1.5, 1.5))), w: new THREE.Vector3(rr(-25, 25), rr(-25, 25), rr(-25, 25)), ground: 0.004, b: 0 }); }
    // sparks: metal sprays, other surfaces barely
    const ns = (o.sparks ?? S.sparks) | 0;
    for (let i = 0; i < ns; i++) spk(scene, p, n.clone().multiplyScalar(rr(2, 6)).add(new THREE.Vector3(rr(-1, 1), rr(-0.2, 1.4), rr(-1, 1)).multiplyScalar(rr(2, 4))), i % 4 ? (o.sparkCol || 0xffc060) : 0xfff2d0, rr(0.12, 0.32), 0.003, 1);
    // decal on the hit object
    if (o.obj) decal(o.obj, p, n, surface, k);
  }
  function decal(obj, p, n, surface, k) {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshStandardMaterial({ map: DECAL[surface] || DECAL.concrete, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4, roughness: 0.9 }));
    const s = rr(0.035, 0.055) * k; m.scale.set(s, s, 1); m.position.copy(p).addScaledVector(n, 0.002); m.lookAt(p.clone().add(n)); m.rotateZ(R() * 6);
    obj.updateMatrixWorld(); obj.attach(m); DEC.push({ m, t: 0 }); if (DEC.length > 90) { const d = DEC.shift(); d.m.removeFromParent(); d.m.material.dispose(); }
  }

  const tmpV = new THREE.Vector3();
  function tick(dt, cam) {
    for (const [sc, Ls] of lights) { if (Ls.t > 0) { Ls.t -= dt; Ls.L.intensity = Ls.t > 0 ? Ls.i0 * Math.min(1, Ls.t / 0.02) : 0; } }
    for (let i = P.length - 1; i >= 0; i--) { const q = P[i]; q.t += dt; if (q.t < 0) continue; const u = q.t / q.life, o = q.o;
      if (q.kind === 'flash') { o.visible = true; if (o.material.opacity !== undefined) o.material.opacity = 1 - u * u; if (q.s0) o.scale.setScalar(q.s0 * (1 + 0.35 * u)); }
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
