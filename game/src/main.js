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

// ---------------------------------------------------------------- state
const S = {
  slide: 0, trigger: 0, stop: 0, magrel: 0, mag: 0, magFall: 0, suppT: 0, suppOff: 0, suppFall: 0, blade: 0, explode: 0,
  kick: 0, kickV: 0, thrust: 0, iyaw: 0, ipitch: 0, iroll: 0,
};
const G = { rounds: 17, chambered: true, magIn: true, locked: false, supp: true, bladeOut: true, dot: 2, exploded: false, busy: false, sound: true, shots: 0 };
const P = {};            // named parts
const pickables = [];
const rig = new THREE.Group(); scene.add(rig);
const PIVOT = V3(0.0, -0.06, 0), OFFSET = V3(-0.142, 0.05, 0);
rig.position.copy(OFFSET).add(PIVOT);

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

// ---------------------------------------------------------------- effects: casings, flash, smoke
const casingGeo = new THREE.CylinderGeometry(0.0049, 0.0049, 0.019, 12, 1); casingGeo.rotateZ(Math.PI / 2);
const brass = new THREE.MeshStandardMaterial({ color: 0xc9a352, metalness: 1, roughness: 0.28 });
const casings = [];
for (let i = 0; i < 28; i++) { const m = new THREE.Mesh(casingGeo, brass); m.visible = false; m.castShadow = true; scene.add(m); casings.push({ m, v: V3(0, 0, 0), w: V3(0, 0, 0), life: 0 }); }
let casingIdx = 0;
function eject() {
  const c = casings[casingIdx++ % casings.length];
  P.Slide.localToWorld(c.m.position.set(0.092, 0.012, 0.011));
  const q = rig.getWorldQuaternion(new THREE.Quaternion());
  c.v.set(-0.35 + Math.random() * 0.3, 1.25 + Math.random() * 0.4, 1.3 + Math.random() * 0.5).applyQuaternion(q);
  c.w.set(Math.random() * 30 - 15, Math.random() * 30 - 15, 25 + Math.random() * 20);
  c.life = 5; c.m.visible = true; c.m.quaternion.copy(q);
}
function stepCasings(dt) {
  for (const c of casings) {
    if (!c.m.visible) continue;
    c.life -= dt; if (c.life <= 0) { c.m.visible = false; continue; }
    c.v.y -= 9.81 * dt; c.m.position.addScaledVector(c.v, dt);
    c.m.rotateX(c.w.x * dt); c.m.rotateY(c.w.y * dt); c.m.rotateZ(c.w.z * dt);
    const fl = GROUND + 0.005;
    if (c.m.position.y < fl && Math.hypot(c.m.position.x, c.m.position.z) < 0.62) {
      c.m.position.y = fl;
      if (c.v.y < -0.35) { SFX.casing(); c.v.y *= -0.38; c.v.x *= 0.6; c.v.z *= 0.6; c.w.multiplyScalar(0.5); }
      else { c.v.set(c.v.x * 0.9, 0, c.v.z * 0.9); c.w.multiplyScalar(0.85); }
    }
    if (c.life < 0.5) c.m.scale.setScalar(c.life / 0.5); else c.m.scale.setScalar(1);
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
for (let i = 0; i < 16; i++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: smokeTex, depthWrite: false, transparent: true, opacity: 0 })); s.visible = false; scene.add(s); smokes.push({ s, v: V3(0, 0, 0), life: 0, max: 1 }); }
let smokeIdx = 0;
function muzzleWorld() { return rig.children[0].localToWorld(V3(G.supp ? 0.326 : 0.205, 0, 0)); }
function muzzleFx() {
  const p = muzzleWorld(); const dir = V3(1, 0, 0).applyQuaternion(rig.getWorldQuaternion(new THREE.Quaternion()));
  flash.position.copy(p).addScaledVector(dir, G.supp ? 0.004 : 0.02); flash.scale.setScalar(G.supp ? 0.035 : 0.16);
  flash.material.rotation = Math.random() * 6.28; flash.visible = true; flashT = G.supp ? 0.035 : 0.06;
  flashLight.position.copy(p); flashLight.intensity = G.supp ? 0.25 : 2.2;
  for (let i = 0; i < (G.supp ? 3 : 5); i++) {
    const k = smokes[smokeIdx++ % smokes.length]; k.s.position.copy(p); k.s.visible = true; k.life = k.max = 0.9 + Math.random() * 0.8;
    k.v.copy(dir).multiplyScalar(0.12 + Math.random() * 0.25).add(V3((Math.random() - 0.5) * 0.06, 0.05 + Math.random() * 0.06, (Math.random() - 0.5) * 0.06));
    k.s.scale.setScalar(0.02);
  }
}
function stepFx(dt) {
  if (flashT > 0) { flashT -= dt; if (flashT <= 0) { flash.visible = false; flashLight.intensity = 0; } }
  for (const k of smokes) {
    if (!k.s.visible) continue; k.life -= dt; if (k.life <= 0) { k.s.visible = false; continue; }
    k.s.position.addScaledVector(k.v, dt); k.v.multiplyScalar(1 - 2.2 * dt); k.v.y += 0.05 * dt;
    const a = k.life / k.max; k.s.material.opacity = 0.5 * a; k.s.scale.setScalar(0.02 + 0.11 * (1 - a));
  }
}

