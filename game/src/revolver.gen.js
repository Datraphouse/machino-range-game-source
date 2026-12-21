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

// Hand-cannon-specific viewer code. build.mjs splices this between the shared engine sections of main.js.
// ---------------------------------------------------------------- state
const S = { cyl: 0, open: 0, rod: 0, load: 0, hammer: 0, trigger: 0, sightOff: 0, sightFall: 0, glow: 0, explode: 0, twirl: 0, lift: 0,
  kick: 0, kickV: 0, thrust: 0, iyaw: 0, ipitch: 0, iroll: 0 };
const G = { ch: ['live', 'live', 'live', 'live', 'live', 'live'], k: 0, loadIdx: -1, cocked: false, open: false, charged: false, sight: true, dot: 2,
  exploded: false, busy: false, sound: true, shots: 0 };
const P = {};
const pickables = [];
const rig = new THREE.Group(); scene.add(rig);
const PIVOT = V3(0.022, -0.078, 0), OFFSET = V3(-0.09, 0.085, 0);
rig.position.copy(OFFSET).add(PIVOT);
camera.position.set(0.66, 0.1, -0.8);
glassMat.color.set(0x35c9c0); glassMat.opacity = 0.42;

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
const flying = []; let flyIdx = 0, model = null; const rounds = [], cases = [];
function fling(src, live) {
  const c = flying[flyIdx++ % flying.length];
  c.m.geometry = (live ? P.Round : P.Case).geometry;
  src.getWorldPosition(c.m.position); const q = rig.getWorldQuaternion(new THREE.Quaternion());
  c.v.set(-0.5 - Math.random() * 0.4, 0.25 + Math.random() * 0.35, -0.25 + Math.random() * 0.3).applyQuaternion(q);
  c.w.set(Math.random() * 8 - 4, Math.random() * 14 - 7, Math.random() * 14 - 7);
  c.life = 6; c.m.visible = true; c.m.quaternion.copy(q); c.m.scale.setScalar(1);
}
function stepFlying(dt) {
  for (const c of flying) {
    if (!c.m.visible) continue;
    c.life -= dt; if (c.life <= 0) { c.m.visible = false; continue; }
    c.v.y -= 9.81 * dt; c.m.position.addScaledVector(c.v, dt);
    c.m.rotateX(c.w.x * dt); c.m.rotateY(c.w.y * dt); c.m.rotateZ(c.w.z * dt);
    const fl = GROUND + 0.007;
    if (c.m.position.y < fl && Math.hypot(c.m.position.x, c.m.position.z) < 0.62) {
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
for (let i = 0; i < 24; i++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: smokeTex, depthWrite: false, transparent: true, opacity: 0 })); s.visible = false; scene.add(s); smokes.push({ s, v: V3(0, 0, 0), life: 0, max: 1 }); }
let smokeIdx = 0;
function muzzleFx(big) {
  const p = model.localToWorld(V3(0.268, 0, 0)); const dir = V3(1, 0, 0).applyQuaternion(rig.getWorldQuaternion(new THREE.Quaternion()));
  flash.position.copy(p).addScaledVector(dir, 0.03); flash.scale.setScalar(big ? 0.5 : 0.26);
  flash.material.color.set(big ? 0x9fe8ff : 0xffffff);
  flash.material.rotation = Math.random() * 6.28; flash.visible = true; flashT = big ? 0.11 : 0.06;
  flashLight.color.set(big ? 0x80d8ff : 0xffb060); flashLight.position.copy(p); flashLight.intensity = big ? 5 : 2.6;
  for (let i = 0; i < (big ? 12 : 7); i++) {
    const k = smokes[smokeIdx++ % smokes.length]; k.s.position.copy(p); k.s.visible = true; k.life = k.max = 0.9 + Math.random() * 0.9;
    k.v.copy(dir).multiplyScalar(0.15 + Math.random() * 0.4).add(V3((Math.random() - 0.5) * 0.1, 0.05 + Math.random() * 0.08, (Math.random() - 0.5) * 0.1));
    k.s.scale.setScalar(0.02);
  }
}
function stepFx(dt) {
  if (flashT > 0) { flashT -= dt; if (flashT <= 0) { flash.visible = false; flashLight.intensity = 0; } }
  for (const k of smokes) {
    if (!k.s.visible) continue; k.life -= dt; if (k.life <= 0) { k.s.visible = false; continue; }
    k.s.position.addScaledVector(k.v, dt); k.v.multiplyScalar(1 - 2.2 * dt); k.v.y += 0.05 * dt;
    const a = k.life / k.max; k.s.material.opacity = 0.5 * a; k.s.scale.setScalar(0.02 + 0.14 * (1 - a));
  }
}

