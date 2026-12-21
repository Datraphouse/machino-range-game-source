import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';

const A = window.ASSETS;
const $ = (s) => document.querySelector(s);
const V3 = (x, y, z) => new THREE.Vector3(x, y, z);

// ---------------------------------------------------------------- renderer / scene
const canvas = $('#c');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' });
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.15;
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;
const scene = new THREE.Scene();
const pmrem = new THREE.PMREMGenerator(renderer);
scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.03).texture;
scene.environmentIntensity = 0.85;

const camera = new THREE.PerspectiveCamera(32, 1, 0.02, 20);
camera.position.set(0.6, 0.09, -0.72);
const controls = new OrbitControls(camera, canvas);
controls.enableDamping = true; controls.dampingFactor = 0.08;
controls.minDistance = 0.12; controls.maxDistance = 1.8;
controls.autoRotateSpeed = 1.4;

const key = new THREE.DirectionalLight(0xfff2e0, 2.6);
key.position.set(0.5, 0.9, -0.7); key.castShadow = true;
key.shadow.mapSize.set(2048, 2048); key.shadow.bias = -0.0004; key.shadow.normalBias = 0.002;
Object.assign(key.shadow.camera, { left: -0.4, right: 0.4, top: 0.4, bottom: -0.4, near: 0.1, far: 3 });
scene.add(key);
const rim = new THREE.DirectionalLight(0x9db8ff, 1.3); rim.position.set(-0.6, 0.4, 0.8); scene.add(rim);
const flashLight = new THREE.PointLight(0xffb060, 0, 1.2, 2); scene.add(flashLight);

const GROUND = -0.215;
const floor = new THREE.Mesh(new THREE.CircleGeometry(0.62, 96),
  new THREE.MeshStandardMaterial({ color: 0x07080a, roughness: 0.92, metalness: 0, envMapIntensity: 0.25 }));
floor.rotation.x = -Math.PI / 2; floor.position.y = GROUND; floor.receiveShadow = true; scene.add(floor);
const ring = new THREE.Mesh(new THREE.RingGeometry(0.615, 0.62, 128), new THREE.MeshBasicMaterial({ color: 0xc8793f }));
ring.rotation.x = -Math.PI / 2; ring.position.y = GROUND + 0.0006; scene.add(ring);
for (const r of [0.2, 0.4]) {
  const g = new THREE.Mesh(new THREE.RingGeometry(r, r + 0.0012, 128), new THREE.MeshBasicMaterial({ color: 0x2c3138 }));
  g.rotation.x = -Math.PI / 2; g.position.y = GROUND + 0.0005; scene.add(g);
}

// ---------------------------------------------------------------- materials
const tl = new THREE.TextureLoader();
const maxAniso = renderer.capabilities.getMaxAnisotropy();
function tex(name, srgb) {
  const t = tl.load(A[name]); t.flipY = false;
  t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace; t.anisotropy = Math.min(8, maxAniso);
  return t;
}
const atlas = {};
for (const g of ['upper', 'lower', 'attach']) {
  const orm = tex(g + '_orm', false);
  atlas[g] = new THREE.MeshStandardMaterial({
    map: tex(g + '_color', true), normalMap: tex(g + '_normal', false), normalScale: new THREE.Vector2(1, -1),
    aoMap: orm, roughnessMap: orm, metalnessMap: orm, roughness: 1, metalness: 1, aoMapIntensity: 0.9,
  });
}
const decalMat = new THREE.MeshStandardMaterial({ color: 0xd4d2c4, roughness: 0.62, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2, side: THREE.DoubleSide });
const glassMat = new THREE.MeshPhysicalMaterial({ color: 0x86c79a, roughness: 0.04, metalness: 0.2, transparent: true, opacity: 0.32, envMapIntensity: 3, side: THREE.DoubleSide, depthWrite: false });
const dotMat = new THREE.MeshBasicMaterial({ color: 0xff2a14, toneMapped: false });

