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

// A.S.G (mythic adaptive gold bullpup) - Armory Inspector viewer code. Spliced into main.js by build.mjs (target 'asg').
// Parts come from the baked mythic GLB (blender/build_asg.py): Frame is the parent of every other part.
// ---------------------------------------------------------------- state
const S = { cyl: 0, cylV: 0, hammer: 0, trigger: 0, rod: 0, swing: 0, explode: 0, lift: 0, glow: 0,
  kick: 0, kickV: 0, thrust: 0, iyaw: 0, ipitch: 0, iroll: 0 };
const CAP = 40;
const G = { ch: Array(CAP).fill('live'), k: 0, cocked: false, scope: false, exploded: false, busy: false, sound: true, shots: 0 };
const P = {};
const pickables = [];
const rig = new THREE.Group(); scene.add(rig);
const PIVOT = V3(0, -0.02, 0), OFFSET = V3(0, 0.04, 0);
rig.position.copy(OFFSET).add(PIVOT);
camera.position.set(0.85, 0.22, -1.05);
controls.minDistance = 0.2; controls.maxDistance = 3.5;
const FLOOR_R = 1.0; floor.scale.setScalar(FLOOR_R / 0.62); ring.scale.setScalar(FLOOR_R / 0.62);
key.position.set(0.8, 1.5, -1.1);
flashLight.distance = 3.0; flashLight.color.set(0xffc070);
glassMat.color.set(0x2a6a8a); glassMat.opacity = 0.65; glassMat.metalness = 0.5;
const scrMat = new THREE.MeshBasicMaterial({ color: 0xff9a28, toneMapped: false });
const CYAN = new THREE.Color(0xff9a28), HOT = new THREE.Color(0xfff0c8), RED = new THREE.Color(0xff4040);
const STEP = Math.PI / 3;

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
const caseGeo = new THREE.CylinderGeometry(0.0068, 0.0068, 0.034, 14, 1); caseGeo.rotateZ(Math.PI / 2);
const caseMat = new THREE.MeshStandardMaterial({ color: 0xb88a3c, metalness: 1, roughness: 0.28 });
for (let i = 0; i < 16; i++) { const m = new THREE.Mesh(caseGeo, caseMat); m.visible = false; m.castShadow = true; scene.add(m); flying.push({ m, v: V3(0, 0, 0), w: V3(0, 0, 0), life: 0 }); }
function eject() {
  const c = flying[flyIdx++ % flying.length];
  (P.RecoilSlide || P.Frame || rig).localToWorld(c.m.position.set(0, 0, 0));
  const q = rig.getWorldQuaternion(new THREE.Quaternion());
  c.v.set(-0.6 - Math.random() * 0.3, 0.6 + Math.random() * 0.5, (Math.random() - 0.5) * 0.6).applyQuaternion(q);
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
const flash = new THREE.Sprite(new THREE.SpriteMaterial({ map: radialTex([[0, 'rgba(255,250,235,1)'], [0.25, 'rgba(255,200,110,0.9)'], [0.6, 'rgba(255,120,40,0.3)'], [1, 'rgba(255,80,20,0)']]), blending: THREE.AdditiveBlending, depthWrite: false, transparent: true }));
flash.visible = false; scene.add(flash); let flashT = 0;
const smokeTex = radialTex([[0, 'rgba(200,200,205,0.55)'], [0.5, 'rgba(150,150,160,0.22)'], [1, 'rgba(140,140,150,0)']]);
const smokes = [];
for (let i = 0; i < 28; i++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: smokeTex, depthWrite: false, transparent: true, opacity: 0 })); s.visible = false; scene.add(s); smokes.push({ s, v: V3(0, 0, 0), life: 0, max: 1 }); }
let smokeIdx = 0;
function muzzleFx() {
  const p = model.localToWorld(muzzleLocal.clone()); const dir = V3(1, 0, 0).applyQuaternion(rig.getWorldQuaternion(new THREE.Quaternion()));
  flash.position.copy(p).addScaledVector(dir, 0.05); flash.scale.setScalar(0.5);
  flash.material.rotation = Math.random() * 6.28; flash.visible = true; flashT = 0.09;
  flashLight.position.copy(p); flashLight.intensity = 6;
  for (let i = 0; i < 14; i++) {
    const k = smokes[smokeIdx++ % smokes.length]; k.s.position.copy(p); k.s.visible = true; k.life = k.max = 0.9 + Math.random() * 0.8;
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
const EX = { Frame: [0, 0, 0], Barrels: [0.2, 0, 0], Optic: [0, 0.12, 0], Grip: [-0.02, -0.13, 0], Stock: [-0.2, 0, 0], Trigger: [0.03, -0.10, 0], Mag: [-0.14, -0.2, 0], RecoilSlide: [0, 0, -0.14],
  GlassTubes: [0, 0, 0], GlowMag: [0, 0, 0], GlowVents: [0, 0, 0], Glow2Fx: [0, 0, 0] };
function place(n, dx, dy, dz) {
  const o = P[n]; if (!o) return; const r = o.userData.rest, e = EX[n], k = E.io(Math.min(Math.max(S.explode, 0), 1));
  o.position.set(r.x + dx + e[0] * k, r.y + dy + e[1] * k, r.z + dz + e[2] * k);
}
function pose() {
  for (const n of Object.keys(P)) if (P[n].userData.rest && EX[n]) place(n, 0, 0, 0);
  place('Mag', -0.135 * S.swing, -0.066 * S.swing, 0);   // the drum backs off along its raked axis
  place('RecoilSlide', -0.03 * S.hammer, 0, 0);
  place('Trigger', 0, 0, 0); if (P.Trigger) P.Trigger.rotation.z = -0.3 * S.trigger;
  const live = G.ch.filter((c) => c === 'live').length;
  scrMat.color.copy(live ? CYAN : RED).lerp(HOT, Math.min(1, S.glow));
  rig.rotation.set(S.ipitch, S.iyaw, S.iroll + S.kick * 0.14 + S.thrust * 0.1, 'YXZ');
  rig.position.set(OFFSET.x + PIVOT.x - S.kick * 0.03 - S.thrust * 0.2, OFFSET.y + PIVOT.y + S.kick * 0.01 + S.lift * 0.32, 0);
}

// ---------------------------------------------------------------- actions
function locked(fn) {
  return async (...a) => { if (G.busy) return; G.busy = true; try { await fn(...a); } finally { G.busy = false; hud(); } };
}
function boom() {   // gold auto: bright crack, tight thump, ringing cell whine
  noise(0.03, { f: 5200, q: 1.0, gain: 0.9 }); noise(0.22, { type: 'lowpass', f: 2800, gain: 1.6 }); noise(0.7, { type: 'lowpass', f: 420, gain: 0.7, at: 0.01 });
  tone(150, 42, 0.2, { gain: 1.0 }); tone(920, 610, 0.16, { type: 'triangle', gain: 0.12 });
}
async function rack() { await to('hammer', 1, 0.11, E.out); SFX.tick(0.5); await to('hammer', 0, 0.10, E.in); SFX.clack(); G.cocked = true; }
async function shot(quick) {
  if (G.exploded || S.swing > 0.05) return false;
  if (!G.cocked) await rack();
  await to('trigger', 1, quick ? 0.02 : 0.05, E.out);
  const i = G.ch.indexOf('live');
  if (i < 0) { SFX.dry(); await to('trigger', 0, 0.12); return false; }
  G.ch[i] = 'spent'; G.shots++; boom(); muzzleFx(); eject(); S.kickV += quick ? 34 : 48; S.glow = 1; to('glow', 0, 0.4, E.out); hud();
  await to('trigger', 0, quick ? 0.05 : 0.14); return true;
}
const fire = locked(() => shot(false));
const cockT = locked(async () => { if (!G.exploded) await rack(); });
const rapid = locked(async () => { for (let i = 0; i < 10 && await shot(true); i++) await wait(0.03); });
async function drumOut() { SFX.tick(0.35); SFX.magOut(); await to('swing', 1, 0.3, E.out); }
async function drumIn() { await to('swing', 0, 0.22, E.in); SFX.clack(); S.kickV += 8; S.glow = 1; to('glow', 0, 0.6, E.out); }
const openToggle = locked(async () => { if (!G.exploded) await (S.swing > 0.5 ? drumIn() : drumOut()); });
const reload = locked(async () => {
  if (G.exploded) return;
  if (S.swing < 0.5) await drumOut(); G.ch.fill('empty'); hud(); await wait(0.35);
  for (let i = 0; i < CAP; i++) { G.ch[i] = 'live'; if (i % 5 === 0) { SFX.tick(0.3); hud(); await wait(0.07); } }
  hud(); await drumIn(); await rack();
});
let freeCam = null;
function scopeView() {
  G.scope = !G.scope; SFX.tick(0.3);
  if (G.scope) freeCam = { p: camera.position.clone(), t: controls.target.clone() };
  const from = camera.position.clone(), t0 = controls.target.clone();
  const eye = V3(-0.6, 0.2, 0);
  const eyeW = P.Optic ? (() => { const b = new THREE.Box3().setFromObject(P.Optic), c = b.getCenter(V3(0, 0, 0)); return V3(b.min.x - 0.14, b.max.y - 0.025, c.z); })() : eye;
  const dst = G.scope ? eyeW : freeCam.p, t1 = G.scope ? V3(eyeW.x + 3, eyeW.y, eyeW.z) : freeCam.t;
  const o = { k: 0 }; to('k', 1, 0.7, E.io, o);
  tweens.add({ t: 0, dur: 0.7, res() {}, fn() { camera.position.lerpVectors(from, dst, o.k); controls.target.lerpVectors(t0, t1, o.k); } });
  hud();
}
const whip = locked(async () => {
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
const twirl = locked(async () => { SFX.whoosh(); await to('ipitch', Math.PI * 2, 0.8, E.io); S.ipitch = 0; S.kickV += 8; SFX.tick(0.4); });
const explode = locked(async () => {
  G.exploded = !G.exploded; SFX.whoosh();
  $('#labels').classList.toggle('on', G.exploded);
  await to('explode', G.exploded ? 1 : 0, 0.9, E.lin); if (!G.exploded) SFX.clack();
});
const ping = locked(async () => { SFX.tick(0.5); S.glow = 1; await to('glow', 0, 0.8, E.out); });

const ACTIONS = [
  ['FIRE', 'Fire', 'F', fire], ['FIRE', 'Ten-round burst', 'H', rapid], ['FIRE', 'Pull charging handles', 'C', cockT],
  ['HANDLING', 'Drum out / in', 'R', openToggle], ['HANDLING', 'Full reload', 'T', reload], ['HANDLING', 'Stock bash', 'V', whip],
  ['SCOPE', 'Scope view', 'A', scopeView], ['SCOPE', 'Pulse glow cells', 'O', ping],
  ['SHOWCASE', 'Inspect', 'I', inspect], ['SHOWCASE', 'Twirl', 'J', twirl], ['SHOWCASE', 'Exploded view', 'X', explode],
];
const PART = {
  Frame: ['Navy receiver + gold bridge', 'click: inspect', inspect], Barrels: ['Gold shroud + glow-cell handguard', 'click: fire', fire],
  Optic: ['Gold ring scope', 'click: scope view', scopeView], Mag: ['Clear shell drum', 'click: full reload', reload], GlassTubes: ['Clear shell drum', 'click: full reload', reload],
  RecoilSlide: ['Knurled charging handles', 'click: pull', cockT], Trigger: ['Trigger', 'click: fire', fire],
  Grip: ['Carbon thumbhole grip', 'click: inspect', inspect], Stock: ['Carbon + gold stock', 'click: stock bash', whip],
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
  const live = G.ch.filter((c) => c === 'live').length;
  $('#ammo').textContent = `${live}/${CAP}`;
  const st = [G.exploded ? 'FIELD-STRIPPED' : S.swing > 0.5 ? 'DRUM OUT' : 'DRUM SEATED', G.cocked ? 'CHARGED' : 'UNCHARGED',
    live ? 'GLOW CELLS LIVE' : 'DRUM EMPTY', G.scope ? 'SCOPE VIEW' : 'FREE VIEW'];
  $('#status').innerHTML = st.map((s) => `<i>${s}</i>`).join('');
  $('#shots').textContent = `ROUNDS FIRED ${String(G.shots).padStart(3, '0')}`;
}
const VIEWS = { '3/4': [0.85, 0.22, -1.05], Left: [0, 0.02, -1.5], Right: [0, 0.04, 1.5], Front: [1.4, 0.08, -0.12], Rear: [-1.3, 0.2, -0.25], Top: [0.03, 1.6, -0.03], Scope: [-0.6, 0.18, -0.25] };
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
const LABELS = [['Frame', 'RECEIVER · GOLD BRIDGE', [0, 0.05, 0]], ['Barrels', 'SHROUD · 8 GLOW CELLS A SIDE', [0, 0.05, 0]], ['Optic', 'RING SCOPE', [0, 0.04, 0]], ['Grip', 'CARBON THUMBHOLE GRIP', [0, -0.05, 0]],
  ['Stock', 'SKELETON STOCK', [0, 0.06, 0]], ['Mag', 'CLEAR SHELL DRUM', [0, -0.04, 0]], ['RecoilSlide', 'CHARGING HANDLES', [0, 0.02, 0]], ['Trigger', 'TRIGGER', [0, -0.02, 0]]];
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

const GROUP_OF = { Frame: 'upper', Optic: 'upper', Barrels: 'lower', Mag: 'lower', RecoilSlide: 'lower', Trigger: 'lower', Grip: 'attach', Stock: 'attach' };
fetch(A.glb).then((r) => r.arrayBuffer()).then((buf) => new GLTFLoader().parse(buf, '', (gltf) => {
  model = gltf.scene; model.updateMatrixWorld(true);
  model.traverse((o) => { if (o.isMesh && o.name && !/^(Glow|E_)/.test(o.name) && !(o.name in PART) && !/_\d+$/.test(o.name)) PART[o.name] = [o.name.replace(/([a-z])([A-Z])/g, '$1 $2'), 'click: inspect', inspect]; });
  model.traverse((o) => { if (o.name && (o.name in PART) && !P[o.name]) P[o.name] = o; });
  const bb = new THREE.Box3().setFromObject(model), c = bb.getCenter(V3(0, 0, 0));
  const bore = 0;   // bore axis is the model's zero height
  muzzleLocal = V3(bb.max.x, bore, 0);
  model.position.copy(c).negate(); rig.add(model); model.updateMatrixWorld(true);
  model.traverse((o) => {
    if (!o.isMesh) return;
    let t = o; while (t && !(t.name in PART)) t = t.parent;
    const part = t ? t.name : 'Frame'; o.userData.part = part;
    if (part === 'SunCore') { o.material = new THREE.MeshBasicMaterial({ map: atlas.upper.map, toneMapped: false }); pickables.push(o); }
    else if (part === 'GlassTubes') { o.material = new THREE.MeshStandardMaterial({ color: 0xf2f2f6, emissive: 0xff9a28, emissiveIntensity: 0.05, roughness: 0.08, transparent: true, opacity: 0.18, depthWrite: false }); o.renderOrder = 2; pickables.push(o); }
    else if (part === 'HoloGlass') { o.material = new THREE.MeshBasicMaterial({ color: 0xff9a28, transparent: true, opacity: 0.12, side: THREE.DoubleSide, depthWrite: false, toneMapped: false }); o.renderOrder = 3; pickables.push(o); }
    else if (part === 'GlowLens') { o.material = glassMat; o.renderOrder = 2; pickables.push(o); }
    else if (/^E_/.test(o.material.name)) { o.material.toneMapped = false; }   // glow parts keep their own baked-in material
    else { const mn = o.material.name; o.material = atlas[mn.startsWith('ATLAS_') ? mn.slice(6) : (GROUP_OF[part] || 'upper')].clone(); o.castShadow = true; o.receiveShadow = true; pickables.push(o); }
  });
  for (const n of Object.keys(P)) {   // rest pose + an exploded-view direction for every part this gun really has
    const b = new THREE.Box3().setFromObject(P[n]), q = b.getCenter(V3(0, 0, 0)), z = b.getSize(V3(0, 0, 0));
    P[n].userData.rest = P[n].position.clone(); P[n].userData.round = Math.abs(z.y - z.z) < 0.15 * Math.max(z.y, z.z);
    if (!EX[n] && P[n].parent && P[n].parent.name in P) EX[n] = [q.x * 0.6, q.y * 1.6, 0];
  }
  // the glow meshes span several parts: hand each triangle to the part it sits on, so it travels in the exploded view
  const box = (n) => new THREE.Box3().setFromObject(P[n]), bO = box('Optic'), bB = box('Barrels'), bS = box('Stock'), bG = box('Grip'), glows = [];
  model.traverse((o) => { if (o.isMesh && (/^(GlowVents|Glow2Fx)/.test(o.name) || /^(GlowVents|Glow2Fx)/.test(o.parent.name))) glows.push(o); });
  for (const o of glows) {
    const g = o.geometry.index ? o.geometry.toNonIndexed() : o.geometry, q = g.attributes.position, sets = {}, c = V3(0, 0, 0), v = V3(0, 0, 0);
    for (let i = 0; i < q.count; i += 3) {
      c.set(0, 0, 0); for (let k = 0; k < 3; k++) c.add(v.fromBufferAttribute(q, i + k)); c.divideScalar(3); o.localToWorld(c);
      const n = c.y > bO.min.y ? 'Optic' : c.x > bB.min.x ? 'Barrels' : c.x < bS.max.x ? 'Stock' : c.y < bG.max.y - 0.03 ? 'Grip' : 'Frame';
      (sets[n] = sets[n] || []).push(i, i + 1, i + 2);
    }
    for (const [n, idx] of Object.entries(sets)) {
      const h = g.clone(); h.setIndex(idx); const m = new THREE.Mesh(h, o.material); m.name = 'E_' + o.name + '_' + n; m.userData.part = n;
      o.parent.add(m); m.position.copy(o.position); m.quaternion.copy(o.quaternion); m.scale.copy(o.scale); m.updateMatrixWorld(true); P[n].attach(m);
    }
    o.visible = false; window.__split = { ...(window.__split || {}), [o.name]: Object.fromEntries(Object.entries(sets).map(([n, i]) => [n, i.length / 3])) };
  }
  model.userData.ready = true;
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
  if (S.cylV > 0.01) { S.cyl += S.cylV * dt; S.cylV *= Math.exp(-2.2 * dt); if (S.cylV < 0.5) { S.cylV = 0; S.cyl = Math.round(S.cyl / STEP) * STEP; } }
  if (model && model.userData.ready) { pose(); stepLabels(); }
  stepFlying(dt); stepFx(dt); controls.update();
  renderer.render(scene, camera);
  fpsT += dt; fpsN++; if (fpsT > 0.5) { $('#fps').textContent = Math.round(fpsN / fpsT) + ' FPS · ' + renderer.info.render.triangles.toLocaleString() + ' TRIS'; fpsT = fpsN = 0; }
  requestAnimationFrame(frame);
}
frame();
