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

// Shotgun-specific viewer code. build.mjs splices this between the shared engine sections of main.js.
// ---------------------------------------------------------------- state
const S = { pump: 0, trigger: 0, safety: 0, sightOff: 0, sightFall: 0, riser: 0, explode: 0, load: 0, kick: 0, kickV: 0, thrust: 0, iyaw: 0, ipitch: 0, iroll: 0 };
const G = { tube: 5, chamber: 'live', safe: false, sight: true, riserUp: false, dot: 2, exploded: false, busy: false, sound: true, shots: 0 };
const CAP = 5;
const P = {};
const pickables = [];
const rig = new THREE.Group(); scene.add(rig);
const PIVOT = V3(0.08, -0.02, 0), OFFSET = V3(-0.08, 0.04, 0);
rig.position.copy(OFFSET).add(PIVOT);
// bigger weapon: widen the stage
camera.position.set(0.92, 0.16, -1.16);
controls.minDistance = 0.25; controls.maxDistance = 3.6;
key.position.set(1.0, 1.8, -1.4);
Object.assign(key.shadow.camera, { left: -0.8, right: 0.8, top: 0.8, bottom: -0.8, far: 6 }); key.shadow.camera.updateProjectionMatrix();
const FLOOR_R = 1.05; floor.scale.setScalar(FLOOR_R / 0.62); ring.scale.setScalar(FLOOR_R / 0.62);
flashLight.distance = 2.5;
const gaugeMat = new THREE.MeshBasicMaterial({ color: 0x1f9e63, toneMapped: false, side: THREE.DoubleSide });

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


// ---------------------------------------------------------------- effects: shells, flash, smoke
const shells = []; let shellIdx = 0, loader = null, model = null;
function eject(live) {
  const c = shells[shellIdx++ % shells.length];
  P.Receiver.localToWorld(c.m.position.set(0.062, 0.004, 0.02));
  const q = rig.getWorldQuaternion(new THREE.Quaternion());
  c.v.set(-0.4 + Math.random() * 0.3, 1.1 + Math.random() * 0.4, 1.2 + Math.random() * 0.5).applyQuaternion(q);
  c.w.set(Math.random() * 6 - 3, 8 + Math.random() * 8, Math.random() * 6 - 3);
  c.life = 6; c.m.visible = true; c.m.quaternion.copy(q); c.m.scale.setScalar(1);
}
function stepShells(dt) {
  for (const c of shells) {
    if (!c.m.visible) continue;
    c.life -= dt; if (c.life <= 0) { c.m.visible = false; continue; }
    c.v.y -= 9.81 * dt; c.m.position.addScaledVector(c.v, dt);
    c.m.rotateX(c.w.x * dt); c.m.rotateY(c.w.y * dt); c.m.rotateZ(c.w.z * dt);
    const fl = GROUND + 0.011;
    if (c.m.position.y < fl && Math.hypot(c.m.position.x, c.m.position.z) < FLOOR_R) {
      c.m.position.y = fl;
      if (c.v.y < -0.35) { tone(520 + Math.random() * 200, 260, 0.08, { type: 'triangle', gain: 0.12 }); c.v.y *= -0.3; c.v.x *= 0.6; c.v.z *= 0.6; c.w.multiplyScalar(0.45); }
      else { c.v.set(c.v.x * 0.88, 0, c.v.z * 0.88); c.w.multiplyScalar(0.8); }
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
for (let i = 0; i < 24; i++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: smokeTex, depthWrite: false, transparent: true, opacity: 0 })); s.visible = false; scene.add(s); smokes.push({ s, v: V3(0, 0, 0), life: 0, max: 1 }); }
let smokeIdx = 0;
function muzzleFx() {
  const p = model.localToWorld(V3(0.43, 0, 0)); const dir = V3(1, 0, 0).applyQuaternion(rig.getWorldQuaternion(new THREE.Quaternion()));
  flash.position.copy(p).addScaledVector(dir, 0.05); flash.scale.setScalar(0.42);
  flash.material.rotation = Math.random() * 6.28; flash.visible = true; flashT = 0.07;
  flashLight.position.copy(p); flashLight.intensity = 3;
  for (let i = 0; i < 9; i++) {
    const k = smokes[smokeIdx++ % smokes.length]; k.s.position.copy(p); k.s.visible = true; k.life = k.max = 1.0 + Math.random() * 1.0;
    k.v.copy(dir).multiplyScalar(0.2 + Math.random() * 0.5).add(V3((Math.random() - 0.5) * 0.14, 0.05 + Math.random() * 0.1, (Math.random() - 0.5) * 0.14));
    k.s.scale.setScalar(0.03);
  }
}
function stepFx(dt) {
  if (flashT > 0) { flashT -= dt; if (flashT <= 0) { flash.visible = false; flashLight.intensity = 0; } }
  for (const k of smokes) {
    if (!k.s.visible) continue; k.life -= dt; if (k.life <= 0) { k.s.visible = false; continue; }
    k.s.position.addScaledVector(k.v, dt); k.v.multiplyScalar(1 - 2.2 * dt); k.v.y += 0.05 * dt;
    const a = k.life / k.max; k.s.material.opacity = 0.5 * a; k.s.scale.setScalar(0.03 + 0.2 * (1 - a));
  }
}