// Moar Booletz (mythic drum-fed auto shotgun) - Armory Inspector viewer code. Spliced into main.js by build.mjs (target 'mbz').
// Parts come from the baked mythic GLB (blender/build_mbz.py): Receiver is the parent of every other part.
// ---------------------------------------------------------------- state
const S = { bolt: 0, trigger: 0, mag: 0, magFall: 0, coil: 0, coilV: 0, pulse: 0, charge: 0, sightOff: 0, explode: 0, lift: 0,
  kick: 0, kickV: 0, thrust: 0, iyaw: 0, ipitch: 0, iroll: 0 };
const CAP = 32;
const G = { rounds: CAP, chamber: 'live', magIn: true, charged: false, scope: false, exploded: false, busy: false, sound: true, shots: 0 };
const P = {};
let ejectLocal = null;
const pickables = [];
const rig = new THREE.Group(); scene.add(rig);
const PIVOT = V3(0, -0.02, 0), OFFSET = V3(0, 0.06, 0);
rig.position.copy(OFFSET).add(PIVOT);
camera.position.set(1.35, 0.32, -1.6);
controls.minDistance = 0.25; controls.maxDistance = 5.0;
key.position.set(1.0, 1.8, -1.4);
Object.assign(key.shadow.camera, { left: -1.2, right: 1.2, top: 1.2, bottom: -1.2, far: 6 }); key.shadow.camera.updateProjectionMatrix();
const FLOOR_R = 1.4; floor.scale.setScalar(FLOOR_R / 0.62); ring.scale.setScalar(FLOOR_R / 0.62);
flashLight.distance = 3.5; flashLight.color.set(0xffc070);
glassMat.color.set(0x1f8a5a); glassMat.opacity = 0.7; glassMat.metalness = 0.5;
const voidMat = new THREE.MeshBasicMaterial({ color: 0xffa030, toneMapped: false });
const coreMat = voidMat;
const VOID = new THREE.Color(0xffa030), HOT = new THREE.Color(0xffe6c0);

// ---------------------------------------------------------------- tween engine
const tweens = new Set();
const E = {
  lin: (t) => t, out: (t) => 1 - (1 - t) ** 3, in: (t) => t ** 3,
  io: (t) => (t < 0.5 ? 4 * t ** 3 : 1 - (-2 * t + 2) ** 3 / 2),
  back: (t) => 1 + 2.2 * (t - 1) ** 3 + 1.2 * (t - 1) ** 2,
};
function to(keyName, target, dur, ease = E.io, obj = S) {
  const from = obj[keyName];
  return new Promise((res) => tweens.add({ t: 0, dur, res, fn: (k) => { obj[keyName] = from + (target - from) * ease(k); } }));
}
const wait = (s) => new Promise((res) => tweens.add({ t: 0, dur: s, res, fn() {} }));
function stepTweens(dt) {
  for (const tw of tweens) {
    tw.t += dt; const k = Math.min(tw.t / tw.dur, 1); tw.fn(k);
    if (k >= 1) { tweens.delete(tw); tw.res(); }
  }
}

