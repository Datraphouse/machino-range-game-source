// Assault-rifle-specific viewer code. build.mjs splices this between the shared engine sections of main.js.
// ---------------------------------------------------------------- state
const S = { bolt: 0, trigger: 0, sel: 1, mag: 0, magFall: 0, sightOff: 0, sightFall: 0, explode: 0, lift: 0,
  kick: 0, kickV: 0, thrust: 0, iyaw: 0, ipitch: 0, iroll: 0 };
const CAP = 20;
const G = { rounds: CAP, chambered: true, magIn: true, locked: false, mode: 1, sight: true, dot: 2, exploded: false, busy: false, sound: true, shots: 0 };
const P = {};
const pickables = [];
const rig = new THREE.Group(); scene.add(rig);
const PIVOT = V3(0.19, -0.03, 0), OFFSET = V3(-0.19, 0.07, 0);
rig.position.copy(OFFSET).add(PIVOT);
camera.position.set(1.3, 0.22, -1.65);
controls.minDistance = 0.3; controls.maxDistance = 4.5;
key.position.set(1.0, 1.8, -1.4);
Object.assign(key.shadow.camera, { left: -1.0, right: 1.0, top: 1.0, bottom: -1.0, far: 6 }); key.shadow.camera.updateProjectionMatrix();
const FLOOR_R = 1.3; floor.scale.setScalar(FLOOR_R / 0.62); ring.scale.setScalar(FLOOR_R / 0.62);
flashLight.distance = 3;
glassMat.color.set(0xd8a830); glassMat.opacity = 0.36;
const ledMat = new THREE.MeshBasicMaterial({ color: 0xffc21a, toneMapped: false });