// ---------------------------------------------------------------- pose
const EX = { // exploded offsets (x, y, z)
  Receiver: [0, 0, 0], Barrel: [0.17, 0.07, 0], MagTube: [0.15, -0.1, 0], Forend: [0.06, -0.2, 0], Bolt: [-0.03, 0.13, 0],
  Trigger: [0, -0.09, 0], Safety: [0, -0.05, -0.1], Stock: [-0.14, -0.03, 0], Riser: [-0.16, 0.09, 0], Sight: [0, 0.12, 0],
};
const lerp = (a, b, k) => a + (b - a) * k;
function place(n, dx, dy, dz) {
  const o = P[n], r = o.userData.rest, e = EX[n], k = E.io(Math.min(Math.max(S.explode, 0), 1));
  o.position.set(r.x + dx + e[0] * k, r.y + dy + e[1] * k, r.z + dz + e[2] * k);
}
function pose() {
  const pm = -0.07 * S.pump;
  for (const n of ['Receiver', 'Barrel', 'MagTube', 'Stock']) place(n, 0, 0, 0);
  place('Forend', pm, 0, 0); place('Bolt', pm, 0, 0);
  place('Trigger', 0, 0, 0); P.Trigger.rotation.z = -0.32 * S.trigger;
  place('Safety', 0, 0, 0.0022 * (S.safety * 2 - 1));
  place('Riser', 0, 0.013 * S.riser, 0);
  const sf = S.sightFall;
  place('Sight', 0.06 * sf, 0.05 * S.sightOff - 0.7 * sf * sf, 0.25 * sf); P.Sight.rotation.set(2.5 * sf, 0, -1.3 * sf);
  if (loader) {
    const k = S.load; loader.visible = k > 0 && k < 1;
    if (k < 0.5) { const a = E.out(k / 0.5); loader.position.set(lerp(0.045, 0.06, a), lerp(-0.135, -0.052, a), 0); loader.rotation.z = lerp(0.9, 0.16, a); }
    else { const b = E.io((k - 0.5) / 0.5); loader.position.set(lerp(0.06, 0.128, b), lerp(-0.052, -0.031, b), 0); loader.rotation.z = lerp(0.16, 0, b); }
  }
  rig.rotation.set(S.ipitch, S.iyaw, S.iroll + S.kick * 0.1 + S.thrust * 0.12, 'YXZ');
  rig.position.set(OFFSET.x + PIVOT.x - S.kick * 0.03 - S.thrust * 0.2, OFFSET.y + PIVOT.y + S.kick * 0.006 + S.thrust * 0.02, 0);
}