// ---------------------------------------------------------------- audio (synthesised)
let ac, master;
function audio() {
  if (!ac) { ac = new (window.AudioContext || window.webkitAudioContext)(); master = ac.createGain(); master.gain.value = 0.5; master.connect(ac.destination); }
  if (ac.state === 'suspended') ac.resume();
  return ac;
}
function noise(dur, { type = 'bandpass', f = 1500, q = 1, gain = 0.5, at = 0 } = {}) {
  if (!G.sound) return; const a = audio(); const n = Math.floor(a.sampleRate * dur);
  const buf = a.createBuffer(1, n, a.sampleRate); const d = buf.getChannelData(0);
  for (let i = 0; i < n; i++) d[i] = (Math.random() * 2 - 1) * (1 - i / n) ** 2;
  const src = a.createBufferSource(); src.buffer = buf;
  const fl = a.createBiquadFilter(); fl.type = type; fl.frequency.value = f; fl.Q.value = q;
  const g = a.createGain(); g.gain.value = gain;
  src.connect(fl); fl.connect(g); g.connect(master); src.start(a.currentTime + at);
}
function tone(f0, f1, dur, { type = 'sine', gain = 0.4, at = 0 } = {}) {
  if (!G.sound) return; const a = audio(); const o = a.createOscillator(); o.type = type;
  const t = a.currentTime + at; o.frequency.setValueAtTime(f0, t); o.frequency.exponentialRampToValueAtTime(Math.max(f1, 1), t + dur);
  const g = a.createGain(); g.gain.setValueAtTime(gain, t); g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
  o.connect(g); g.connect(master); o.start(t); o.stop(t + dur + 0.02);
}
const SFX = {
  shot(supp) {
    if (supp) { noise(0.16, { f: 900, q: 0.7, gain: 0.9 }); noise(0.35, { type: 'lowpass', f: 500, gain: 0.35 }); tone(160, 50, 0.12, { gain: 0.5 }); }
    else { noise(0.32, { type: 'lowpass', f: 3800, gain: 1.6 }); noise(0.7, { type: 'lowpass', f: 700, gain: 0.7 }); tone(190, 40, 0.22, { gain: 0.9 }); }
    noise(0.05, { f: 4200, q: 3, gain: 0.35, at: 0.045 });
  },
  dry() { noise(0.03, { f: 3600, q: 4, gain: 0.5 }); tone(1900, 900, 0.03, { type: 'square', gain: 0.08 }); },
  slideBack() { noise(0.07, { f: 2600, q: 2.5, gain: 0.55 }); noise(0.12, { f: 900, q: 1, gain: 0.3, at: 0.02 }); },
  slideFwd() { noise(0.05, { f: 3400, q: 3, gain: 0.7 }); tone(300, 120, 0.06, { gain: 0.35 }); },
  magOut() { noise(0.06, { f: 1400, q: 2, gain: 0.5 }); noise(0.2, { type: 'lowpass', f: 400, gain: 0.25, at: 0.03 }); },
  magIn() { noise(0.05, { f: 1100, q: 2, gain: 0.5 }); tone(220, 110, 0.07, { gain: 0.4, at: 0.02 }); noise(0.03, { f: 3000, q: 4, gain: 0.4, at: 0.05 }); },
  tick(g = 0.25) { noise(0.02, { f: 5200, q: 6, gain: g }); },
  blade() { noise(0.09, { f: 6200, q: 5, gain: 0.5 }); tone(3200, 5200, 0.12, { type: 'triangle', gain: 0.06 }); },
  clack() { noise(0.04, { f: 2000, q: 3, gain: 0.6 }); },
  casing() { tone(4200 + Math.random() * 1500, 3000, 0.09, { type: 'triangle', gain: 0.07 }); },
  whoosh() { noise(0.22, { f: 700, q: 0.8, gain: 0.35 }); },
};