//@@SPLIT
// ---------------------------------------------------------------- effects: casings, flash, smoke
const flying = []; let flyIdx = 0, model = null;
function eject() {
  const c = flying[flyIdx++ % flying.length];
  P.Receiver.localToWorld(c.m.position.set(0.15, 0.012, 0.02));
  const q = rig.getWorldQuaternion(new THREE.Quaternion());
  c.v.set(-0.3 + Math.random() * 0.4, 1.3 + Math.random() * 0.5, 1.6 + Math.random() * 0.6).applyQuaternion(q);
  c.w.set(Math.random() * 20 - 10, Math.random() * 20 - 10, 20 + Math.random() * 15);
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
const flash = new THREE.Sprite(new THREE.SpriteMaterial({ map: radialTex([[0, 'rgba(255,250,220,1)'], [0.25, 'rgba(255,190,90,0.9)'], [0.6, 'rgba(255,90,20,0.25)'], [1, 'rgba(255,60,0,0)']]), blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
flash.visible = false; scene.add(flash); let flashT = 0;
const smokeTex = radialTex([[0, 'rgba(210,210,210,0.55)'], [0.5, 'rgba(170,170,170,0.22)'], [1, 'rgba(150,150,150,0)']]);
const smokes = [];
for (let i = 0; i < 28; i++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: smokeTex, depthWrite: false, transparent: true, opacity: 0 })); s.visible = false; scene.add(s); smokes.push({ s, v: V3(0, 0, 0), life: 0, max: 1 }); }
let smokeIdx = 0;
function muzzleFx() {
  const p = model.localToWorld(V3(0.656, 0.008, 0)); const dir = V3(1, 0, 0).applyQuaternion(rig.getWorldQuaternion(new THREE.Quaternion()));
  flash.position.copy(p).addScaledVector(dir, 0.04); flash.scale.setScalar(0.3 + Math.random() * 0.08);
  flash.material.rotation = Math.random() * 6.28; flash.visible = true; flashT = 0.05;
  flashLight.position.copy(p); flashLight.intensity = 3;
  for (let i = 0; i < 4; i++) {
    const k = smokes[smokeIdx++ % smokes.length]; k.s.position.copy(p); k.s.visible = true; k.life = k.max = 0.9 + Math.random() * 0.8;
    k.v.copy(dir).multiplyScalar(0.2 + Math.random() * 0.45).add(V3((Math.random() - 0.5) * 0.1, 0.05 + Math.random() * 0.08, (Math.random() - 0.5) * 0.1));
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
const EX = { // exploded offsets (x, y, z)
  Receiver: [0, 0, 0], Handguard: [0.1, -0.1, 0], Barrel: [0.2, 0.07, 0], Bolt: [-0.03, 0.13, 0], Magazine: [0.03, -0.14, 0],
  Grip: [-0.07, -0.1, 0], Stock: [-0.15, -0.02, 0], Trigger: [0.01, -0.12, 0], Selector: [0, 0.03, -0.12], Sight: [0, 0.14, 0],
};
function place(n, dx, dy, dz) {
  const o = P[n], r = o.userData.rest, e = EX[n], k = E.io(Math.min(Math.max(S.explode, 0), 1));
  o.position.set(r.x + dx + e[0] * k, r.y + dy + e[1] * k, r.z + dz + e[2] * k);
}
function pose() {
  for (const n of ['Receiver', 'Handguard', 'Barrel', 'Grip', 'Stock']) place(n, 0, 0, 0);
  place('Bolt', -0.09 * S.bolt, 0, 0);
  place('Trigger', 0, 0, 0); P.Trigger.rotation.z = -0.3 * S.trigger;
  place('Selector', 0, 0, 0); P.Selector.rotation.z = -0.55 * S.sel;
  const md = 0.2 * S.mag, mf = S.magFall;
  place('Magazine', 0.046 * md + 0.04 * mf, -md - 0.6 * mf * mf, 0); P.Magazine.rotation.z = 1.2 * mf;
  const sf = S.sightFall;
  place('Sight', -0.05 * sf, 0.06 * S.sightOff - 0.7 * sf * sf, 0.25 * sf); P.Sight.rotation.set(2.2 * sf, 0, 1.3 * sf);
  rig.rotation.set(S.ipitch, S.iyaw, S.iroll + S.kick * 0.05 + S.thrust * 0.1, 'YXZ');
  rig.position.set(OFFSET.x + PIVOT.x - S.kick * 0.02 - S.thrust * 0.22, OFFSET.y + PIVOT.y + S.kick * 0.004 + S.lift * 0.34 + S.thrust * 0.02, 0);
}

// ---------------------------------------------------------------- actions
function locked(fn) {
  return async (...a) => { if (G.busy) return; G.busy = true; try { await fn(...a); } finally { G.busy = false; hud(); } };
}
function crack() {
  noise(0.3, { type: 'lowpass', f: 4200, gain: 1.7 }); noise(0.7, { type: 'lowpass', f: 700, gain: 0.75 }); tone(210, 45, 0.2, { gain: 0.9 });
  noise(0.05, { f: 4200, q: 3, gain: 0.35, at: 0.04 });
}
function chamberFromMag() { if (G.magIn && G.rounds > 0) { G.rounds--; G.chambered = true; } else G.chambered = false; }
async function cycle() {
  await to('bolt', 1, 0.04, E.out); eject();
  if (G.magIn && G.rounds === 0) { G.locked = true; G.chambered = false; await to('bolt', 0.92, 0.04); SFX.clack(); return; }
  chamberFromMag(); await to('bolt', 0, 0.05, E.in);
}
async function shot() {
  if (G.mode === 0) { SFX.tick(0.35); await to('trigger', 0.2, 0.05, E.out); await to('trigger', 0, 0.08); return false; }
  if (G.exploded || G.locked || !G.chambered) { SFX.dry(); await to('trigger', 1, 0.05, E.out); await to('trigger', 0, 0.1); return false; }
  if (S.trigger < 0.9) await to('trigger', 1, 0.03, E.out);
  G.chambered = false; G.shots++; crack(); muzzleFx(); S.kickV += 30; hud();
  await cycle(); hud(); return true;
}
async function string(n) { for (let i = 0; i < n; i++) { if (!(await shot())) break; } await to('trigger', 0, 0.1); }
const fire = locked(() => string(G.mode === 2 ? 5 : 1));
const burst = locked(() => string(3));
const dump = locked(async () => { if (G.mode === 0) await setMode(2); await string(CAP + 2); await shot(); });
async function releaseBolt() { SFX.slideFwd(); G.locked = false; chamberFromMag(); await to('bolt', 0, 0.08, E.in); S.kickV += 5; }
const rack = locked(async () => {
  if (G.exploded) return;
  if (G.locked) return releaseBolt();
  SFX.slideBack(); await to('bolt', 1, 0.2, E.out);
  if (G.chambered) eject();
  chamberFromMag(); hud(); await wait(0.06); SFX.slideFwd(); await to('bolt', 0, 0.09, E.in); S.kickV += 5;
});
const lockToggle = locked(async () => {
  if (G.exploded) return;
  if (G.locked) return releaseBolt();
  SFX.slideBack(); await to('bolt', 1, 0.22, E.out);
  if (G.chambered) { eject(); G.chambered = false; }
  await to('bolt', 0.92, 0.06); SFX.clack(); G.locked = true;
});
const pressCheck = locked(async () => {
  if (G.exploded || G.locked) return;
  SFX.tick(0.4); await to('bolt', 0.28, 0.35, E.io); await wait(0.6); await to('bolt', 0, 0.2, E.io); SFX.tick(0.5);
});
async function magOut() {
  SFX.tick(0.35); SFX.magOut(); await to('mag', 1, 0.22, E.in);
  await to('magFall', 1, 0.5, E.lin); P.Magazine.visible = false; G.magIn = false;
}
async function magIn() {
  S.magFall = 0; S.mag = 1.3; P.Magazine.visible = true; G.rounds = CAP;
  await to('mag', 0.1, 0.28, E.out); await wait(0.05);
  SFX.magIn(); await to('mag', 0, 0.07, E.in); S.kickV += 6; G.magIn = true;
}
const magToggle = locked(async () => { if (!G.exploded) await (G.magIn ? magOut() : magIn()); });
const reload = locked(async () => {
  if (G.exploded) return;
  if (G.magIn) { await magOut(); await wait(0.1); }
  await magIn(); await wait(0.12);
  if (G.locked) await releaseBolt();
  else if (!G.chambered) { SFX.slideBack(); await to('bolt', 1, 0.18, E.out); chamberFromMag(); SFX.slideFwd(); await to('bolt', 0, 0.09, E.in); }
});
async function setMode(m) { G.mode = m; SFX.tick(0.5); await to('sel', m, 0.1); hud(); }
const selector = locked(() => setMode((G.mode + 1) % 3));
const sightToggle = locked(async () => {
  if (G.sight) {
    SFX.tick(0.4); await to('sightOff', 1, 0.3, E.out);
    if (!G.exploded) { await to('sightFall', 1, 0.55, E.lin); P.Sight.visible = false; }
    G.sight = false;
  } else {
    S.sightFall = 0; P.Sight.visible = true; if (S.sightOff < 1) S.sightOff = 3;
    await to('sightOff', 0, 0.4, E.out); SFX.clack(); G.sight = true;
  }
});
function dotToggle() {
  G.dot = (G.dot + 1) % 4; SFX.tick(0.3); const L = [0, 0.6, 1.4, 3][G.dot];
  P.OpticDot.visible = G.dot > 0; dotMat.color.setRGB(1.0 * L, 0.55 * L, 0.08 * L); hud();
}
const strike = locked(async () => {
  if (G.exploded) return;
  await to('thrust', -0.3, 0.2, E.io); SFX.whoosh(); await to('thrust', 1, 0.1, E.out); noise(0.12, { type: 'lowpass', f: 300, gain: 0.9 }); await wait(0.08); await to('thrust', 0, 0.35, E.io);
});
const inspect = locked(async () => {
  SFX.whoosh(); to('lift', 1, 0.5);
  await Promise.all([to('iyaw', -0.9, 0.6), to('iroll', 0.35, 0.6), to('ipitch', 0.15, 0.6)]); await wait(0.5);
  await Promise.all([to('iyaw', 0.0, 0.5), to('ipitch', -1.0, 0.6), to('iroll', 0, 0.5)]); await wait(0.5);
  SFX.whoosh();
  await Promise.all([to('iyaw', Math.PI + 0.7, 0.8), to('ipitch', 0.1, 0.7), to('iroll', -0.3, 0.8)]); await wait(0.6);
  await Promise.all([to('iyaw', Math.PI * 2, 0.7), to('ipitch', 0, 0.6), to('iroll', 0, 0.7), to('lift', 0, 0.7)]); S.iyaw = 0;
});
const spin = locked(async () => { SFX.whoosh(); await to('ipitch', Math.PI * 2, 0.8, E.io); S.ipitch = 0; S.kickV += 8; SFX.tick(0.4); });
const explode = locked(async () => {
  if (G.locked) await releaseBolt();
  G.exploded = !G.exploded; SFX.whoosh();
  $('#labels').classList.toggle('on', G.exploded);
  await to('explode', G.exploded ? 1 : 0, 0.9, E.lin); if (!G.exploded) SFX.clack();
});

const ACTIONS = [
  ['FIRE', 'Fire', 'F', fire], ['FIRE', 'Burst ×3', 'G', burst], ['FIRE', 'Mag dump', 'H', dump], ['FIRE', 'Fire selector', 'S', selector],
  ['HANDLING', 'Charge bolt', 'R', rack], ['HANDLING', 'Bolt lock / release', 'L', lockToggle], ['HANDLING', 'Press check', 'C', pressCheck],
  ['HANDLING', 'Magazine out / in', 'M', magToggle], ['HANDLING', 'Full reload', 'T', reload],
  ['ATTACHMENTS', 'Sight off / on', 'D', sightToggle], ['ATTACHMENTS', 'Optic brightness', 'O', dotToggle], ['ATTACHMENTS', 'Butt strike', 'V', strike],
  ['SHOWCASE', 'Inspect', 'I', inspect], ['SHOWCASE', 'Barrel roll', 'J', spin], ['SHOWCASE', 'Exploded view', 'X', explode],
];
const PART = {
  Receiver: ['Receiver', 'click: inspect', inspect], Handguard: ['Handguard', 'click: barrel roll', spin], Barrel: ['Barrel and gas system', 'click: press check', pressCheck],
  Bolt: ['Bolt and charging handle', 'click: charge', rack], Magazine: ['20-round magazine', 'click: drop / insert', magToggle], Grip: ['Wrapped grip', 'click: fire', fire],
  Stock: ['Wooden stock', 'click: butt strike', strike], Trigger: ['Trigger', 'click: fire', fire], Selector: ['Fire selector', 'click: safe / semi / auto', selector],
  Sight: ['Reflex sight', 'click: brightness', dotToggle],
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
  $('#ammo').textContent = `${G.magIn ? String(G.rounds).padStart(2, '0') : '--'}+${G.chambered ? 1 : 0}`;
  const st = [G.exploded ? 'FIELD-STRIPPED' : G.locked ? 'BOLT LOCKED' : G.chambered ? 'CHAMBER LOADED' : 'CHAMBER EMPTY', ['SAFE', 'SEMI', 'AUTO'][G.mode],
    G.magIn ? 'MAG SEATED' : 'NO MAG', G.sight ? 'SIGHT MOUNTED' : 'IRON ONLY', ['DOT OFF', 'DOT LOW', 'DOT MED', 'DOT HIGH'][G.dot]];
  $('#status').innerHTML = st.map((s) => `<i>${s}</i>`).join('');
  $('#shots').textContent = `ROUNDS FIRED ${String(G.shots).padStart(3, '0')}`;
  const n = !G.magIn ? 0 : G.rounds > 13 ? 3 : G.rounds > 6 ? 2 : G.rounds > 0 ? 1 : 0;
  for (let i = 1; i <= 3; i++) if (P['OpticLed' + i]) P['OpticLed' + i].visible = i <= n;
  if (P.OpticLed4) P.OpticLed4.visible = G.mode > 0;
}
const VIEWS = { '3/4': [1.3, 0.22, -1.65], Left: [0, 0, -2.3], Right: [0, 0.04, 2.3], Front: [2.0, 0.1, -0.16], Rear: [-1.9, 0.3, -0.35], Top: [0.04, 2.2, -0.04], Sights: [-1.0, 0.1, 0] };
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
  for (const m of pickables) { const on = p && m.userData.part === p; m.material.emissive.setRGB(on ? 0.09 : 0, on ? 0.055 : 0, on ? 0.02 : 0); }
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
const LABELS = [['Receiver', 'RECEIVER C-G', [0.1, -0.03, 0]], ['Handguard', 'HANDGUARD', [0.38, -0.02, 0]], ['Barrel', '12.7 MM BARREL · GAS SYSTEM', [0.45, 0.02, 0]],
  ['Bolt', 'BOLT CARRIER', [0.13, 0.02, 0]], ['Magazine', '20-RD MAGAZINE', [0, -0.1, 0]], ['Grip', 'WRAPPED GRIP', [-0.03, -0.11, 0]], ['Stock', 'WOODEN STOCK', [-0.2, -0.05, 0]], ['Sight', 'REFLEX SIGHT', [0.15, 0.08, 0]]];
const labelEls = LABELS.map(([, text]) => { const d = document.createElement('div'); d.textContent = text; $('#labels').appendChild(d); return d; });
const tmp = V3(0, 0, 0);
function stepLabels() {
  if (S.explode < 0.02) return;
  LABELS.forEach(([n, , off], i) => {
    P[n].localToWorld(tmp.set(...off)).project(camera);
    const el = labelEls[i]; el.style.display = P[n].visible && tmp.z < 1 ? '' : 'none';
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

const GROUP_OF = { Receiver: 'upper', Handguard: 'upper', Stock: 'lower', Grip: 'lower', Magazine: 'lower', Trigger: 'lower', Selector: 'lower', Barrel: 'attach', Bolt: 'attach', Sight: 'attach', Case: 'attach' };
fetch(A.glb).then((r) => r.arrayBuffer()).then((buf) => new GLTFLoader().parse(buf, '', (gltf) => {
  model = gltf.scene; model.position.copy(PIVOT).negate(); rig.add(model);
  model.traverse((o) => {
    if (o.name) P[o.name] = o;
    if (!o.isMesh) return;
    let topo = o; while (topo.parent && topo.parent.name !== 'Military' && topo.parent !== model) topo = topo.parent;
    o.userData.part = topo.name;
    if (o.name.startsWith('Decal')) { o.material = decalMat; o.renderOrder = 1; }
    else if (o.name === 'OpticLens') { o.material = glassMat; o.renderOrder = 2; }
    else if (o.name === 'OpticDot') { o.material = dotMat; o.renderOrder = 3; }
    else if (o.name.startsWith('OpticLed')) o.material = ledMat;
    else { o.material = atlas[GROUP_OF[o.name]].clone(); o.castShadow = true; o.receiveShadow = true; if (o.name !== 'Case') pickables.push(o); }
  });
  for (const n of Object.keys(EX)) P[n].userData.rest = P[n].position.clone();
  P.Case.visible = false;
  for (let i = 0; i < 26; i++) { const m = new THREE.Mesh(P.Case.geometry, P.Case.material); m.visible = false; m.castShadow = true; scene.add(m); flying.push({ m, v: V3(0, 0, 0), w: V3(0, 0, 0), life: 0 }); }
  G.dot = 1; dotToggle(); G.sound = true; hud();
  $('#loading').classList.add('off');
  window.__gun = { S, G, P, ACTIONS, camera, controls, renderer };
}, (e) => { $('#loading').textContent = 'Load error: ' + e; }));

// ---------------------------------------------------------------- loop
const clock = new THREE.Clock(); let fpsT = 0, fpsN = 0;
function frame() {
  const dt = Math.min(clock.getDelta(), 0.05);
  stepTweens(dt);
  S.kickV += (-420 * S.kick - 26 * S.kickV) * dt; S.kick += S.kickV * dt;
  if (P.Receiver && P.Receiver.userData.rest) { pose(); stepLabels(); }
  stepFlying(dt); stepFx(dt); controls.update();
  renderer.render(scene, camera);
  fpsT += dt; fpsN++; if (fpsT > 0.5) { $('#fps').textContent = Math.round(fpsN / fpsT) + ' FPS · ' + renderer.info.render.triangles.toLocaleString() + ' TRIS'; fpsT = fpsN = 0; }
  requestAnimationFrame(frame);
}
frame();