// ---------------------------------------------------------------- pose
const EX = { // exploded offsets (x, y, z)
  Frame: [0, 0, 0], Barrel: [0.08, 0.035, 0], Module: [0.09, -0.07, 0], Cables: [0.03, -0.015, -0.09], Cylinder: [0, 0, -0.1],
  Grip: [-0.05, -0.06, 0], Trigger: [0, -0.085, 0], Hammer: [-0.06, 0.035, 0], Sight: [0, 0.075, 0],
};
function place(n, dx, dy, dz) {
  const o = P[n], r = o.userData.rest, e = EX[n], k = E.io(Math.min(Math.max(S.explode, 0), 1));
  o.position.set(r.x + dx + e[0] * k, r.y + dy + e[1] * k, r.z + dz + e[2] * k);
}
const CH = (i) => Math.PI / 2 + i * Math.PI / 3;          // chamber angle in the cylinder's own frame
const RX = -0.0276;                                       // seated round position along the cylinder axis
function syncRounds() {
  for (let i = 0; i < 6; i++) {
    const a = CH(i), y = 0.016 * Math.sin(a), z = -0.016 * Math.cos(a), st = G.ch[i];
    const x = RX - 0.03 * S.rod - (i === G.loadIdx ? 0.075 * S.load : 0);
    rounds[i].position.set(x, y, z); cases[i].position.set(x, y, z);
    rounds[i].visible = st === 'live' || i === G.loadIdx; cases[i].visible = st === 'spent';
  }
}
function pose() {
  for (const n of ['Frame', 'Barrel', 'Module', 'Cables', 'Grip']) place(n, 0, 0, 0);
  // swing-out crane: rotate the cylinder axis about a hinge line low on the left of the frame
  const phi = 1.35 * S.open, vy = -10, vz = 34;
  const y2 = vy * Math.cos(phi) + vz * Math.sin(phi), z2 = -vy * Math.sin(phi) + vz * Math.cos(phi);
  place('Cylinder', 0, (z2 - vz) * 0.001, -(y2 - vy) * 0.001);
  P.Cylinder.rotation.x = S.cyl * Math.PI / 3 - phi * 0.8;
  place('Hammer', 0, 0, 0); P.Hammer.rotation.z = 0.58 * S.hammer;
  place('Trigger', 0, 0, 0); P.Trigger.rotation.z = -0.3 * S.trigger;
  const sf = S.sightFall;
  place('Sight', -0.05 * sf, 0.05 * S.sightOff - 0.6 * sf * sf, 0.2 * sf); P.Sight.rotation.set(2.2 * sf, 0, 1.3 * sf);
  if (rounds.length) syncRounds();
  if (S.glow > 0.001 || hover !== 'Cables') { const g = S.glow * (0.8 + 0.2 * Math.sin(performance.now() * 0.03)); cableMat.emissive.setRGB(1.6 * g, 0.5 * g, 0.08 * g); }
  rig.rotation.set(S.ipitch, S.iyaw, S.iroll + S.kick * 0.16 + S.twirl - S.thrust * 0.5, 'YXZ');
  rig.position.set(OFFSET.x + PIVOT.x - S.kick * 0.016 + S.thrust * 0.1, OFFSET.y + PIVOT.y + S.kick * 0.006 + S.lift * 0.07 + S.thrust * 0.03, 0);
}
let cableMat = null;