// ---------------------------------------------------------------- actions
function locked(fn) {
  return async (...a) => { if (G.busy) return; G.busy = true; try { await fn(...a); } finally { G.busy = false; hud(); } };
}
function boom() {
  noise(0.45, { type: 'lowpass', f: 3200, gain: 2.2 }); noise(1.1, { type: 'lowpass', f: 500, gain: 1.0 }); tone(150, 32, 0.35, { gain: 1.2 });
  noise(0.08, { f: 5000, q: 2, gain: 0.5 });
}
async function shot() {
  if (G.safe) { SFX.tick(0.35); await to('trigger', 0.25, 0.05, E.out); await to('trigger', 0, 0.08); return; }
  if (G.exploded || G.chamber !== 'live') { SFX.dry(); await to('trigger', 1, 0.05, E.out); await to('trigger', 0, 0.1); return; }
  await to('trigger', 1, 0.04, E.out);
  G.chamber = 'spent'; G.shots++; boom(); muzzleFx(); S.kickV += 62; hud();
  await to('trigger', 0, 0.14);
}
async function pumpCycle(back = 0.17, fwd = 0.12) {
  if (G.exploded) return;
  SFX.slideBack(); await to('pump', 1, back, E.out); SFX.clack();
  if (G.chamber !== 'empty') eject(G.chamber === 'live');
  if (G.tube > 0) { G.tube--; G.chamber = 'live'; } else G.chamber = 'empty';
  hud(); await wait(0.04);
  SFX.slideFwd(); await to('pump', 0, fwd, E.in); S.kickV += 6;
}
const fire = locked(shot);
const pump = locked(() => pumpCycle());
const firePump = locked(async () => { await shot(); await wait(0.12); await pumpCycle(); });
const slam = locked(async () => { while (G.chamber === 'live' && !G.safe && !G.exploded) { await shot(); await wait(0.05); await pumpCycle(0.1, 0.08); } });
async function loadOne() {
  if (G.tube >= CAP) return false;
  S.load = 0.001; await to('load', 0.5, 0.26, E.lin); SFX.tick(0.4); await to('load', 1, 0.16, E.lin); S.load = 0;
  SFX.magIn(); G.tube++; hud(); return true;
}
const load = locked(async () => { if (!G.exploded) await loadOne(); });
const reload = locked(async () => {
  if (G.exploded) return;
  while (G.tube < CAP) { await loadOne(); await wait(0.05); }
  if (G.chamber !== 'live') { await wait(0.1); await pumpCycle(); await loadOne(); }
});
const unload = locked(async () => { while (!G.exploded && (G.chamber !== 'empty' || G.tube > 0)) { await pumpCycle(0.12, 0.09); await wait(0.04); } });
const pressCheck = locked(async () => {
  if (G.exploded) return;
  SFX.tick(0.4); await to('pump', 0.3, 0.35, E.io); await wait(0.6); await to('pump', 0, 0.2, E.io); SFX.tick(0.5);
});
const safety = locked(async () => { G.safe = !G.safe; SFX.tick(0.5); await to('safety', G.safe ? 1 : 0, 0.08); });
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
const riser = locked(async () => { G.riserUp = !G.riserUp; SFX.tick(0.3); await to('riser', G.riserUp ? 1 : 0, 0.3, E.io); SFX.clack(); });
function dotToggle() {
  G.dot = (G.dot + 1) % 4; SFX.tick(0.3);
  P.OpticDot.visible = G.dot > 0; dotMat.color.setRGB([0, 0.55, 1.6, 4][G.dot], [0, 0.04, 0.12, 0.4][G.dot], [0, 0.02, 0.06, 0.2][G.dot]);
  P.OpticDot.scale.setScalar([1, 0.8, 1, 1.25][G.dot]); hud();
}
const strike = locked(async () => {
  if (G.exploded) return;
  await to('thrust', -0.3, 0.2, E.io); SFX.whoosh(); await to('thrust', 1, 0.1, E.out); noise(0.12, { type: 'lowpass', f: 300, gain: 0.9 }); await wait(0.08); await to('thrust', 0, 0.35, E.io);
});
const inspect = locked(async () => {
  SFX.whoosh();
  await Promise.all([to('iyaw', -0.9, 0.6), to('iroll', 0.35, 0.6), to('ipitch', 0.15, 0.6)]); await wait(0.5);
  await Promise.all([to('iyaw', 0.0, 0.5), to('ipitch', -1.15, 0.6), to('iroll', 0, 0.5)]); await wait(0.5);
  SFX.whoosh();
  await Promise.all([to('iyaw', Math.PI + 0.7, 0.8), to('ipitch', 0.1, 0.7), to('iroll', -0.3, 0.8)]); await wait(0.6);
  await Promise.all([to('iyaw', Math.PI * 2, 0.7), to('ipitch', 0, 0.6), to('iroll', 0, 0.7)]); S.iyaw = 0;
});
const spin = locked(async () => { SFX.whoosh(); await to('iroll', Math.PI * 2, 0.7, E.io); S.iroll = 0; S.kickV += 8; SFX.tick(0.4); });
const explode = locked(async () => {
  G.exploded = !G.exploded; SFX.whoosh();
  $('#labels').classList.toggle('on', G.exploded);
  await to('explode', G.exploded ? 1 : 0, 0.9, E.lin); if (!G.exploded) SFX.clack();
});