// ---------------------------------------------------------------- effects: casings, violet flash, smoke
const flying = []; let flyIdx = 0, model = null, muzzleLocal = V3(0, 0, 0);
const caseGeo = new THREE.CylinderGeometry(0.0055, 0.0055, 0.051, 14, 1); caseGeo.rotateZ(Math.PI / 2);
const caseMat = new THREE.MeshStandardMaterial({ color: 0xb88a3c, metalness: 1, roughness: 0.28 });
for (let i = 0; i < 16; i++) { const m = new THREE.Mesh(caseGeo, caseMat); m.visible = false; m.castShadow = true; scene.add(m); flying.push({ m, v: V3(0, 0, 0), w: V3(0, 0, 0), life: 0 }); }
function eject() {
  const c = flying[flyIdx++ % flying.length];
  model.localToWorld(c.m.position.copy(ejectLocal || V3(0, 0, 0)));
  const q = rig.getWorldQuaternion(new THREE.Quaternion());
  c.v.set(-0.2 + Math.random() * 0.3, -0.4 - Math.random() * 0.4, (Math.random() - 0.5) * 0.4).applyQuaternion(q);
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
const flash = new THREE.Sprite(new THREE.SpriteMaterial({ map: radialTex([[0, 'rgba(255,250,230,1)'], [0.25, 'rgba(255,200,110,0.9)'], [0.6, 'rgba(255,120,40,0.3)'], [1, 'rgba(255,80,20,0)']]), blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
flash.visible = false; scene.add(flash); let flashT = 0;
const smokeTex = radialTex([[0, 'rgba(200,200,205,0.5)'], [0.5, 'rgba(150,150,160,0.2)'], [1, 'rgba(140,140,150,0)']]);
const smokes = [];
for (let i = 0; i < 28; i++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: smokeTex, depthWrite: false, transparent: true, opacity: 0 })); s.visible = false; scene.add(s); smokes.push({ s, v: V3(0, 0, 0), life: 0, max: 1 }); }
let smokeIdx = 0;
function muzzleFx() {
  const p = model.localToWorld(muzzleLocal.clone()); const dir = V3(1, 0, 0).applyQuaternion(rig.getWorldQuaternion(new THREE.Quaternion()));
  flash.position.copy(p).addScaledVector(dir, 0.05); flash.scale.setScalar(0.42);
  flash.material.rotation = Math.random() * 6.28; flash.visible = true; flashT = 0.09;
  flashLight.position.copy(p); flashLight.intensity = 6;
  for (let i = 0; i < 5; i++) {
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
  Receiver: [0, 0, 0], Barrels: [0.34, 0.0, 0], Handguard: [0.18, -0.02, 0], RecoilBolt: [0.0, 0.03, -0.16], Optic: [0, 0.15, 0], GlowLens: [0, 0.15, 0],
  Mag: [0, -0.2, 0], SpinDrum: [0, -0.2, 0], Trigger: [0, -0.12, -0.04], Lower: [0, -0.12, 0], Stock: [-0.24, 0, 0], GlowVents: [0, 0, 0.12], Clockwork: [0, 0, 0.12],
};
function place(n, dx, dy, dz) {
  const o = P[n]; if (!o) return; const r = o.userData.rest, e = EX[n], k = E.io(Math.min(Math.max(S.explode, 0), 1));
  o.position.set(r.x + dx + e[0] * k, r.y + dy + e[1] * k, r.z + dz + e[2] * k);
}
function pose() {
  for (const n of ['Receiver', 'Barrels', 'Handguard', 'Optic', 'GlowLens', 'Lower', 'Stock', 'GlowVents']) place(n, 0, 0, 0);
  place('Clockwork', 0, 0, 0); if (P.Clockwork) P.Clockwork.rotation.z = -S.coil * 2.2;
  place('RecoilBolt', -0.06 * S.bolt, 0, 0);
  place('Trigger', 0, 0, 0); if (P.Trigger) P.Trigger.rotation.z = -0.32 * S.trigger;
  const md = 0.2 * S.mag, mf = S.magFall;
  place('Mag', 0.04 * mf, -md - 0.6 * mf * mf, 0); P.Mag.rotation.z = 0.5 * mf;
  place('SpinDrum', 0.04 * mf, -md - 0.6 * mf * mf, 0); P.SpinDrum.rotation.z = 0.5 * mf; P.SpinDrum.rotation.x = S.coil;
  if (P.SpinDrum.visible !== P.Mag.visible) P.SpinDrum.visible = P.Mag.visible;
  voidMat.color.copy(VOID).lerp(HOT, Math.min(1, 0.5 * S.pulse + 0.4 * S.charge));
  rig.rotation.set(S.ipitch, S.iyaw, S.iroll + S.kick * 0.05 + S.thrust * 0.1, 'YXZ');
  rig.position.set(OFFSET.x + PIVOT.x - S.kick * 0.035 - S.thrust * 0.24, OFFSET.y + PIVOT.y + S.kick * 0.004 + S.lift * 0.42 + S.thrust * 0.02, 0);
}

// ---------------------------------------------------------------- actions
function locked(fn) {
  return async (...a) => { if (G.busy) return; G.busy = true; try { await fn(...a); } finally { G.busy = false; hud(); } };
}
function boom() {
  // 12 ga: heavy boom + low thump + long roll (pitch jitter so a burst never repeats)
  const j = 0.94 + Math.random() * 0.12;
  noise(0.035, { f: 3600 * j, q: 0.9, gain: 0.95 });
  noise(0.28, { type: 'lowpass', f: 2600 * j, gain: 1.6 }); noise(0.7, { type: 'lowpass', f: 420, gain: 0.7, at: 0.01 }); tone(110 * j, 30, 0.28, { gain: 1.1 });
}
function spinCoil(v) { S.coilV += v; }
async function shot() {
  if (G.exploded || G.chamber !== 'live') { SFX.dry(); await to('trigger', 1, 0.05, E.out); await to('trigger', 0, 0.1); return false; }
  await to('trigger', 1, 0.05, E.out);
  G.shots++; boom(); muzzleFx(); S.kickV += 40; spinCoil(0.65); S.pulse = 1; to('pulse', 0, 0.25, E.out);
  S.bolt = 1; to('bolt', 0, 0.06, E.in); eject();                      // open-bolt cycle: handle kicks, link + case drop
  if (G.magIn && G.rounds > 0) { G.rounds--; G.chamber = 'live'; } else G.chamber = 'empty';
  hud(); await to('trigger', 0, 0.03); return true;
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
const fireCycle = locked(async () => { for (let i = 0; i < 6; i++) { if (!(await shot())) break; await wait(0.045); } });
const rapid = locked(async () => { for (let i = 0; i < 30; i++) { if (!(await shot())) break; await wait(0.045); } });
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
  if (G.exploded) return; SFX.tick(0.4); S.charge = 1; await to('charge', 0, 0.9, E.out);
});
let freeCam = null;
function scopeView() {
  G.scope = !G.scope; SFX.tick(0.3);
  if (G.scope) freeCam = { p: camera.position.clone(), t: controls.target.clone() };
  const from = camera.position.clone(), t0 = controls.target.clone();
  const eye = P.Optic ? (() => { const b = new THREE.Box3().setFromObject(P.Optic); return V3(b.min.x - 0.22, (b.min.y + b.max.y) / 2 + 0.012, (b.min.z + b.max.z) / 2); })() : V3(0, 0.2, 0);
  const dst = G.scope ? eye : freeCam.p, t1 = G.scope ? V3(eye.x + 3, eye.y, eye.z) : freeCam.t;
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
  ['FIRE', 'Single shot', 'F', fire], ['FIRE', 'Burst (6)', 'G', fireCycle], ['FIRE', 'Empty the drum', 'H', rapid], ['FIRE', 'Flash clockwork', 'C', charge],
  ['HANDLING', 'Charging handle', 'R', rack], ['HANDLING', 'Drum out / in', 'M', magToggle], ['HANDLING', 'Full reload', 'T', reload], ['HANDLING', 'Butt strike', 'V', strike],
  ['SIGHT', 'Aperture sight view', 'A', scopeView], ['SIGHT', 'Spin drum', 'O', coilSpin],
  ['SHOWCASE', 'Inspect', 'I', inspect], ['SHOWCASE', 'Barrel roll', 'J', spin], ['SHOWCASE', 'Exploded view', 'X', explode],
];
const PART = {
  Receiver: ['Riveted receiver + top cover', 'click: inspect', inspect], Barrels: ['Barrel shroud + ported muzzle brake', 'click: burst', fireCycle],
  Handguard: ['Riveted brass handguard', 'click: barrel roll', spin], RecoilBolt: ['Charging handle', 'click: charge', rack],
  Optic: ['Rear aperture sight', 'click: sight view', scopeView], GlowLens: ['Aperture', 'click: sight view', scopeView], Clockwork: ['Chronometric clockwork', 'click: spin', coilSpin],
  Mag: ['32-round rotary drum + fore-grip', 'click: drop / insert', magToggle], SpinDrum: ['Drum indexing face', 'click: spin', coilSpin],
  Trigger: ['Trigger', 'click: fire', fire], Lower: ['Pistol grip + trigger guard', 'click: fire', fire],
  Stock: ['Folding stock + brass butt', 'click: butt strike', strike], GlowVents: ['Escapement jewel', 'click: flash', charge],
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
  const st = [G.exploded ? 'FIELD-STRIPPED' : { live: 'BELT FED', spent: 'CHARGE THE HANDLE', empty: 'BELT EMPTY' }[G.chamber],
    G.magIn ? 'DRUMS SEATED' : 'NO DRUMS', G.scope ? 'SIGHT VIEW' : 'FREE VIEW'];
  $('#status').innerHTML = st.map((s) => `<i>${s}</i>`).join('');
  $('#shots').textContent = `ROUNDS FIRED ${String(G.shots).padStart(3, '0')}`;
}
const VIEWS = { '3/4': [1.35, 0.32, -1.6], Left: [0, 0.02, -2.4], Right: [0, 0.04, 2.4], Front: [2.1, 0.12, -0.2], Rear: [-2.0, 0.35, -0.4], Top: [0.04, 2.4, -0.04], Sight: [-0.8, 0.25, -0.3] };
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
const LABELS = [['Receiver', 'RECEIVER · BELT WINDOW', [0, -0.03, 0]], ['Barrels', 'HEAT-BLUED BARREL', [0, 0.03, 0]], ['Handguard', 'SNAKE-SCALE HANDGUARD', [0, -0.05, 0]],
  ['RecoilBolt', 'CHARGING HANDLE', [0, 0.02, 0]], ['Optic', 'REFLEX SIGHT', [0, 0.05, 0]], ['Mag', 'TWIN 60-RD DRUMS', [0, -0.08, 0]],
  ['Lower', 'PISTOL GRIP', [0, -0.06, 0]], ['Stock', 'SKELETON STOCK', [0, -0.05, 0]]];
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

const GROUP_OF = { Barrels: 'upper', Handguard: 'upper', Receiver: 'upper', RecoilBolt: 'upper', Optic: 'upper', Clockwork: 'upper',
  Lower: 'lower', Mag: 'lower', SpinDrum: 'lower', Trigger: 'lower', Stock: 'attach' };

fetch(A.glb).then((r) => r.arrayBuffer()).then((buf) => new GLTFLoader().parse(buf, '', (gltf) => {
  model = gltf.scene; model.updateMatrixWorld(true);
  model.traverse((o) => { if (o.name && (o.name in PART) && !P[o.name]) P[o.name] = o; });
  // centre the gun on the turntable (model not parented yet, so world = model space), find the muzzle on the bore axis
  const bb = new THREE.Box3().setFromObject(model), c = bb.getCenter(V3(0, 0, 0));
  const bore = P.Barrels ? new THREE.Box3().setFromObject(P.Barrels).getCenter(V3(0, 0, 0)).y : c.y;
  muzzleLocal = V3(bb.max.x, bore, 0);
  if (P.Receiver) { const rb = new THREE.Box3().setFromObject(P.Receiver), rc = rb.getCenter(V3(0, 0, 0)); ejectLocal = V3(rc.x, rb.min.y + 0.01, 0); }
  model.position.copy(c).negate(); rig.add(model); model.updateMatrixWorld(true);
  model.traverse((o) => {
    if (!o.isMesh) return;
    let t = o; while (t && !(t.name in PART)) t = t.parent;
    const part = t ? t.name : 'Receiver'; o.userData.part = part;
    if (part === 'GlowVents') { o.material = voidMat; pickables.push(o); }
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
  S.coil += S.coilV * dt; S.coilV *= Math.exp(-2.0 * dt);
  if (P.Receiver && P.Receiver.userData.rest) { pose(); stepLabels(); }
  stepFlying(dt); stepFx(dt); controls.update();
  renderer.render(scene, camera);
  fpsT += dt; fpsN++; if (fpsT > 0.5) { $('#fps').textContent = Math.round(fpsN / fpsT) + ' FPS · ' + renderer.info.render.triangles.toLocaleString() + ' TRIS'; fpsT = fpsN = 0; }
  requestAnimationFrame(frame);
}
frame();