// ---------------------------------------------------------------- actions
function locked(fn) {
  return async (...a) => { if (G.busy) return; G.busy = true; try { await fn(...a); } finally { G.busy = false; hud(); } };
}
const top = () => ((6 - (G.k % 6)) % 6);
const advance = (dur) => { G.k++; SFX.tick(0.2); return to('cyl', G.k, dur, E.io); };
function boom(big) {
  noise(0.4, { type: 'lowpass', f: 3600, gain: 2.0 }); noise(0.9, { type: 'lowpass', f: 600, gain: 0.9 }); tone(170, 36, 0.3, { gain: 1.1 });
  if (big) { tone(900, 90, 0.5, { type: 'sawtooth', gain: 0.25 }); noise(1.4, { type: 'lowpass', f: 300, gain: 1.2 }); }
}
async function cockHammer(d = 0.16) { await Promise.all([to('hammer', 1, d, E.out), advance(d)]); SFX.clack(); G.cocked = true; }
async function shot(d = 0.14) {
  if (G.exploded || G.open) { SFX.tick(0.3); return; }
  if (!G.cocked) { to('trigger', 0.7, d); await cockHammer(d); }
  G.cocked = false;
  await Promise.all([to('hammer', 0, 0.03, E.in), to('trigger', 1, 0.03)]);
  const i = top();
  if (G.ch[i] === 'live') {
    G.ch[i] = 'spent'; G.shots++; const big = G.charged; boom(big); muzzleFx(big); S.kickV += big ? 70 : 44;
    if (big) { G.charged = false; to('glow', 0, 0.6); }
  } else SFX.dry();
  hud(); await to('trigger', 0, 0.1);
}
const fire = locked(() => shot());
const fan = locked(async () => { for (let i = 0; i < 6 && !G.open && !G.exploded; i++) { await shot(0.07); await wait(0.03); } });
const cock = locked(async () => {
  if (G.exploded || G.open) return;
  if (G.cocked) { SFX.tick(0.3); await to('hammer', 0, 0.3, E.io); G.cocked = false; } else await cockHammer(0.22);
});
async function setOpen(o) {
  if (G.open === o) return;
  if (o && G.cocked) { await to('hammer', 0, 0.2); G.cocked = false; }
  if (o) { SFX.tick(0.5); await to('open', 1, 0.28, E.out); SFX.clack(); }
  else { await to('open', 0, 0.2, E.in); SFX.slideFwd(); S.kickV += 5; }
  G.open = o;
}
const openToggle = locked(async () => { if (!G.exploded) await setOpen(!G.open); });
const spinCyl = locked(async () => {
  if (G.exploded) return;
  const n = 14 + Math.floor(Math.random() * 6); G.k += n;
  const ticks = setInterval(() => SFX.tick(0.18), 60);
  await to('cyl', G.k, 1.5, E.out); clearInterval(ticks); SFX.tick(0.4);
});
async function ejectAll() {
  await setOpen(true);
  if (!G.ch.some((c) => c !== 'empty')) return;
  SFX.magOut(); await to('rod', 1, 0.1, E.out);
  for (let i = 0; i < 6; i++) { if (G.ch[i] !== 'empty') fling(G.ch[i] === 'live' ? rounds[i] : cases[i], G.ch[i] === 'live'); G.ch[i] = 'empty'; }
  hud(); await to('rod', 0, 0.15);
}
async function loadAll() {
  await setOpen(true);
  for (let i = 0; i < 6; i++) {
    if (G.ch[i] !== 'empty') continue;
    G.loadIdx = i; S.load = 1; await to('load', 0, 0.13, E.in); G.ch[i] = 'live'; G.loadIdx = -1; SFX.tick(0.45); hud();
    await wait(0.03);
  }
}
const eject = locked(async () => { if (!G.exploded) await ejectAll(); });
const load = locked(async () => { if (!G.exploded) await loadAll(); });
const reload = locked(async () => {
  if (G.exploded) return;
  await ejectAll(); await wait(0.15); await loadAll(); await wait(0.12); await setOpen(false);
});
const charge = locked(async () => {
  if (G.exploded || G.charged) return;
  tone(120, 900, 0.9, { type: 'sawtooth', gain: 0.12 }); tone(60, 240, 0.9, { gain: 0.3 });
  await to('glow', 1, 0.9, E.in); SFX.clack(); G.charged = true;
});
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
  G.dot = (G.dot + 1) % 4; SFX.tick(0.3); const L = [0, 0.5, 1.3, 3][G.dot];
  P.OpticDot.visible = G.dot > 0; dotMat.color.setRGB(0.1 * L, 1.0 * L, 0.9 * L); hud();
}
const whip = locked(async () => {
  if (G.exploded) return;
  await to('thrust', -0.35, 0.2, E.io); SFX.whoosh(); await to('thrust', 1, 0.1, E.out); noise(0.1, { type: 'lowpass', f: 320, gain: 0.9 }); await wait(0.07); await to('thrust', 0, 0.35, E.io);
});
const inspect = locked(async () => {
  SFX.whoosh();
  await Promise.all([to('iyaw', -0.9, 0.6), to('iroll', 0.35, 0.6), to('ipitch', 0.15, 0.6)]); await wait(0.5);
  await Promise.all([to('iyaw', 0.0, 0.5), to('ipitch', -1.15, 0.6), to('iroll', 0, 0.5)]); await wait(0.5);
  SFX.whoosh();
  await Promise.all([to('iyaw', Math.PI + 0.7, 0.8), to('ipitch', 0.1, 0.7), to('iroll', -0.3, 0.8)]); await wait(0.6);
  await Promise.all([to('iyaw', Math.PI * 2, 0.7), to('ipitch', 0, 0.6), to('iroll', 0, 0.7)]); S.iyaw = 0;
});
const twirl = locked(async () => {
  if (G.exploded) return;
  await setOpen(false); SFX.whoosh(); to('lift', 1, 0.25, E.out);
  const w = setInterval(() => SFX.whoosh(), 330);
  await to('twirl', -Math.PI * 6, 1.25, E.io); clearInterval(w); S.twirl = 0;
  await to('lift', 0, 0.2); S.kickV += 8; SFX.tick(0.4);
});
const explode = locked(async () => {
  if (!G.exploded) await setOpen(false);
  G.exploded = !G.exploded; SFX.whoosh();
  $('#labels').classList.toggle('on', G.exploded);
  await to('explode', G.exploded ? 1 : 0, 0.9, E.lin); if (!G.exploded) SFX.clack();
});

