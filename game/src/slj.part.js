// Sleeping Joe (mythic void sniper) - Armory Inspector viewer code. Spliced into main.js by build.mjs (target 'slj').
// Parts come from the baked mythic GLB (blender/build_slj.py): Receiver is the parent of every other part.
// ---------------------------------------------------------------- state
const S = { bolt: 0, trigger: 0, mag: 0, magFall: 0, coil: 0, coilV: 0, pulse: 0, charge: 0, sightOff: 0, explode: 0, lift: 0,
  kick: 0, kickV: 0, thrust: 0, iyaw: 0, ipitch: 0, iroll: 0 };
const CAP = 5;
const G = { rounds: CAP, chamber: 'live', magIn: true, charged: false, scope: false, exploded: false, busy: false, sound: true, shots: 0 };
const P = {};
const pickables = [];
const rig = new THREE.Group(); scene.add(rig);
const PIVOT = V3(0, -0.02, 0), OFFSET = V3(0, 0.06, 0);
rig.position.copy(OFFSET).add(PIVOT);
camera.position.set(1.45, 0.3, -1.75);
controls.minDistance = 0.25; controls.maxDistance = 5.0;
key.position.set(1.0, 1.8, -1.4);
Object.assign(key.shadow.camera, { left: -1.2, right: 1.2, top: 1.2, bottom: -1.2, far: 6 }); key.shadow.camera.updateProjectionMatrix();
const FLOOR_R = 1.4; floor.scale.setScalar(FLOOR_R / 0.62); ring.scale.setScalar(FLOOR_R / 0.62);
flashLight.distance = 3.5; flashLight.color.set(0x8a70ff);
glassMat.color.set(0x2a8a7a); glassMat.opacity = 0.7; glassMat.metalness = 0.5;
const voidMat = new THREE.MeshBasicMaterial({ color: 0x8a78ff, toneMapped: false });
const coreMat = new THREE.MeshBasicMaterial({ color: 0x9a8cff, toneMapped: false });
const VOID = new THREE.Color(0x8a78ff), HOT = new THREE.Color(0xe6e0ff);