// ---------------------------------------------------------------- pose
const MAGDIR = V3(-0.3746, -0.9272, 0);
const EX = { // exploded offsets (x, y, z)
  Slide: [0, 0.075, 0], Barrel: [0.015, 0.035, 0], Suppressor: [0.085, 0.035, 0], Magazine: [-0.045, -0.11, 0], BayoModule: [0.01, -0.045, 0],
  Blade: [0.05, -0.085, 0], Trigger: [0, -0.012, -0.05], SlideStop: [0, 0.01, -0.05], MagRelease: [0, 0, -0.05], Frame: [0, 0, 0],
};
function place(n, dx, dy, dz) {
  const o = P[n], r = o.userData.rest, e = EX[n], k = E.io(Math.min(Math.max(S.explode, 0), 1));
  o.position.set(r.x + dx + e[0] * k, r.y + dy + e[1] * k, r.z + dz + e[2] * k);
}
function pose() {
  const lockBack = Math.min(S.slide * 5, 1) * 0.003;
  place('Slide', -0.045 * S.slide, 0, 0);
  place('Barrel', -lockBack, 0, 0);
  place('Frame', 0, 0, 0);
  place('Trigger', 0, 0, 0); P.Trigger.rotation.z = -0.3 * S.trigger;
  place('SlideStop', 0, 0, 0); P.SlideStop.rotation.z = -0.075 * S.stop;
  place('MagRelease', 0, 0, 0.0016 * S.magrel);
  const md = 0.15 * S.mag, mf = S.magFall;
  place('Magazine', MAGDIR.x * md - 0.05 * mf, MAGDIR.y * md - 0.55 * mf * mf, 0); P.Magazine.rotation.z = -1.4 * mf;
  const sf = S.suppFall;
  place('Suppressor', -lockBack + 0.014 * S.suppT + 0.1 * S.suppOff + 0.05 * sf, -0.6 * sf * sf, 0);
  P.Suppressor.rotation.set(S.suppT * Math.PI * 6, 0, -1.2 * sf);
  place('BayoModule', 0, 0, 0);
  place('Blade', -0.044 * S.blade, 0, 0);
  rig.rotation.set(S.ipitch, S.iyaw, S.iroll + S.kick * 0.085, 'YXZ');
  rig.position.set(OFFSET.x + PIVOT.x - S.kick * 0.012 + S.thrust * 0.13, OFFSET.y + PIVOT.y + S.kick * 0.004 - S.thrust * 0.01, 0);
}