const ACTIONS = [
  ['FIRE', 'Fire', 'F', fire], ['FIRE', 'Fan the hammer', 'G', fan], ['FIRE', 'Cock / decock', 'C', cock], ['FIRE', 'Overcharge next shot', 'B', charge],
  ['HANDLING', 'Open / close cylinder', 'R', openToggle], ['HANDLING', 'Spin cylinder', 'S', spinCyl], ['HANDLING', 'Eject casings', 'E', eject],
  ['HANDLING', 'Load rounds', 'M', load], ['HANDLING', 'Full reload', 'T', reload],
  ['ATTACHMENTS', 'Sight off / on', 'D', sightToggle], ['ATTACHMENTS', 'Optic brightness', 'O', dotToggle], ['ATTACHMENTS', 'Pistol whip', 'V', whip],
  ['SHOWCASE', 'Inspect', 'I', inspect], ['SHOWCASE', 'Gunslinger twirl', 'J', twirl], ['SHOWCASE', 'Exploded view', 'X', explode],
];
const PART = {
  Frame: ['Frame', 'click: inspect', inspect], Barrel: ['Barrel shroud', 'click: twirl', twirl], Module: ['Capacitor module', 'click: overcharge', charge],
  Cables: ['Copper leads', 'click: overcharge', charge], Cylinder: ['Cylinder', 'click: open / close', openToggle], Grip: ['Grip', 'click: pistol whip', whip],
  Trigger: ['Trigger', 'click: fire', fire], Hammer: ['Hammer', 'click: cock / decock', cock], Sight: ['Reflex sight', 'click: brightness', dotToggle],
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
  $('#ammo').textContent = `${G.ch.filter((c) => c === 'live').length}/6`;
  const t = top(), dots = Array.from({ length: 6 }, (_, j) => ({ live: '●', spent: '◍', empty: '○' }[G.ch[(t + j) % 6]])).join(' ');
  const st = [G.exploded ? 'FIELD-STRIPPED' : G.open ? 'CYLINDER OPEN' : G.cocked ? 'HAMMER COCKED' : 'HAMMER DOWN', dots,
    G.charged ? 'OVERCHARGED' : 'NOMINAL', G.sight ? 'SIGHT MOUNTED' : 'IRON ONLY', ['DOT OFF', 'DOT LOW', 'DOT MED', 'DOT HIGH'][G.dot]];
  $('#status').innerHTML = st.map((s) => `<i>${s}</i>`).join('');
  $('#shots').textContent = `ROUNDS FIRED ${String(G.shots).padStart(3, '0')}`;
}
const VIEWS = { '3/4': [0.66, 0.1, -0.8], Left: [0, 0, -1.05], Right: [0, 0.02, 1.05], Front: [0.9, 0.03, -0.07], Rear: [-0.85, 0.12, -0.14], Top: [0.02, 0.95, -0.02], Sights: [-0.5, 0.115, 0] };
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
const LABELS = [['Frame', 'FRAME CF-A4', [-0.02, -0.05, 0]], ['Barrel', 'BARREL SHROUD', [0.2, 0.01, 0]], ['Module', 'CAPACITOR MODULE', [0.21, -0.06, 0]],
  ['Cables', 'COPPER LEADS', [0.1, -0.03, 0]], ['Cylinder', '6-SHOT CYLINDER', [0, 0.03, 0]], ['Grip', 'GRIP', [-0.06, -0.12, 0]], ['Hammer', 'HAMMER', [-0.012, 0.03, 0]], ['Sight', 'REFLEX SIGHT', [0.03, 0.055, 0]]];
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