//@@SPLIT
// ---------------------------------------------------------------- effects: casings, violet flash, smoke
const flying = []; let flyIdx = 0, model = null, muzzleLocal = V3(0, 0, 0);
const caseGeo = new THREE.CylinderGeometry(0.0068, 0.0068, 0.062, 14, 1); caseGeo.rotateZ(Math.PI / 2);
const caseMat = new THREE.MeshStandardMaterial({ color: 0xb88a3c, metalness: 1, roughness: 0.28 });
for (let i = 0; i < 16; i++) { const m = new THREE.Mesh(caseGeo, caseMat); m.visible = false; m.castShadow = true; scene.add(m); flying.push({ m, v: V3(0, 0, 0), w: V3(0, 0, 0), life: 0 }); }
function eject() {
  const c = flying[flyIdx++ % flying.length];
  (P.RecoilBolt || P.Receiver || P.Frame || rig).localToWorld(c.m.position.set(-0.02, 0.0, 0.03));
  const q = rig.getWorldQuaternion(new THREE.Quaternion());
  c.v.set(-0.3 + Math.random() * 0.3, 1.1 + Math.random() * 0.4, 1.1 + Math.random() * 0.4).applyQuaternion(q);
  c.w.set(Math.random() * 6 - 3, 6 + Math.random() * 8, Math.random() * 6 - 3);
  c.life = 5; c.m.visible = true; c.m.quaternion.copy(q); c.m.scale.setScalar(1);
}
function stepFlying(dt) {
  for (const c of flying) {
    if (!c.m.visible) continue;
    c.life -= dt; if (c.life <= 0) { c.m.visible = false; continue; }
    c.v.y -= 9.81 * dt; c.m.position.addScaledVector(c.v, dt);
    c.m.rotateX(c.w.x * dt); c.m.rotateY(c.w.y * dt); c.m.rotateZ(c.w.z * dt);
    const fl = GROUND + 0.007;
    if (c.m.position.y < fl && Math.hypot(c.m.position.x, c.m.position.z) < FLOOR_R) {
      c.m.position.y = fl;
      if (c.v.y < -0.35) { SFX.casing(); c.v.y *= -0.36; c.v.x *= 0.6; c.v.z *= 0.6; c.w.multiplyScalar(0.5); }
      else { c.v.set(c.v.x * 0.9, 0, c.v.z * 0.9); c.w.multiplyScalar(0.85); }
    }
    if (c.life < 0.5) c.m.scale.setScalar(c.life / 0.5);
  }
}
function radialTex(stops) {
  const cv = document.createElement('canvas'); cv.width = cv.height = 128; const x = cv.getContext('2d');
  const g = x.createRadialGradient(64, 64, 0, 64, 64, 64); stops.forEach(([o, c]) => g.addColorStop(o, c));
  x.fillStyle = g; x.fillRect(0, 0, 128, 128); const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t;
}
const flash = new THREE.Sprite(new THREE.SpriteMaterial({ map: radialTex([[0, 'rgba(240,235,255,1)'], [0.25, 'rgba(170,140,255,0.9)'], [0.6, 'rgba(110,60,255,0.3)'], [1, 'rgba(80,30,255,0)']]), blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
flash.visible = false; scene.add(flash); let flashT = 0;
const smokeTex = radialTex([[0, 'rgba(200,190,230,0.55)'], [0.5, 'rgba(150,140,190,0.22)'], [1, 'rgba(140,130,170,0)']]);
const smokes = [];
for (let i = 0; i < 28; i++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: smokeTex, depthWrite: false, transparent: true, opacity: 0 })); s.visible = false; scene.add(s); smokes.push({ s, v: V3(0, 0, 0), life: 0, max: 1 }); }
let smokeIdx = 0;
function muzzleFx() {
  const p = model.localToWorld(muzzleLocal.clone()); const dir = V3(1, 0, 0).applyQuaternion(rig.getWorldQuaternion(new THREE.Quaternion()));
  flash.position.copy(p).addScaledVector(dir, 0.05); flash.scale.setScalar(0.55);
  flash.material.rotation = Math.random() * 6.28; flash.visible = true; flashT = 0.09;
  flashLight.position.copy(p); flashLight.intensity = 6;
  for (let i = 0; i < 14; i++) {
    const k = smokes[smokeIdx++ % smokes.length]; k.s.position.copy(p); k.s.visible = true; k.life = k.max = 0.9 + Math.random() * 0.8;
    // brake windows vent sideways: half the puffs go left/right
    const side = i % 3 === 0 ? 0 : (i % 3 === 1 ? 1 : -1);
    k.v.copy(dir).multiplyScalar(side ? 0.08 : 0.3 + Math.random() * 0.4).add(V3((Math.random() - 0.5) * 0.08, 0.05 + Math.random() * 0.08, side * (0.35 + Math.random() * 0.2)).applyQuaternion(rig.quaternion));
    k.s.scale.setScalar(0.025);
  }
}
function stepFx(dt) {
  if (flashT > 0) { flashT -= dt; if (flashT <= 0) { flash.visible = false; flashLight.intensity = 0; } }
  for (const k of smokes) {
    if (!k.s.visible) continue; k.life -= dt; if (k.life <= 0) { k.s.visible = false; continue; }
    k.s.position.addScaledVector(k.v, dt); k.v.multiplyScalar(1 - 2.2 * dt); k.v.y += 0.05 * dt;
    const a = k.life / k.max; k.s.material.opacity = 0.5 * a; k.s.scale.setScalar(0.025 + 0.17 * (1 - a));
  }
}