// ---------------------------------------------------------------- actions
function locked(fn) {
  return async (...a) => { if (G.busy) return; G.busy = true; try { await fn(...a); } finally { G.busy = false; hud(); } };
}
function chamberFromMag() {
  if (G.magIn && G.rounds > 0) { G.rounds--; G.chambered = true; } else G.chambered = false;
}
async function cycleSlide(back = 0.05, fwd = 0.07) {      // recoil cycle after a shot
  await to('slide', 1, back, E.out);
  eject();
  if (G.magIn && G.rounds === 0) { G.locked = true; G.chambered = false; to('stop', 1, 0.04); await to('slide', 0.93, 0.05, E.out); SFX.clack(); return; }
  chamberFromMag();
  await to('slide', 0, fwd, E.in);
}
async function shot() {
  if (G.exploded || G.locked || !G.chambered) { SFX.dry(); await to('trigger', 1, 0.05, E.out); await to('trigger', 0, 0.1); return; }
  await to('trigger', 1, 0.04, E.out);
  G.chambered = false; G.shots++; SFX.shot(G.supp); muzzleFx(); S.kickV += G.supp ? 26 : 36;
  const c = cycleSlide(); to('trigger', 0, 0.12); await c; hud();
}
const fire = locked(shot);
const burst = locked(async () => { for (let i = 0; i < 3; i++) { await shot(); await wait(0.03); } });
const magDump = locked(async () => { while (G.chambered && !G.locked && !G.exploded) { await shot(); await wait(0.02); } await shot(); });
const rack = locked(async () => {
  if (G.exploded) return;
  if (G.locked) return releaseSlide();
  SFX.slideBack(); await to('slide', 1, 0.2, E.out);
  if (G.chambered) eject();
  chamberFromMag(); hud(); await wait(0.06);
  SFX.slideFwd(); await to('slide', 0, 0.09, E.in);
});
async function releaseSlide() {
  to('stop', 0, 0.05); SFX.slideFwd(); G.locked = false; chamberFromMag(); await to('slide', 0, 0.075, E.in);
}
const lockToggle = locked(async () => {
  if (G.exploded) return;
  if (G.locked) return releaseSlide();
  SFX.slideBack(); await to('slide', 1, 0.22, E.out);
  if (G.chambered) { eject(); G.chambered = false; }
  to('stop', 1, 0.06); await wait(0.08); await to('slide', 0.93, 0.06); SFX.clack(); G.locked = true;
});
async function magOut() {
  SFX.tick(0.35); await to('magrel', 1, 0.05); SFX.magOut();
  await to('mag', 1, 0.2, E.in); to('magrel', 0, 0.1);
  await to('magFall', 1, 0.5, E.lin); P.Magazine.visible = false; G.magIn = false;
}
async function magIn() {
  S.magFall = 0; S.mag = 1.25; P.Magazine.visible = true; G.rounds = 17;
  await to('mag', 0.12, 0.26, E.out); await wait(0.05);
  SFX.magIn(); await to('mag', 0, 0.07, E.in); S.kickV += 5; G.magIn = true;
}
const magToggle = locked(async () => { if (G.exploded) return; await (G.magIn ? magOut() : magIn()); });
const reload = locked(async () => {
  if (G.exploded) return;
  if (G.magIn) { await magOut(); await wait(0.1); }
  await magIn(); await wait(0.12);
  if (G.locked) await releaseSlide();
  else if (!G.chambered) { SFX.slideBack(); await to('slide', 1, 0.18, E.out); chamberFromMag(); SFX.slideFwd(); await to('slide', 0, 0.09, E.in); }
});
const pressCheck = locked(async () => {
  if (G.exploded || G.locked) return;
  SFX.tick(0.4); await to('slide', 0.3, 0.35, E.io); await wait(0.6); await to('slide', 0, 0.2, E.io); SFX.tick(0.5);
});
const suppToggle = locked(async () => {
  if (G.supp) {
    const ticks = setInterval(() => SFX.tick(0.12), 90);
    await to('suppT', 1, 1.1, E.io); clearInterval(ticks);
    await to('suppOff', 1, 0.35, E.out);
    if (!G.exploded) { await to('suppFall', 1, 0.5, E.lin); P.Suppressor.visible = false; }
    G.supp = false;
  } else {
    S.suppFall = 0; P.Suppressor.visible = true;
    if (S.suppOff < 1) { S.suppOff = 2.2; S.suppT = 1; }
    await to('suppOff', 0, 0.45, E.out);
    const ticks = setInterval(() => SFX.tick(0.12), 90);
    await to('suppT', 0, 1.0, E.io); clearInterval(ticks); SFX.clack(); G.supp = true;
  }
});
async function bladeSet(out) {
  SFX.blade(); await to('blade', out ? 0 : 1, out ? 0.12 : 0.22, out ? E.out : E.io); SFX.clack(); G.bladeOut = out;
}
const bladeToggle = locked(() => bladeSet(!G.bladeOut));
const stab = locked(async () => {
  if (G.exploded) return;
  if (!G.bladeOut) { await bladeSet(true); await wait(0.1); }
  await to('thrust', -0.25, 0.16, E.io); SFX.whoosh(); await to('thrust', 1, 0.09, E.out); await wait(0.06); await to('thrust', 0, 0.3, E.io);
});
function dotToggle() {
  G.dot = (G.dot + 1) % 4; SFX.tick(0.3);
  P.OpticDot.visible = G.dot > 0; dotMat.color.setRGB([0, 0.55, 1.6, 4][G.dot], [0, 0.04, 0.12, 0.4][G.dot], [0, 0.02, 0.06, 0.2][G.dot]);
  P.OpticDot.scale.setScalar([1, 0.8, 1, 1.25][G.dot]); hud();
}
const inspect = locked(async () => {
  SFX.whoosh();
  await Promise.all([to('iyaw', -0.9, 0.6), to('iroll', 0.35, 0.6), to('ipitch', 0.15, 0.6)]); await wait(0.5);
  await Promise.all([to('iyaw', 0.0, 0.5), to('ipitch', -1.15, 0.6), to('iroll', 0, 0.5)]); await wait(0.5);
  SFX.whoosh();
  await Promise.all([to('iyaw', Math.PI + 0.7, 0.8), to('ipitch', 0.1, 0.7), to('iroll', -0.3, 0.8)]); await wait(0.6);
  await Promise.all([to('iyaw', Math.PI * 2, 0.7), to('ipitch', 0, 0.6), to('iroll', 0, 0.7)]); S.iyaw = 0;
});
const spin = locked(async () => {
  SFX.whoosh(); await to('ipitch', Math.PI * 2, 0.55, E.io); S.ipitch = 0; S.kickV += 8; SFX.tick(0.4);
});
const explode = locked(async () => {
  if (G.locked) await releaseSlide();
  G.exploded = !G.exploded; SFX.whoosh();
  $('#labels').classList.toggle('on', G.exploded);
  await to('explode', G.exploded ? 1 : 0, 0.9, E.lin); if (!G.exploded) SFX.clack();
});