const ACTIONS = [
  ['FIRE', 'Fire', 'F', fire], ['FIRE', 'Fire + pump', 'G', firePump], ['FIRE', 'Slam fire', 'H', slam],
  ['HANDLING', 'Pump action', 'R', pump], ['HANDLING', 'Press check', 'C', pressCheck], ['HANDLING', 'Load one shell', 'M', load],
  ['HANDLING', 'Full reload', 'T', reload], ['HANDLING', 'Unload all', 'U', unload], ['HANDLING', 'Safety on / off', 'L', safety],
  ['ATTACHMENTS', 'Sight off / on', 'S', sightToggle], ['ATTACHMENTS', 'Optic brightness', 'O', dotToggle],
  ['ATTACHMENTS', 'Cheek riser up / down', 'B', riser], ['ATTACHMENTS', 'Butt strike', 'V', strike],
  ['SHOWCASE', 'Inspect', 'I', inspect], ['SHOWCASE', 'Barrel roll', 'J', spin], ['SHOWCASE', 'Exploded view', 'X', explode],
];
const PART = {
  Receiver: ['Receiver and shroud', 'click: inspect', inspect], Barrel: ['Barrel', 'click: press check', pressCheck], MagTube: ['Magazine tube', 'click: load a shell', load],
  Forend: ['Pump forend', 'click: pump', pump], Bolt: ['Bolt', 'click: pump', pump], Trigger: ['Trigger', 'click: fire', fire], Safety: ['Cross-bolt safety', 'click: toggle', safety],
  Stock: ['Thumbhole stock', 'click: butt strike', strike], Riser: ['Cheek riser', 'click: raise / lower', riser], Sight: ['Red dot sight', 'click: brightness', dotToggle],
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
  $('#ammo').textContent = `${G.tube}+${G.chamber === 'live' ? 1 : 0}`;
  const st = [];
  st.push(G.exploded ? 'FIELD-STRIPPED' : { live: 'CHAMBER LOADED', spent: 'SPENT SHELL — PUMP', empty: 'CHAMBER EMPTY' }[G.chamber]);
  st.push(G.safe ? 'SAFE' : 'HOT'); st.push(G.sight ? 'SIGHT MOUNTED' : 'IRON ONLY'); st.push(G.riserUp ? 'RISER UP' : 'RISER DOWN');
  st.push(['DOT OFF', 'DOT LOW', 'DOT MED', 'DOT HIGH'][G.dot]);
  $('#status').innerHTML = st.map((s) => `<i>${s}</i>`).join('');
  $('#shots').textContent = `SHELLS FIRED ${String(G.shots).padStart(3, '0')}`;
  for (let i = 1; i <= CAP; i++) if (P['OpticGauge' + i]) P['OpticGauge' + i].visible = i <= G.tube;
}
const VIEWS = { '3/4': [0.92, 0.16, -1.16], Left: [0, 0, -1.9], Right: [0, 0.04, 1.9], Front: [1.7, 0.08, -0.14], Rear: [-1.6, 0.25, -0.3], Top: [0.04, 1.8, -0.04], Sights: [-0.95, 0.09, 0] };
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
  for (const m of pickables) m.material.emissive.setRGB(p && m.userData.part === p ? 0.09 : 0, p && m.userData.part === p ? 0.055 : 0, p && m.userData.part === p ? 0.02 : 0);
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
const LABELS = [['Receiver', 'RECEIVER · SHROUD · LEADS', [0.2, 0.03, 0]], ['Barrel', '12 GA BARREL', [0.3, 0, 0]], ['MagTube', '5-SHELL TUBE', [0.3, -0.03, 0]],
  ['Forend', 'PUMP FOREND', [0.26, -0.05, 0]], ['Bolt', 'BOLT', [0.09, 0.015, 0]], ['Stock', 'THUMBHOLE STOCK', [-0.2, -0.08, 0]], ['Riser', 'CHEEK RISER', [-0.2, 0.04, 0]], ['Sight', 'RED DOT', [0.12, 0.075, 0]]];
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