// ---------------------------------------------------------------- pose
const EX = { // exploded offsets (x, y, z) in parent space
  Receiver: [0, 0, 0], Barrel: [0.3, 0.0, 0], Fore: [0.15, -0.06, 0], RecoilBolt: [0.0, 0.05, -0.16], Optic: [0, 0.17, 0], SpinCoil: [0, 0.17, 0],
  PulseCore: [0, 0.17, 0], GlowLens: [0, 0.17, 0], Mag: [0, -0.17, 0], Trigger: [0, -0.13, -0.04], Lower: [0, -0.1, 0], Grip: [-0.04, -0.14, 0], Stock: [-0.22, 0, 0],
  GlowStrips: [0, 0, 0],
};
function place(n, dx, dy, dz) {
  const o = P[n]; if (!o) return; const r = o.userData.rest, e = EX[n], k = E.io(Math.min(Math.max(S.explode, 0), 1));
  o.position.set(r.x + dx + e[0] * k, r.y + dy + e[1] * k, r.z + dz + e[2] * k);
}
function pose() {
  for (const n of ['Receiver', 'Barrel', 'Fore', 'Optic', 'GlowLens', 'Lower', 'Grip', 'Stock']) place(n, 0, 0, 0);
  place('RecoilBolt', -0.07 * S.bolt, 0, 0);
  place('Trigger', 0, 0, 0); if (P.Trigger) P.Trigger.rotation.z = -0.32 * S.trigger;
  const md = 0.2 * S.mag, mf = S.magFall;
  place('Mag', 0.04 * mf, -md - 0.6 * mf * mf, 0); P.Mag.rotation.z = 1.1 * mf;
  place('SpinCoil', 0, 0, 0); P.SpinCoil.rotation.x = S.coil;
  place('PulseCore', 0, 0, 0); P.PulseCore.scale.setScalar(1 + 0.12 * S.pulse);
  coreMat.color.copy(VOID).lerp(HOT, Math.min(1, 0.85 * S.pulse + 0.5 * S.charge));
  voidMat.color.copy(VOID).lerp(HOT, Math.min(1, 0.4 * S.pulse + 0.35 * S.charge));
  if (P.GlowStrips) P.GlowStrips.visible = S.explode < 0.03;
  rig.rotation.set(S.ipitch, S.iyaw, S.iroll + S.kick * 0.05 + S.thrust * 0.1, 'YXZ');
  rig.position.set(OFFSET.x + PIVOT.x - S.kick * 0.035 - S.thrust * 0.24, OFFSET.y + PIVOT.y + S.kick * 0.004 + S.lift * 0.42 + S.thrust * 0.02, 0);
}