const ACTIONS = [
  ['FIRE', 'Fire', 'F', fire], ['FIRE', 'Burst ×3', 'G', burst], ['FIRE', 'Mag dump', 'H', magDump],
  ['HANDLING', 'Rack slide', 'R', rack], ['HANDLING', 'Slide lock / release', 'L', lockToggle], ['HANDLING', 'Press check', 'C', pressCheck],
  ['HANDLING', 'Magazine out / in', 'M', magToggle], ['HANDLING', 'Full reload', 'T', reload],
  ['ATTACHMENTS', 'Suppressor off / on', 'S', suppToggle], ['ATTACHMENTS', 'Blade retract / deploy', 'B', bladeToggle],
  ['ATTACHMENTS', 'Bayonet thrust', 'V', stab], ['ATTACHMENTS', 'Optic brightness', 'O', dotToggle],
  ['SHOWCASE', 'Inspect', 'I', inspect], ['SHOWCASE', 'Flip', 'J', spin], ['SHOWCASE', 'Exploded view', 'X', explode],
];
const PART = {
  Slide: ['Slide', 'click: rack', rack], Optic: ['Reflex optic', 'click: brightness', dotToggle], Trigger: ['Trigger', 'click: fire', fire],
  Magazine: ['Magazine', 'click: drop / insert', magToggle], Suppressor: ['Suppressor', 'click: unscrew / mount', suppToggle],
  Blade: ['Bayonet blade', 'click: retract / deploy', bladeToggle], BayoModule: ['Bayonet rail module', 'click: thrust', stab],
  SlideStop: ['Slide stop', 'click: lock / release', lockToggle], MagRelease: ['Magazine catch', 'click: drop / insert', magToggle],
  Barrel: ['Threaded barrel', 'click: press check', pressCheck], Frame: ['Polymer frame', 'click: inspect', inspect],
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
  const st = [];
  st.push(G.exploded ? 'FIELD-STRIPPED' : G.locked ? 'SLIDE LOCKED' : G.chambered ? 'CHAMBER LOADED' : 'CHAMBER EMPTY');
  st.push(G.magIn ? 'MAG SEATED' : 'NO MAG'); st.push(G.supp ? 'SUPPRESSED' : 'UNSUPPRESSED');
  st.push(G.bladeOut ? 'BLADE OUT' : 'BLADE STOWED'); st.push(['DOT OFF', 'DOT LOW', 'DOT MED', 'DOT HIGH'][G.dot]);
  $('#status').innerHTML = st.map((s) => `<i>${s}</i>`).join('');
  $('#shots').textContent = `ROUNDS FIRED ${String(G.shots).padStart(3, '0')}`;
}
const VIEWS = { '3/4': [0.6, 0.09, -0.72], Left: [0, 0, -0.95], Right: [0, 0.02, 0.95], Front: [0.8, 0.03, -0.06], Rear: [-0.78, 0.1, -0.12], Top: [0.02, 0.85, -0.02], Sights: [-0.42, 0.075, 0] };
for (const [n, p] of Object.entries(VIEWS)) {
  const b = document.createElement('button'); b.textContent = n; $('#views').appendChild(b);
  b.onclick = () => {
    const from = camera.position.clone(), tgt0 = controls.target.clone(), dst = V3(...p); const o = { k: 0 };
    to('k', 1, 0.7, E.io, o); const tw = { t: 0, dur: 0.7, res() {}, fn() { camera.position.lerpVectors(from, dst, o.k); controls.target.lerpVectors(tgt0, V3(0, 0, 0), o.k); } }; tweens.add(tw);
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
  if (!h) return null;
  let part = h.object.userData.part;
  if (part === 'Slide') { const l = P.Slide.worldToLocal(h.point.clone()); if (l.y > 0.0162 && l.x > 0.012 && l.x < 0.077) part = 'Optic'; }
  return part;
}
function setHover(p) {
  if (p === hover) return; hover = p;
  for (const m of pickables) if (m.material.emissive) m.material.emissive.setScalar(0);
  if (p) { const n = p === 'Optic' ? 'Slide' : p; for (const m of pickables) if (m.userData.part === n && m.material.emissive) m.material.emissive.setRGB(0.09, 0.055, 0.02); }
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
const LABELS = [['Slide', 'SLIDE · OPTIC · COPPER LEAD', [0.1, 0.03, 0]], ['Barrel', 'THREADED BARREL', [0.14, 0, 0]], ['Suppressor', 'SUPPRESSOR SR-V114389', [0.07, 0.026, 0]],
  ['Frame', 'POLYMER FRAME', [0.02, -0.07, 0]], ['Magazine', '17-RD MAGAZINE', [-0.045, -0.115, 0]], ['BayoModule', 'RAIL MODULE', [0.125, -0.04, 0]], ['Blade', 'BAYONET BLADE', [0.215, -0.047, 0]]];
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

const GROUP_OF = { Slide: 'upper', Barrel: 'upper', Frame: 'lower', Trigger: 'lower', SlideStop: 'lower', MagRelease: 'lower', Magazine: 'lower', Suppressor: 'attach', BayoModule: 'attach', Blade: 'attach' };
fetch(A.glb).then((r) => r.arrayBuffer()).then((buf) => new GLTFLoader().parse(buf, '', (gltf) => {
  const model = gltf.scene; model.position.copy(PIVOT).negate(); rig.add(model);
  model.traverse((o) => {
    if (o.name) P[o.name] = o;
    if (!o.isMesh) return;
    let top = o; while (top.parent && top.parent.name !== 'Sidearm09' && top.parent !== model) top = top.parent;
    o.userData.part = top.name;
    if (o.name.startsWith('Decal')) { o.material = decalMat; o.renderOrder = 1; }
    else if (o.name === 'OpticLens') { o.material = glassMat; o.renderOrder = 2; }
    else if (o.name === 'OpticDot') { o.material = dotMat; o.renderOrder = 3; }
    else { o.material = atlas[GROUP_OF[o.name]].clone(); o.castShadow = true; o.receiveShadow = true; pickables.push(o); }
  });
  for (const n of Object.keys(EX)) P[n].userData.rest = P[n].position.clone();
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
  if (P.Frame) { pose(); stepLabels(); }
  stepCasings(dt); stepFx(dt); controls.update();
  renderer.render(scene, camera);
  fpsT += dt; fpsN++; if (fpsT > 0.5) { $('#fps').textContent = Math.round(fpsN / fpsT) + ' FPS · ' + renderer.info.render.triangles.toLocaleString() + ' TRIS'; fpsT = fpsN = 0; }
  requestAnimationFrame(frame);
}
frame();