const GROUP_OF = { Receiver: 'upper', Safety: 'upper', Stock: 'lower', Riser: 'lower', Forend: 'lower', Trigger: 'lower', Barrel: 'attach', MagTube: 'attach', Bolt: 'attach', Sight: 'attach', Shell: 'attach' };
fetch(A.glb).then((r) => r.arrayBuffer()).then((buf) => new GLTFLoader().parse(buf, '', (gltf) => {
  model = gltf.scene; model.position.copy(PIVOT).negate(); rig.add(model);
  model.traverse((o) => {
    if (o.name) P[o.name] = o;
    if (!o.isMesh) return;
    let top = o; while (top.parent && top.parent.name !== 'KnockEmDead' && top.parent !== model) top = top.parent;
    o.userData.part = top.name;
    if (o.name.startsWith('Decal')) { o.material = decalMat; o.renderOrder = 1; }
    else if (o.name === 'OpticLens') { o.material = glassMat; o.renderOrder = 2; }
    else if (o.name === 'OpticDot') { o.material = dotMat; o.renderOrder = 3; }
    else if (o.name.startsWith('OpticGauge')) o.material = gaugeMat;
    else { o.material = atlas[GROUP_OF[o.name]].clone(); o.castShadow = true; o.receiveShadow = true; if (o.name !== 'Shell') pickables.push(o); }
  });
  for (const n of Object.keys(EX)) P[n].userData.rest = P[n].position.clone();
  P.Shell.visible = false;
  for (let i = 0; i < 10; i++) { const m = P.Shell.clone(); m.visible = false; scene.add(m); shells.push({ m, v: V3(0, 0, 0), w: V3(0, 0, 0), life: 0 }); }
  loader = P.Shell.clone(); loader.visible = false; loader.castShadow = true; P.Shell.parent.add(loader);
  G.dot = 1; dotToggle(); G.sound = true; hud();
  $('#loading').classList.add('off');
  window.__gun = { S, G, P, ACTIONS, camera, controls, renderer };
}, (e) => { $('#loading').textContent = 'Load error: ' + e; }));

// ---------------------------------------------------------------- loop
const clock = new THREE.Clock(); let fpsT = 0, fpsN = 0;
function frame() {
  const dt = Math.min(clock.getDelta(), 0.05);
  stepTweens(dt);
  S.kickV += (-300 * S.kick - 22 * S.kickV) * dt; S.kick += S.kickV * dt;
  if (P.Receiver && P.Receiver.userData.rest) { pose(); stepLabels(); }
  stepShells(dt); stepFx(dt); controls.update();
  renderer.render(scene, camera);
  fpsT += dt; fpsN++; if (fpsT > 0.5) { $('#fps').textContent = Math.round(fpsN / fpsT) + ' FPS · ' + renderer.info.render.triangles.toLocaleString() + ' TRIS'; fpsT = fpsN = 0; }
  requestAnimationFrame(frame);
}
frame();