// ---------------------------------------------------------------- actions
function locked(fn) {
  return async (...a) => { if (G.busy) return; G.busy = true; try { await fn(...a); } finally { G.busy = false; hud(); } };
}
function boom() {
  // layered: crack transient + body + long tail + void sweetener (rising FM-ish whine)
  noise(0.04, { f: 5200, q: 1.2, gain: 0.9 });
  noise(0.5, { type: 'lowpass', f: 3200, gain: 2.2 }); noise(1.7, { type: 'lowpass', f: 380, gain: 1.2, at: 0.01 }); tone(150, 30, 0.5, { gain: 1.2 });
  tone(420, 1400, 0.35, { type: 'sawtooth', gain: 0.05, at: 0.02 }); tone(1900, 300, 0.6, { type: 'triangle', gain: 0.06, at: 0.05 });
  noise(1.0, { type: 'bandpass', f: 1600, q: 0.6, gain: 0.22, at: 0.14 });
}
function spinCoil(v) { S.coilV += v; }
async function shot() {
  if (G.exploded || G.chamber !== 'live') { SFX.dry(); await to('trigger', 1, 0.05, E.out); await to('trigger', 0, 0.1); return false; }
  await to('trigger', 1, 0.05, E.out);
  G.chamber = 'spent'; G.shots++; boom(); muzzleFx(); S.kickV += 70 + (G.charged ? 25 : 0); spinCoil(G.charged ? 48 : 26); hud();
  S.pulse = 1; to('pulse', 0, 0.7, E.out);
  if (G.charged) { G.charged = false; to('charge', 0, 0.4); }
  await to('trigger', 0, 0.16); return true;
}
async function cycleBolt(k = 1) {
  if (G.exploded) return;
  SFX.tick(0.5); SFX.slideBack(); await to('bolt', 1, 0.2 * k, E.out);
  if (G.chamber !== 'empty') eject();
  if (G.magIn && G.rounds > 0) { G.rounds--; G.chamber = 'live'; } else G.chamber = 'empty';
  hud(); await wait(0.06 * k);
  SFX.slideFwd(); await to('bolt', 0, 0.16 * k, E.in); SFX.clack(); S.kickV += 5;
}
const fire = locked(shot);
const fireCycle = locked(async () => { if (await shot()) { await wait(0.35); await cycleBolt(); } });
const rapid = locked(async () => { while (await shot()) { await wait(0.15); await cycleBolt(0.65); } });
const rack = locked(() => cycleBolt());
async function magOut() {
  SFX.tick(0.35); SFX.magOut(); await to('mag', 1, 0.24, E.in);
  await to('magFall', 1, 0.5, E.lin); P.Mag.visible = false; G.magIn = false;
}
async function magIn() {
  S.magFall = 0; S.mag = 1.3; P.Mag.visible = true; G.rounds = CAP;
  await to('mag', 0.1, 0.3, E.out); await wait(0.05);
  SFX.magIn(); await to('mag', 0, 0.07, E.in); S.kickV += 6; G.magIn = true;
}
const magToggle = locked(async () => { if (!G.exploded) await (G.magIn ? magOut() : magIn()); });
const reload = locked(async () => {
  if (G.exploded) return;
  if (G.magIn) { await magOut(); await wait(0.1); }
  await magIn(); await wait(0.15);
  if (G.chamber !== 'live') await cycleBolt();
});
const charge = locked(async () => {
  if (G.exploded || G.charged) return;
  tone(160, 900, 1.1, { type: 'sawtooth', gain: 0.05 }); tone(80, 320, 1.1, { gain: 0.25 });
  spinCoil(14); await to('charge', 1, 1.1, E.in); spinCoil(10); G.charged = true; SFX.tick(0.5);
});
let freeCam = null;
function scopeView() {
  G.scope = !G.scope; SFX.tick(0.3);
  if (G.scope) freeCam = { p: camera.position.clone(), t: controls.target.clone() };
  const from = camera.position.clone(), t0 = controls.target.clone();
  const eye = P.Optic ? P.Optic.localToWorld(V3(-0.42, 0.045, 0)) : V3(0, 0.2, 0);
  const dst = G.scope ? eye : freeCam.p, t1 = G.scope ? model.localToWorld(V3(2.5, 0.05, 0)) : freeCam.t;
  const o = { k: 0 }; to('k', 1, 0.7, E.io, o);
  tweens.add({ t: 0, dur: 0.7, res() {}, fn() { camera.position.lerpVectors(from, dst, o.k); controls.target.lerpVectors(t0, t1, o.k); } });
  hud();
}
const strike = locked(async () => {
  if (G.exploded) return;
  await to('thrust', -0.3, 0.2, E.io); SFX.whoosh(); await to('thrust', 1, 0.1, E.out); noise(0.12, { type: 'lowpass', f: 300, gain: 0.9 }); await wait(0.08); await to('thrust', 0, 0.35, E.io);
});
const inspect = locked(async () => {
  SFX.whoosh(); to('lift', 1, 0.5);
  await Promise.all([to('iyaw', -0.9, 0.6), to('iroll', 0.35, 0.6), to('ipitch', 0.15, 0.6)]); await wait(0.5);
  await Promise.all([to('iyaw', 0.0, 0.5), to('ipitch', -0.95, 0.6), to('iroll', 0, 0.5)]); await wait(0.5);
  SFX.whoosh();
  await Promise.all([to('iyaw', Math.PI + 0.7, 0.8), to('ipitch', 0.1, 0.7), to('iroll', -0.3, 0.8)]); await wait(0.6);
  await Promise.all([to('iyaw', Math.PI * 2, 0.7), to('ipitch', 0, 0.6), to('iroll', 0, 0.7), to('lift', 0, 0.7)]); S.iyaw = 0;
});
const spin = locked(async () => { SFX.whoosh(); await to('ipitch', Math.PI * 2, 0.9, E.io); S.ipitch = 0; S.kickV += 8; SFX.tick(0.4); });
const explode = locked(async () => {
  G.exploded = !G.exploded; SFX.whoosh();
  $('#labels').classList.toggle('on', G.exploded);
  await to('explode', G.exploded ? 1 : 0, 0.9, E.lin); if (!G.exploded) SFX.clack();
});
const coilSpin = locked(async () => { spinCoil(30); SFX.whoosh(); S.pulse = 0.6; await to('pulse', 0, 0.6, E.out); });