const GROUP_OF = { Barrel: 'upper', Module: 'upper', Frame: 'lower', Grip: 'lower', Trigger: 'lower', Hammer: 'lower', Cylinder: 'attach', Cables: 'attach', Sight: 'attach', Round: 'attach', Case: 'attach' };
fetch(A.glb).then((r) => r.arrayBuffer()).then((buf) => new GLTFLoader().parse(buf, '', (gltf) => {
  model = gltf.scene; model.position.copy(PIVOT).negate(); rig.add(model);
  model.traverse((o) => {
    if (o.name) P[o.name] = o;
    if (!o.isMesh) return;
    let topo = o; while (topo.parent && topo.parent.name !== 'BigDady' && topo.parent !== model) topo = topo.parent;
    o.userData.part = topo.name;
    if (o.name.startsWith('Decal')) { o.material = decalMat; o.renderOrder = 1; }
    else if (o.name === 'OpticLens') { o.material = glassMat; o.renderOrder = 2; }
    else if (o.name === 'OpticDot') { o.material = dotMat; o.renderOrder = 3; }
    else { o.material = atlas[GROUP_OF[o.name]].clone(); o.castShadow = true; o.receiveShadow = true; if (o.name !== 'Round' && o.name !== 'Case') pickables.push(o); }
  });
  for (const n of Object.keys(EX)) P[n].userData.rest = P[n].position.clone();
  cableMat = P.Cables.material;
  P.Round.visible = false; P.Case.visible = false;
  for (let i = 0; i < 6; i++) {
    const r = new THREE.Mesh(P.Round.geometry, P.Round.material), c = new THREE.Mesh(P.Case.geometry, P.Case.material);
    r.castShadow = c.castShadow = true; P.Cylinder.add(r, c); rounds.push(r); cases.push(c);
  }
  for (let i = 0; i < 14; i++) { const m = new THREE.Mesh(P.Case.geometry, P.Case.material); m.visible = false; m.castShadow = true; scene.add(m); flying.push({ m, v: V3(0, 0, 0), w: V3(0, 0, 0), life: 0 }); }
  G.dot = 1; dotToggle(); G.sound = true; hud();
  $('#loading').classList.add('off');
  window.__gun = { S, G, P, ACTIONS, camera, controls, renderer };
}, (e) => { $('#loading').textContent = 'Load error: ' + e; }));

// ---------------------------------------------------------------- loop
const clock = new THREE.Clock(); let fpsT = 0, fpsN = 0;
function frame() {
  const dt = Math.min(clock.getDelta(), 0.05);
  stepTweens(dt);
  S.kickV += (-360 * S.kick - 24 * S.kickV) * dt; S.kick += S.kickV * dt;
  if (P.Frame && P.Frame.userData.rest) { pose(); stepLabels(); }
  stepFlying(dt); stepFx(dt); controls.update();
  renderer.render(scene, camera);
  fpsT += dt; fpsN++; if (fpsT > 0.5) { $('#fps').textContent = Math.round(fpsN / fpsT) + ' FPS · ' + renderer.info.render.triangles.toLocaleString() + ' TRIS'; fpsT = fpsN = 0; }
  requestAnimationFrame(frame);
}
frame();