const ACTIONS = [
  ['FIRE', 'Fire', 'F', fire], ['FIRE', 'Fire + cycle bolt', 'G', fireCycle], ['FIRE', 'Rapid fire', 'H', rapid], ['FIRE', 'Charge void cells', 'C', charge],
  ['HANDLING', 'Cycle bolt', 'R', rack], ['HANDLING', 'Magazine out / in', 'M', magToggle], ['HANDLING', 'Full reload', 'T', reload], ['HANDLING', 'Butt strike', 'V', strike],
  ['SCOPE', 'Scope view', 'A', scopeView], ['SCOPE', 'Spin core cage', 'O', coilSpin],
  ['SHOWCASE', 'Inspect', 'I', inspect], ['SHOWCASE', 'Barrel roll', 'J', spin], ['SHOWCASE', 'Exploded view', 'X', explode],
];
const PART = {
  Receiver: ['Engraved receiver', 'click: inspect', inspect], Barrel: ['Barrel + twin-window brake', 'click: fire', fire],
  Fore: ['Walnut forend + barrel band', 'click: barrel roll', spin], RecoilBolt: ['Ribbed bolt', 'click: cycle', rack],
  Optic: ['Void scope + rangefinder', 'click: scope view', scopeView], SpinCoil: ['Brass core cage', 'click: spin', coilSpin],
  PulseCore: ['Void cells', 'click: charge', charge], GlowLens: ['Objective lens', 'click: scope view', scopeView],
  Mag: ['5-round magazine', 'click: drop / insert', magToggle], Trigger: ['Trigger', 'click: fire', fire], Lower: ['Ring trigger guard', 'click: fire', fire],
  Grip: ['Walnut grip', 'click: inspect', inspect], Stock: ['Skeleton stock + folding butt', 'click: butt strike', strike],
  GlowStrips: ['Void conduits', 'click: charge', charge],
};

// ---------------------------------------------------------------- UI
const panel = $('#actions'); let lastGroup = '';
for (const [grp, label, k, fn] of ACTIONS) {
  if (grp !== lastGroup) { const h = document.createElement('h3'); h.textContent = grp; panel.appendChild(h); lastGroup = grp; }
  const b = document.createElement('button'); b.innerHTML = `<span>${label}</span><kbd>${k}</kbd>`;
  b.onclick = () => { b.blur(); fn(); }; panel.appendChild(b);
}
addEventListener('keydown', (e) => {
  if (e.repeat || e.ctrlKey || e.metaKey || e.altKey) return;
  const a = ACTIONS.find((x) => x[2] === e.key.toUpperCase()); if (a) { a[3](); e.preventDefault(); }
  if (e.key === ' ') { toggle('rotate'); e.preventDefault(); }
});
function hud() {
  $('#ammo').textContent = `${G.magIn ? G.rounds : '-'}+${G.chamber === 'live' ? 1 : 0}`;
  const st = [G.exploded ? 'FIELD-STRIPPED' : { live: 'CHAMBER LOADED', spent: 'SPENT CASE — CYCLE BOLT', empty: 'CHAMBER EMPTY' }[G.chamber],
    G.charged ? 'VOID CELLS CHARGED' : 'CELLS IDLE', G.magIn ? 'MAG SEATED' : 'NO MAG', G.scope ? 'SCOPE VIEW' : 'FREE VIEW'];
  $('#status').innerHTML = st.map((s) => `<i>${s}</i>`).join('');
  $('#shots').textContent = `ROUNDS FIRED ${String(G.shots).padStart(3, '0')}`;
}
const VIEWS = { '3/4': [1.45, 0.3, -1.75], Left: [0, 0.02, -2.5], Right: [0, 0.04, 2.5], Front: [2.2, 0.12, -0.2], Rear: [-2.1, 0.35, -0.4], Top: [0.04, 2.5, -0.04], Scope: [-0.9, 0.22, -0.35] };
for (const [n, p] of Object.entries(VIEWS)) {
  const b = document.createElement('button'); b.textContent = n; $('#views').appendChild(b);
  b.onclick = () => {
    const from = camera.position.clone(), tgt0 = controls.target.clone(), dst = V3(...p); const o = { k: 0 };
    to('k', 1, 0.7, E.io, o); tweens.add({ t: 0, dur: 0.7, res() {}, fn() { camera.position.lerpVectors(from, dst, o.k); controls.target.lerpVectors(tgt0, V3(0, 0, 0), o.k); } });
  };
}
const OPT = { rotate: false, perf: false };
function toggle(k) {
  OPT[k] = !OPT[k]; document.querySelector(`[data-opt=${k}]`)?.classList.toggle('on', OPT[k]);
  if (k === 'rotate') controls.autoRotate = OPT.rotate;
  if (k === 'perf') { renderer.shadowMap.enabled = !OPT.perf; key.castShadow = !OPT.perf; resize(); }
  if (k === 'sound') G.sound = !OPT.sound;
}
document.querySelectorAll('[data-opt]').forEach((b) => (b.onclick = () => toggle(b.dataset.opt)));

// picking
const ray = new THREE.Raycaster(), mouse = new THREE.Vector2(); let hover = null, downAt = null;
const tip = $('#tip');
function pick(ev) {
  const r = canvas.getBoundingClientRect();
  mouse.set(((ev.clientX - r.left) / r.width) * 2 - 1, -((ev.clientY - r.top) / r.height) * 2 + 1);
  ray.setFromCamera(mouse, camera);
  const h = ray.intersectObjects(pickables, false).find((x) => x.object.visible && x.object.parent.visible);
  return h ? h.object.userData.part : null;
}
function setHover(p) {
  if (p === hover) return; hover = p;
  for (const m of pickables) { if (!m.material.emissive) continue; const on = p && m.userData.part === p; m.material.emissive.setRGB(on ? 0.07 : 0, on ? 0.05 : 0, on ? 0.12 : 0); }
  canvas.style.cursor = p ? 'pointer' : 'grab';
  tip.classList.toggle('on', !!p); if (p) tip.innerHTML = `<b>${PART[p][0]}</b><span>${PART[p][1]}</span>`;
}
canvas.addEventListener('pointermove', (e) => { if (e.buttons) { setHover(null); return; } setHover(pick(e)); tip.style.transform = `translate(${e.clientX + 16}px,${e.clientY + 14}px)`; });
canvas.addEventListener('pointerdown', (e) => { downAt = [e.clientX, e.clientY]; });
canvas.addEventListener('pointerup', (e) => {
  if (!downAt || Math.hypot(e.clientX - downAt[0], e.clientY - downAt[1]) > 5 || e.button !== 0) return;
  const p = pick(e); if (p) PART[p][2]();
});
canvas.addEventListener('pointerleave', () => setHover(null));

// exploded-view labels
const LABELS = [['Receiver', 'ENGRAVED RECEIVER', [0, -0.03, 0]], ['Barrel', 'BARREL · TWIN-WINDOW BRAKE', [0, 0.03, 0]], ['Fore', 'WALNUT FOREND · BARREL BAND', [0, -0.04, 0]],
  ['RecoilBolt', 'RIBBED BOLT', [0, 0.02, 0]], ['Optic', 'VOID SCOPE · RANGEFINDER', [0, 0.06, 0]], ['Mag', '5-RD MAGAZINE', [0, -0.05, 0]],
  ['Grip', 'WALNUT GRIP', [0, -0.06, 0]], ['Stock', 'SKELETON STOCK · FOLDING BUTT', [0, -0.05, 0]], ['Lower', 'RING GUARD', [0, -0.03, 0]]];
const labelEls = LABELS.map(([, text]) => { const d = document.createElement('div'); d.textContent = text; $('#labels').appendChild(d); return d; });
const tmp = V3(0, 0, 0), ctr = {};
function stepLabels() {
  if (S.explode < 0.02) return;
  LABELS.forEach(([n, , off], i) => {
    const el = labelEls[i]; if (!P[n]) { el.style.display = 'none'; return; }
    P[n].localToWorld(tmp.copy(ctr[n] || V3(0, 0, 0)).add(V3(...off))).project(camera);
    el.style.display = P[n].visible && tmp.z < 1 ? '' : 'none';
    el.style.transform = `translate(${(tmp.x * 0.5 + 0.5) * innerWidth}px,${(-tmp.y * 0.5 + 0.5) * innerHeight}px)`;
  });
}

// ---------------------------------------------------------------- load
function resize() {
  const w = innerWidth, h = innerHeight;
  renderer.setPixelRatio(OPT.perf ? 1 : Math.min(devicePixelRatio, 2)); renderer.setSize(w, h, false);
  camera.aspect = w / h; camera.fov = w < h ? 46 : 32;
  if (w > 820) camera.setViewOffset(w, h, -120, -10, w, h); else camera.setViewOffset(w, h, 0, 70, w, h);
  camera.updateProjectionMatrix();
}
addEventListener('resize', resize); resize();

const GROUP_OF = { Receiver: 'upper', Optic: 'upper', SpinCoil: 'upper', RecoilBolt: 'upper',
  Fore: 'lower', Barrel: 'lower', Mag: 'lower', Trigger: 'lower', Lower: 'lower', Stock: 'attach', Grip: 'attach' };
fetch(A.glb).then((r) => r.arrayBuffer()).then((buf) => new GLTFLoader().parse(buf, '', (gltf) => {
  model = gltf.scene; model.updateMatrixWorld(true);
  model.traverse((o) => { if (o.name && (o.name in PART) && !P[o.name]) P[o.name] = o; });
  // centre the gun on the turntable (model not parented yet, so world = model space), find the muzzle on the bore axis
  const bb = new THREE.Box3().setFromObject(model), c = bb.getCenter(V3(0, 0, 0));
  const bore = P.Barrel ? new THREE.Box3().setFromObject(P.Barrel).getCenter(V3(0, 0, 0)).y : c.y;
  muzzleLocal = V3(bb.max.x, bore, 0);
  model.position.copy(c).negate(); rig.add(model); model.updateMatrixWorld(true);
  model.traverse((o) => {
    if (!o.isMesh) return;
    let t = o; while (t && !(t.name in PART)) t = t.parent;
    const part = t ? t.name : 'Receiver'; o.userData.part = part;
    if (part === 'GlowStrips') { o.material = voidMat; }
    else if (part === 'PulseCore') { o.material = coreMat; pickables.push(o); }
    else if (part === 'GlowLens') { o.material = glassMat; o.renderOrder = 2; pickables.push(o); }
    else if (/^E_/.test(o.material.name)) { o.material.toneMapped = false; }   // glow parts keep their own baked-in material
    else { const mn = o.material.name; o.material = atlas[mn.startsWith('ATLAS_') ? mn.slice(6) : (GROUP_OF[part] || 'upper')].clone(); o.castShadow = true; o.receiveShadow = true; pickables.push(o); }
  });
  for (const n of Object.keys(EX)) if (P[n]) P[n].userData.rest = P[n].position.clone();
  for (const n of Object.keys(PART)) if (P[n]) { const b = new THREE.Box3().setFromObject(P[n]); if (!b.isEmpty()) ctr[n] = P[n].worldToLocal(b.getCenter(V3(0, 0, 0))); }
  G.sound = true; hud();
  $('#loading').classList.add('off');
  window.__gun = { S, G, P, ACTIONS, camera, controls, renderer };
}, (e) => { $('#loading').textContent = 'Load error: ' + e; }));

// ---------------------------------------------------------------- loop
const clock = new THREE.Clock(); let fpsT = 0, fpsN = 0;
function frame() {
  const dt = Math.min(clock.getDelta(), 0.05);
  stepTweens(dt);
  S.kickV += (-420 * S.kick - 26 * S.kickV) * dt; S.kick += S.kickV * dt;
  S.coil += S.coilV * dt; S.coilV *= Math.exp(-1.6 * dt); S.coilV += (G.charged ? 6 : 0.6) * dt * (G.charged ? 1 : 0.2);
  if (P.Receiver && P.Receiver.userData.rest) { pose(); stepLabels(); }
  stepFlying(dt); stepFx(dt); controls.update();
  renderer.render(scene, camera);
  fpsT += dt; fpsN++; if (fpsT > 0.5) { $('#fps').textContent = Math.round(fpsN / fpsT) + ' FPS · ' + renderer.info.render.triangles.toLocaleString() + ' TRIS'; fpsT = fpsN = 0; }
  requestAnimationFrame(frame);
}
frame();
