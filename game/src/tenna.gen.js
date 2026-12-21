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

// Tenna player-model viewer. build.mjs splices this between the shared engine sections of main.js.
// The characters are jointed rigs (one rigid part per body segment). Everything here is procedural:
// layered locomotion, breathing, head tracking, two-bone arm IK onto the held weapon, and a bending cape.
// ---------------------------------------------------------------- state
const S = {            // tweened scalars
  walk: 0, run: 0, crouch: 0, jump: 0, tuck: 0, aim: 0, armed: 0, stow: 0, recoil: 0, reload: 0, reloadTilt: 0, inspect: 0, melee: 0, meleeWind: 0,
  ikR: 0, ikL: 0, wave: 0, salute: 0, victory: 0, look: 0, spin: 0, kneel: 0, lhOff: 0, flinch: 0, gact: 0,
  trig: 0, slideLock: 0, cock: 0, cylOut: 0, cylSpin: 0, pump: 0, bolt: 0, boltRot: 0, charge: 0, cellOut: 0, magDrop: 0, lhK: 1, rhK: 0, flip: 0, muzzleUp: 0, turret: 0, fp: 0,
};
const G = { move: 'idle', crouched: false, gun: null, aiming: false, who: 'M', busy: false, sound: true, shots: 0, track: true, kneeling: false, lhA: 'sup', lhB: 'sup', rhB: 'bolt', hold: null, fp: false, yaw: 0, pitch: 0 };
const P = {};
const rigs = [];
const V = (x, y, z) => new THREE.Vector3(x, y, z);
camera.position.set(2.5, 1.05, -3.2);
controls.target.set(0, GROUND + 0.95, 0);
controls.minDistance = 0.6; controls.maxDistance = 9;
key.position.set(2.0, 4.2, -3.0); key.target.position.set(0, GROUND + 0.9, 0); scene.add(key.target);
Object.assign(key.shadow.camera, { left: -1.8, right: 1.8, top: 2.2, bottom: -1.2, far: 12 }); key.shadow.camera.updateProjectionMatrix();
const FLOOR_R = 2.0; floor.scale.setScalar(FLOOR_R / 0.62); ring.scale.setScalar(FLOOR_R / 0.62);
scene.environmentIntensity = 0.5; key.intensity = 1.9; rim.intensity = 0.9; renderer.toneMappingExposure = 0.92; flashLight.distance = 5;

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


// ---------------------------------------------------------------- weapons
const GUNS = {   // metres, in each gun's own frame: x = toward the muzzle, y = up
  pistol: { label: 'SIDEARM.09', long: false, grip: [0.0075, -0.068], muzzle: [0.326, 0], mag: [0.0, -0.12], auto: 1, flash: 0.1, kick: 0.6, act: ['Slide', -0.045, 0], magNode: 'Magazine', pts: { rack: [-0.005, 0.03, 0.0] }, hide: [],
    groups: { Slide: 'upper', Barrel: 'upper', Frame: 'lower', Trigger: 'lower', SlideStop: 'lower', MagRelease: 'lower', Magazine: 'lower', Suppressor: 'attach', BayoModule: 'attach', Blade: 'attach' } },
  revolver: { label: 'BIG DADY', long: false, grip: [-0.056, -0.108], muzzle: [0.268, 0], mag: [0.03, -0.02], auto: 1, flash: 0.3, kick: 1.3, act: ['Hammer', 0, 0.55], pts: { cyl: [0.03, -0.016, -0.035] }, hide: ['Round', 'Case'],
    groups: { Barrel: 'upper', Module: 'upper', Frame: 'lower', Grip: 'lower', Trigger: 'lower', Hammer: 'lower', Cylinder: 'attach', Cables: 'attach', Sight: 'attach' } },
  shotgun: { label: 'KNOCK ’EM DEAD', long: true, grip: [-0.078, -0.086], support: [0.24, -0.052], muzzle: [0.43, 0], mag: [0.1, -0.045], auto: 1, flash: 0.45, kick: 1.5, act: ['Forend', -0.07, 0], pts: { port: [0.06, -0.07, 0.0] }, hide: ['Shell'],
    groups: { Receiver: 'upper', Safety: 'upper', Stock: 'lower', Riser: 'lower', Forend: 'lower', Trigger: 'lower', Barrel: 'attach', MagTube: 'attach', Bolt: 'attach', Sight: 'attach' } },
  rifle: { label: 'MILITARY', long: true, grip: [-0.012, -0.083], support: [0.32, -0.046], muzzle: [0.656, 0.008], mag: [0.158, -0.15], auto: 4, flash: 0.3, kick: 0.7, act: ['Bolt', -0.09, 0], magNode: 'Magazine', pts: { bolt: [-0.04, 0.045, 0.0] }, hide: ['Case'],
    groups: { Receiver: 'upper', Handguard: 'upper', Stock: 'lower', Grip: 'lower', Magazine: 'lower', Trigger: 'lower', Selector: 'lower', Barrel: 'attach', Bolt: 'attach', Sight: 'attach' } },
  sniper: { label: 'RAMPAGER', long: true, grip: [-0.072, -0.09], support: [0.27, -0.072], muzzle: [0.8, 0], mag: [0.11, -0.12], auto: 1, flash: 0.6, kick: 1.9, act: ['Bolt', -0.08, 0], magNode: 'Magazine', pts: { bolt: [-0.035, 0.0, 0.055] }, scope: true, hide: ['Case'],
    groups: { Shroud: 'upper', Receiver: 'lower', Stock: 'lower', Magazine: 'lower', Trigger: 'lower', Safety: 'lower', Barrel: 'attach', Bolt: 'attach', Scope: 'attach', Turret: 'attach' } },
  charge: { label: 'PORTABLE ANTI-MATTER', long: true, grip: [-0.047, -0.084], support: [0.19, -0.062], muzzle: [0.355, 0], mag: [0.09, -0.14], auto: 1, flash: 0.5, kick: 1.0, purple: true, magNode: 'Magazine', hide: [],
    groups: { Shroud: 'upper', Receiver: 'lower', Stock: 'lower', Trigger: 'lower', Safety: 'lower', Magazine: 'attach', Barrel: 'attach', Sight: 'attach' } },
};
const tl2 = new THREE.TextureLoader();
function tex2(k, srgb) { const t = tl2.load(A[k]); t.flipY = false; t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace; t.anisotropy = 4; return t; }
const glowMat = new THREE.MeshBasicMaterial({ color: 0x8a3dff, toneMapped: false });
const ledMat = new THREE.MeshBasicMaterial({ color: 0xffc21a, toneMapped: false });
const runeMat = new THREE.MeshStandardMaterial({ color: 0x160e06, roughness: 0.85, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2, side: THREE.DoubleSide });
const gunScenes = {};
function prepGun(name, sceneG) {
  const cfg = GUNS[name], mats = {};
  for (const g of ['upper', 'lower', 'attach']) {
    const orm = tex2(`${name}_${g}_orm`, false);
    mats[g] = new THREE.MeshStandardMaterial({ map: tex2(`${name}_${g}_color`, true), normalMap: tex2(`${name}_${g}_normal`, false), normalScale: new THREE.Vector2(1, -1),
      aoMap: orm, roughnessMap: orm, metalnessMap: orm, roughness: 1, metalness: 1 });
  }
  sceneG.traverse((o) => {
    if (cfg.hide.includes(o.name)) o.visible = false;
    if (!o.isMesh) return;
    const n = o.name;
    if (n.startsWith('Decal')) { o.material = decalMat; o.renderOrder = 1; }
    else if (n.startsWith('Rune')) { o.material = runeMat; o.renderOrder = 1; }
    else if (n.startsWith('OpticLens')) { o.material = glassMat; o.renderOrder = 2; }
    else if (n === 'OpticDot') { o.material = cfg.purple ? glowMat : dotMat; }
    else if (n.startsWith('OpticLed') || n.startsWith('OpticGauge')) o.material = ledMat;
    else if (n.startsWith('Glow')) o.material = glowMat;
    else { o.material = mats[cfg.groups[n]] || mats.attach; o.castShadow = true; }
  });
  gunScenes[name] = sceneG;
}

// ---------------------------------------------------------------- rig
const DEG = Math.PI / 180;
const qT = new THREE.Quaternion(), qT2 = new THREE.Quaternion(), mT = new THREE.Matrix4(), eT = new THREE.Euler();
const vA = V(0, 0, 0), vB = V(0, 0, 0), vC = V(0, 0, 0), vD = V(0, 0, 0), vE = V(0, 0, 0);
const Q_RHAND = new THREE.Quaternion().setFromEuler(new THREE.Euler(0, 0, Math.PI / 2));                 // hand pointing along the gun, fingers round a vertical grip
const Q_UNDER = new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(V(0, 0, -1), V(-1, 0, 0), V(0, 1, 0)));   // left palm up, cupping a fore-end
function downQuat(dir, hint, out) {             // orientation whose local -Y runs along dir, twisted so local +X follows hint
  const y = vA.copy(dir).multiplyScalar(-1).normalize();
  const x = vB.copy(hint).addScaledVector(y, -hint.dot(y)); if (x.lengthSq() < 1e-8) x.set(1, 0, 0); x.normalize();
  const z = vC.crossVectors(x, y);
  return out.setFromRotationMatrix(mT.makeBasis(x, y, z));
}
class Rig {
  constructor(gltfScene, female, zOff) {
    this.female = female; this.root = new THREE.Group(); this.root.add(gltfScene); scene.add(this.root); this.zOff = zOff;
    this.p = {}; this.eyes = [];
    gltfScene.traverse((o) => {
      if (o.name && !this.p[o.name]) this.p[o.name] = o;
      if (!o.isMesh) return;
      o.castShadow = true; o.receiveShadow = true;
      const m = o.material = o.material.clone();
      if (m.name === 'GLOWEYE') { m.emissive = new THREE.Color(female ? 0x40e0d0 : 0x59c8ff); m.emissiveIntensity = 3; m.toneMapped = false; this.eyes.push(m); }
      if (m.name === 'HOOD') m.side = THREE.DoubleSide;
      m.envMapIntensity = 0.7;
    });
    const p = this.p;
    // ---- the resculpted body: fused skin meshes deformed by the joint nodes (custom _J/_W attributes from Blender)
    gltfScene.updateMatrixWorld(true);
    const bones = SKIN_BONES.map((n) => p[n]);
    for (const nm of ['SkinCore', 'SkinArmL', 'SkinArmR']) {
      const m = p[nm]; if (!m) continue; const g = m.geometry, n = g.attributes.position.count;
      const si = new Uint16Array(n * 4), sw = new Float32Array(n * 4);
      for (let k = 0; k < 4; k++) { const j = g.attributes['_j' + k], wv = g.attributes['_w' + k]; for (let i = 0; i < n; i++) { si[i * 4 + k] = Math.round(j.getX(i)); sw[i * 4 + k] = wv.getX(i); } g.deleteAttribute('_j' + k); g.deleteAttribute('_w' + k); }
      g.setAttribute('skinIndex', new THREE.Uint16BufferAttribute(si, 4)); g.setAttribute('skinWeight', new THREE.Float32BufferAttribute(sw, 4));
      const sm = new THREE.SkinnedMesh(g, m.material); sm.name = nm; sm.castShadow = sm.receiveShadow = true; sm.frustumCulled = false;
      m.parent.add(sm); m.parent.remove(m); sm.updateMatrixWorld(true); sm.bind(new THREE.Skeleton(bones), sm.matrixWorld); p[nm] = sm;
    }
    this.fing = {}; for (const sd of 'LR') { this.fing[sd] = [0, 1, 2, 3].map((k) => [0, 1, 2].map((j) => p[`Fing${k}_${j}${sd}`])); this.fing[sd].push([0, 1, 2].map((j) => p[`Thumb_${j}${sd}`])); }
    this.curl = { L: [0.3, 0.3, 0.3, 0.3, 0.2], R: [0.3, 0.3, 0.3, 0.3, 0.2] };
    p.Head.traverse((o) => o.layers.set(1));          // first-person camera skips the head + hood
    this.L1 = Math.abs(p.ForearmL.position.y); this.L2 = Math.abs(p.HandL.position.y);
    this.rest = {}; for (const n in p) this.rest[n] = p[n].position.clone();
    // cape: remember rest positions so it can be bent every frame
    this.capeMeshes = []; p.Cape.traverse((o) => { if (o.isMesh) { const a = o.geometry.attributes.position; this.capeMeshes.push({ o, rest: a.array.slice(), a }); } });
    let top = -1e9, bot = 1e9; for (const c of this.capeMeshes) for (let i = 1; i < c.rest.length; i += 3) { top = Math.max(top, c.rest[i]); bot = Math.min(bot, c.rest[i]); }
    this.capeTop = top; this.capeBot = bot; this.cape = { back: 0, backV: 0, side: 0, sideV: 0, lift: 0, liftV: 0 }; this.prev = { yaw: 0, y: 0 };
    this.gunHold = new THREE.Group(); p.Torso.add(this.gunHold); this.gun = null; this.gunName = null;
    this.headYaw = 0; this.headPitch = 0; this.blink = 0; this.nextBlink = 2 + Math.random() * 3;
    this.fk = { R: [new THREE.Quaternion(), new THREE.Quaternion(), new THREE.Quaternion()], L: [new THREE.Quaternion(), new THREE.Quaternion(), new THREE.Quaternion()] };
  }
  setGun(name) {
    if (this.gun) this.gunHold.remove(this.gun);
    this.gun = null; this.gunName = name;
    this.gp = null;
    if (name) {
      this.gun = gunScenes[name].clone(true); this.gunHold.add(this.gun);
      const cfg = GUNS[name]; this.gp = {};
      this.gun.traverse((o) => {
        if (cfg.act && o.name === cfg.act[0]) this.gp.act = { o, rx: o.position.x, rz: o.rotation.z };
        if (cfg.magNode && o.name === cfg.magNode) this.gp.mag = o;
        if (['Slide', 'Hammer', 'Cylinder', 'Forend', 'Bolt', 'Magazine', 'Shell', 'Round', 'Case', 'Turret'].includes(o.name)) (this.gp.n ||= {})[o.name] = { o, p: o.position.clone(), r: o.rotation.clone() };
      });
      // sight line for aiming down sights: centre of the optic lens in the gun frame
      const box = new THREE.Box3(); this.gun.updateMatrixWorld(true); const inv = this.gun.matrixWorld.clone().invert();
      this.gun.traverse((o) => { if (o.isMesh && o.name.startsWith('OpticLens')) box.union(new THREE.Box3().setFromObject(o).applyMatrix4(inv)); });
      this.gp.sight = box.isEmpty() ? V(0.02, 0.06, 0) : box.getCenter(V(0, 0, 0)); this.gp.sightBack = box.isEmpty() ? 0 : box.min.x;
    }
  }
  // two-bone IK: put the wrist of one arm at a world position, hand at a world orientation, blended against the FK pose by w
  armIK(side, wristW, handQ, pole, w) {
    const p = this.p, up = p['UpperArm' + side], fo = p['Forearm' + side], ha = p['Hand' + side], fk = this.fk[side];
    if (w <= 0.001) return;
    up.parent.updateWorldMatrix(true, false);
    const sh = up.getWorldPosition(vD), d = vE.copy(wristW).sub(sh);
    const len = Math.min(Math.max(d.length(), 0.08), this.L1 + this.L2 - 0.004); d.normalize();
    const a = (this.L1 * this.L1 + len * len - this.L2 * this.L2) / (2 * len), h = Math.sqrt(Math.max(this.L1 * this.L1 - a * a, 0));
    const pl = V(pole.x, pole.y, pole.z).addScaledVector(d, -pole.dot(d)).normalize();
    const elbow = V(sh.x, sh.y, sh.z).addScaledVector(d, a).addScaledVector(pl, h);
    const wrist = V(sh.x, sh.y, sh.z).addScaledVector(d, len);
    const hint = V(1, 0, 0);
    // upper arm
    downQuat(V(elbow.x - sh.x, elbow.y - sh.y, elbow.z - sh.z).normalize(), hint, qT);
    up.parent.getWorldQuaternion(qT2).invert(); qT.premultiply(qT2); up.quaternion.copy(fk[0]).slerp(qT, w); up.updateWorldMatrix(false, false);
    // forearm
    downQuat(V(wrist.x - elbow.x, wrist.y - elbow.y, wrist.z - elbow.z).normalize(), hint, qT);
    up.getWorldQuaternion(qT2).invert(); qT.premultiply(qT2); fo.quaternion.copy(fk[1]).slerp(qT, w); fo.updateWorldMatrix(false, false);
    // hand
    fo.getWorldQuaternion(qT2).invert(); qT.copy(handQ).premultiply(qT2); ha.quaternion.copy(fk[2]).slerp(qT, w);
  }
}

// ---------------------------------------------------------------- animation
let phase = 0, T = 0;
const HOLD = {      // weapon pose in the torso's frame: grip position (forward, up from the waist, right) + pitch / yaw / roll
  longReady: { g: [0.2, 0.15, 0.12], r: [-0.52, 0.42, 0.12] }, longAim: { g: [0.15, 0.305, 0.135], r: [0.0, 0.0, 0.0] },
  shortReady: { g: [0.24, 0.1, 0.07], r: [-0.62, 0.22, 0.05] }, shortAim: { g: [0.46, 0.345, 0.03], r: [0.0, 0.0, 0.0] },
  fpLong: { g: [0.1, 0.285, 0.15], r: [0.03, 0.05, -0.08] }, fpShort: { g: [0.33, 0.3, 0.1], r: [0.04, 0.06, -0.06] },
  stow: { g: [-0.2, 0.2, 0.06], r: [1.35, 0.2, 0.5] }, inspect: { g: [0.26, 0.3, 0.0], r: [0.3, 1.05, 1.15] },
};
const lerp = (a, b, k) => a + (b - a) * k, clamp = (v, a, b) => Math.min(Math.max(v, a), b);
const nz = (t, f, ph = 0) => Math.sin(t * f + ph) + 0.37 * Math.sin(t * f * 2.618 + ph + 1.7);
function setE(o, x, y, z) { o.rotation.set(x, y, z); }
const SKIN_BONES = ['Pelvis', 'Torso', 'Head', 'ThighL', 'ShinL', 'FootL', 'ThighR', 'ShinR', 'FootR', 'UpperArmL', 'ForearmL', 'HandL', 'UpperArmR', 'ForearmR', 'HandR'];
const CURL = { relax: [0.28, 0.32, 0.3, 0.26, 0.15], grip: [1.25, 1.3, 1.25, 0.62, 0.9], trigger: [1.25, 1.3, 1.25, 0.95, 0.9], fore: [0.85, 0.9, 0.95, 0.8, 0.6],
  wrap: [1.15, 1.2, 1.2, 1.15, 0.7], fist: [1.6, 1.6, 1.6, 1.55, 1.1], open: [0.04, 0.03, 0.05, 0.02, -0.15], hold: [0.95, 1.0, 1.05, 0.9, 0.85], pinch: [0.6, 0.7, 0.8, 0.95, 0.9] };
function handPose(rig, sd, target, dt) {    // fingers ease toward a pose; each joint curls a little more than the one before
  const c = rig.curl[sd], sg = sd === 'L' ? -1 : 1, k = Math.min(1, dt * 14);
  for (let f = 0; f < 5; f++) {
    c[f] += (target[f] - c[f]) * k;
    const ch = rig.fing[sd][f]; if (!ch[0]) continue;
    if (f < 4) { const sp = (f - 1.5) * 0.05 * (1 - Math.min(c[f], 1)); ch[0].rotation.set(sg * c[f] * 0.95, 0, sp); ch[1].rotation.set(sg * c[f] * 1.25, 0, 0); ch[2].rotation.set(sg * c[f] * 0.85, 0, 0); }
    else { ch[0].rotation.set(sg * c[f] * 0.45, 0, -0.35 * c[f]); ch[1].rotation.set(sg * c[f] * 0.55, 0, 0); ch[2].rotation.set(sg * c[f] * 0.6, 0, 0); }
  }
}
const mixPose = (a, b, k) => a.map((v, i) => v + (b[i] - v) * k);
function animate(rig, dt) {
  const p = rig.p, sx = rig.female ? 0.955 : 1, cfg = rig.gunName ? GUNS[rig.gunName] : null;
  const w = S.walk, r = S.run, mv = Math.max(w, r), cr = S.crouch, kn = S.kneel;
  const sp = Math.sin(phase), cp = Math.cos(phase), t = T;
  const breath = Math.sin(t * 1.5), breath2 = Math.sin(t * 1.5 - 0.9), armedW = S.armed, aim = S.aim;
  // ---- pelvis + spine
  const lean = -0.05 * w - 0.3 * r - 0.34 * cr - 0.12 * kn - 0.03 * S.recoil + 0.25 * S.meleeWind - 0.45 * S.melee * 0.3;
  const sway = (0.035 * w + 0.05 * r) * sp, twist = (0.09 * w + 0.16 * r) * sp;
  const shift = (1 - mv) * (1 - cr) * 0.03 * Math.sin(t * 0.45);                          // idle weight shift
  const lag = rig.lag || (rig.lag = { tw: 0, sw: 0, hw: 0 });                             // overlap: spine trails the COG, head trails the spine
  lag.tw += (twist - lag.tw) * Math.min(1, dt * 9); lag.sw += (sway - lag.sw) * Math.min(1, dt * 9); lag.hw += (lag.tw - lag.hw) * Math.min(1, dt * 6);
  setE(p.Pelvis, sway + shift, twist + S.spin * Math.PI * 2, lean * 0.45);
  const bladed = -0.34 * aim * armedW * (cfg && cfg.long ? 1 : 0.25);
  setE(p.Torso, -lag.sw * 1.5 - shift * 0.8, -lag.tw * 1.7 + bladed + 0.5 * S.meleeWind - 0.7 * S.melee + 0.25 * S.look * Math.sin(t * 1.3) + 0.006 * nz(t, 0.7, 1),
    lean * 0.55 + 0.012 * breath - 0.02 * (1 - mv) + 0.1 * S.flinch + 0.05 * S.recoil * (cfg ? cfg.kick : 0) + G.pitch * S.fp);
  p.Torso.position.y = rig.rest.Torso.y + 0.004 * breath * sx;
  // ---- legs
  for (const [sd, s, ph] of [['L', -1, 0], ['R', 1, Math.PI]]) {
    const sn = Math.sin(phase + ph), cs = Math.cos(phase + ph);
    let hip = w * 0.44 * sn + r * (0.72 * sn + 0.18), knee = -(w * (0.14 + 0.62 * Math.max(0, cs)) + r * (0.35 + 1.25 * Math.max(0, cs + 0.15)));
    hip += 0.95 * cr; knee += -1.75 * cr;
    if (kn > 0) { if (s > 0) { hip = lerp(hip, 0.15, kn); knee = lerp(knee, -1.75, kn); } else { hip = lerp(hip, 1.45, kn); knee = lerp(knee, -1.5, kn); } }
    hip += 0.75 * S.tuck; knee -= 1.3 * S.tuck;
    const splay = s * (0.07 + 0.05 * cr) - sway - shift;
    setE(p['Thigh' + sd], splay, -s * 0.06, hip - lean * 0.45);
    setE(p['Shin' + sd], 0, 0, knee);
    const toe = (w * 0.3 + r * 0.45) * Math.max(0, -cs) - (w * 0.22 + r * 0.2) * Math.max(0, sn);
    setE(p['Foot' + sd], -splay, 0, -(hip + knee) * (1 - 0.35 * kn * (s > 0 ? 1 : 0)) - toe + 0.45 * S.tuck + (s > 0 ? 0.55 * kn : 0));
  }
  // ---- head: stabilise against the spine, track the camera, glance about
  let ty = 0, tp = 0;
  if (G.track) {
    p.Torso.updateWorldMatrix(true, false); const hw = p.Head.getWorldPosition(vA); const d = vB.copy(camera.position).sub(hw);
    const tq = p.Torso.getWorldQuaternion(qT).invert(); d.applyQuaternion(tq);
    ty = clamp(Math.atan2(-d.z, d.x), -0.75, 0.75) * 0.7; tp = clamp(Math.atan2(d.y, Math.hypot(d.x, d.z)), -0.4, 0.4) * 0.5;
  }
  ty = lerp(ty, 0.33, aim * armedW * (cfg && cfg.long ? 1 : 0.2)) + 0.75 * S.look * Math.sin(t * 1.3) + 0.5 * S.inspect * 0;
  tp = lerp(tp, -0.03, aim * armedW) - 0.35 * S.inspect - 0.2 * S.reload;
  rig.headYaw += (ty - rig.headYaw) * Math.min(1, dt * 5); rig.headPitch += (tp - rig.headPitch) * Math.min(1, dt * 5);
  setE(p.Head, 0.06 * aim * armedW * (cfg && cfg.long ? 1 : 0), rig.headYaw + lag.hw * 0.7 + 0.01 * nz(t, 0.55, 4),
    rig.headPitch - lean * 0.6 + 0.012 * breath2 + (0.02 * w + 0.035 * r) * Math.sin(phase * 2) + 0.045 * S.recoil * (cfg ? cfg.kick : 0));
  // ---- arms: forward kinematics first (swing, gestures) ...
  const emoteL = Math.max(S.wave, S.victory), emoteR = Math.max(S.salute * (1 - armedW), S.victory * (1 - armedW));
  for (const [sd, s, ph] of [['L', -1, Math.PI], ['R', 1, 0]]) {
    const sn = Math.sin(phase + ph);
    let shZ = (w * 0.42 + r * 0.75) * sn - 0.04 + 0.03 * breath, shX = s * (-0.2 - 0.05 * r + 0.012 * breath), shY = 0;   // x<0 on the right arm = away from the body
    let el = 0.22 + w * 0.15 + r * 1.25 + (w * 0.14 + r * 0.25) * Math.max(0, sn), foY = 0, hz = 0.1, hx = 0;
    if (sd === 'L') {
      if (S.wave > 0) { const k = S.wave; shZ = lerp(shZ, 0.15, k); shX = lerp(shX, 2.0, k); shY = lerp(0, Math.PI / 2, k); el = lerp(el, 0.75 + 0.42 * Math.sin(t * 8), k); hz = lerp(hz, -0.15, k); }
      if (S.salute * armedW > 0) { const k = S.salute * armedW; shZ = lerp(shZ, 0.0, k); shX = lerp(shX, 1.3, k); shY = lerp(shY, Math.PI / 2, k); el = lerp(el, 2.3, k); }
    } else if (S.salute > 0 && armedW < 1) { const k = S.salute * (1 - armedW); shZ = lerp(shZ, 0.0, k); shX = lerp(shX, -1.3, k); shY = lerp(shY, -Math.PI / 2, k); el = lerp(el, 2.3, k); }
    if (S.victory > 0 && (sd === 'L' || armedW < 0.5)) { const k = S.victory; shZ = lerp(shZ, 0.25, k); shX = lerp(shX, -s * 2.75, k); el = lerp(el, 0.3, k); }
    if (kn > 0 && sd === 'L') { shZ = lerp(shZ, 0.75, kn); el = lerp(el, 0.9, kn); }
    setE(p['UpperArm' + sd], shX, shY, shZ); setE(p['Forearm' + sd], 0, foY, el); setE(p['Hand' + sd], hx, 0, hz);
    rig.fk[sd][0].copy(p['UpperArm' + sd].quaternion); rig.fk[sd][1].copy(p['Forearm' + sd].quaternion); rig.fk[sd][2].copy(p['Hand' + sd].quaternion);
  }
  // ---- ... then the weapon and inverse kinematics on top
  rig.gunHold.visible = armedW > 0.01 && !!rig.gun;
  if (cfg && rig.gun) {
    const a0 = cfg.long ? HOLD.longReady : HOLD.shortReady, a1 = cfg.long ? HOLD.longAim : HOLD.shortAim;
    const f0 = cfg.long ? HOLD.fpLong : HOLD.fpShort, fk = S.fp;
    const g = [0, 1, 2].map((i) => lerp(lerp(a0.g[i], f0.g[i], fk), a1.g[i], aim)), rr = [0, 1, 2].map((i) => lerp(lerp(a0.r[i], f0.r[i], fk), a1.r[i], aim));
    const mix = (pose, k) => { for (let i = 0; i < 3; i++) { g[i] = lerp(g[i], pose.g[i], k); rr[i] = lerp(rr[i], pose.r[i], k); } };
    mix(HOLD.inspect, S.inspect); mix(HOLD.stow, S.stow);
    g[1] *= sx; g[2] *= rig.female ? 0.9 : 1;
    const run = r * (1 - aim);                                               // carry the weapon lower and across the body while sprinting
    rr[0] += -0.25 * run + 0.5 * S.reloadTilt + 0.16 * S.recoil * cfg.kick + 0.5 * S.meleeWind - 0.35 * S.melee; rr[1] += 0.3 * run - 0.2 * S.reloadTilt + 0.9 * S.meleeWind - 1.0 * S.melee;
    rr[2] += 0.45 * S.reloadTilt + 0.014 * nz(t, 1.1) * (1 - 0.6 * S.fp * aim) + 2.0 * S.flip; rr[0] += 0.01 * nz(t, 0.8, 2) * (1 - 0.6 * S.fp * aim) + 0.85 * S.muzzleUp;
    g[0] += -0.035 * S.recoil * cfg.kick - 0.1 * S.meleeWind + 0.22 * S.melee + 0.004 * Math.sin(t * 0.9); g[1] += 0.006 * breath + 0.012 * S.recoil * cfg.kick - 0.02 * run + (0.01 * w + 0.02 * r) * Math.sin(phase * 2);
    g[2] += 0.05 * S.meleeWind;
    const gh = rig.gunHold;
    gh.rotation.set(rr[2], rr[1] - bladed, rr[0], 'YZX');
    vA.set(cfg.grip[0], cfg.grip[1], 0).applyQuaternion(gh.quaternion);
    gh.position.set(g[0] - vA.x, g[1] - vA.y, g[2] - vA.z);
    gh.updateWorldMatrix(true, false);
    const n = (rig.gp && rig.gp.n) || {};
    // ---- moving parts of each weapon
    if (n.Slide) n.Slide.o.position.x = n.Slide.p.x - 0.045 * Math.max(S.gact, S.slideLock);
    if (n.Hammer) n.Hammer.o.rotation.z = n.Hammer.r.z + 0.55 * Math.max(S.gact, S.cock);
    if (n.Cylinder) { const c = n.Cylinder; c.o.position.set(c.p.x - 0.006 * S.cylOut, c.p.y - 0.012 * S.cylOut, c.p.z - 0.05 * S.cylOut); c.o.rotation.set(c.r.x + S.cylSpin, c.r.y, c.r.z - 0.1 * S.cylOut); }
    if (n.Forend) n.Forend.o.position.x = n.Forend.p.x - 0.07 * Math.max(S.pump, rig.gunName === 'shotgun' ? 0 : S.gact);
    if (n.Bolt) { n.Bolt.o.position.x = n.Bolt.p.x + (cfg.act ? cfg.act[1] : -0.08) * Math.max(S.gact * (cfg.scope ? 0 : 1), S.bolt); n.Bolt.o.rotation.x = n.Bolt.r.x - 1.1 * S.boltRot; }
    if (n.Turret) n.Turret.o.rotation.y = n.Turret.r.y + S.turret;
    if (cfg.purple) { const gl = clamp(0.55 + 1.6 * S.charge - 0.5 * S.cellOut + 0.12 * Math.sin(t * 4), 0.05, 3); glowMat.color.setHex(0x8a3dff).multiplyScalar(gl); }
    const gq = gh.getWorldQuaternion(new THREE.Quaternion());
    // right hand on the grip
    const hq = gq.clone().multiply(Q_RHAND), gripW = gh.localToWorld(V(cfg.grip[0], cfg.grip[1], 0));
    const wr = gripW.clone().sub(V(0, -0.095, -0.03).applyQuaternion(hq));
    if (S.rhK > 0 && cfg.pts && cfg.pts.bolt) {
      const bp = gh.localToWorld(V(...cfg.pts.bolt)).add(V(0, 0, 0).set(-0.05 * S.bolt, 0, 0).applyQuaternion(gq));
      wr.lerp(bp.sub(V(0, -0.075, 0.0).applyQuaternion(hq)), E.io(S.rhK));
    }
    rig.armIK('R', wr, hq, V(0.1, -1, 0.75), S.ikR);
    // left hand: fore-end (long guns) or wrapped round the right hand (pistols); it travels to the magazine and the belt on a reload
    const lq = cfg.long ? gq.clone().multiply(Q_UNDER) : hq.clone();
    let sup = cfg.long ? gh.localToWorld(V(cfg.support[0], cfg.support[1], 0)) : gh.localToWorld(V(cfg.grip[0] + 0.012, cfg.grip[1] - 0.012, -0.036));
    // the support hand travels between named points on the weapon and the belt (reload choreography)
    const WP = (nm) => {
      if (nm === 'sup') return cfg.long ? gh.localToWorld(V(cfg.support[0] - (rig.gunName === 'shotgun' ? 0.07 * S.pump : 0), cfg.support[1], 0)) : gh.localToWorld(V(cfg.grip[0] + 0.012, cfg.grip[1] - 0.012, -0.036));
      if (nm === 'mag') return gh.localToWorld(V(cfg.mag[0], cfg.mag[1] - 0.03 - 0.12 * S.magDrop, -0.01));
      if (nm === 'belt') return p.Pelvis.localToWorld(V(0.1, 0.06, -0.19));
      if (nm === 'pouch') return p.Torso.localToWorld(V(0.13, 0.02, -0.12));
      const q = cfg.pts && cfg.pts[nm]; return q ? gh.localToWorld(V(...q)).add(V(0, 0.03 + (nm === 'bolt' ? 0.04 : 0), -0.025).applyQuaternion(gq)) : gh.localToWorld(V(cfg.mag[0], cfg.mag[1], 0));
    };
    sup = G.lhA === G.lhB ? WP(G.lhB) : WP(G.lhA).lerp(WP(G.lhB), E.io(S.lhK));
    if (G.lhB === 'bolt' || G.lhA === 'bolt') sup.add(V(-0.06 * S.bolt, 0, 0).applyQuaternion(gq));
    if (G.lhB === 'cyl' || G.lhA === 'cyl') sup.add(V(0, -0.012, -0.05).multiplyScalar(S.cylOut).applyQuaternion(gq));
    const lw = sup.clone().sub((cfg.long ? V(0, -0.085, 0.028) : V(0, -0.095, 0.03)).applyQuaternion(lq));
    rig.armIK('L', lw, lq, V(0.1, -1, -0.6), S.ikL * (1 - S.lhOff));
    // ---- whatever the support hand carries: a magazine, a shell or a speed-loader round
    const held = { mag: n.Magazine, shell: n.Shell, round: n.Round };
    for (const [k, h] of Object.entries(held)) {
      if (!h) continue; const o = h.o;
      if (G.hold === k && S.ikL > 0.5) {
        o.visible = true; p['HandL'].updateWorldMatrix(true, false);
        const hp = p['HandL'].localToWorld(V(0.02, -0.07, -0.035)); o.parent.updateWorldMatrix(true, false); o.position.copy(o.parent.worldToLocal(hp));
        if (k === 'mag') o.position.add(V(-cfg.mag[0], -cfg.mag[1], 0).multiplyScalar(0.0).add(V(0, 0.04, 0)));
      } else if (k === 'mag') { o.visible = S.magDrop < 0.99; o.position.copy(h.p); o.position.y -= 0.35 * S.magDrop * S.magDrop; o.rotation.z = h.r.z - 0.4 * S.magDrop; }
      else { o.visible = false; o.position.copy(h.p); }
    }
    if (n.Case) { const c = n.Case; c.o.visible = S.cylOut > 0.8 && S.muzzleUp > 0.6; c.o.position.set(c.p.x, c.p.y - 0.3 * Math.max(0, S.muzzleUp - 0.6), c.p.z); }
  }
  // ---- fingers: grip the weapon, rest, wave, fist ...
  const armedHold = armedW * S.ikR, lHold = armedW * S.ikL * (1 - S.lhOff);
  let rT = mixPose(CURL.relax, S.trig > 0 || aim > 0.5 ? CURL.trigger : CURL.grip, armedHold);
  if (cfg && aim > 0.5) rT[3] = lerp(0.62, 0.95 + 0.25 * S.trig, aim);
  if (S.rhK > 0) rT = mixPose(rT, CURL.pinch, S.rhK);
  rT = mixPose(rT, CURL.open, S.salute * (1 - armedW)); rT = mixPose(rT, CURL.fist, S.victory * (1 - armedW));
  let lT = mixPose(CURL.relax, cfg && !cfg.long ? CURL.wrap : CURL.fore, lHold);
  if (G.hold) lT = mixPose(lT, G.hold === 'mag' ? CURL.hold : CURL.pinch, lHold);
  if (G.lhB === 'bolt' || G.lhB === 'rack' || G.lhB === 'cyl') lT = mixPose(lT, CURL.pinch, S.lhK * lHold);
  lT = mixPose(lT, CURL.open, Math.max(S.wave, S.salute * armedW)); lT = mixPose(lT, CURL.fist, S.victory);
  handPose(rig, 'R', rT, dt); handPose(rig, 'L', lT, dt);
  // ---- eyes
  rig.blink -= dt; rig.nextBlink -= dt; if (rig.nextBlink < 0) { rig.blink = 0.12; rig.nextBlink = 2.5 + Math.random() * 4; }
  const eg = (rig.blink > 0 ? 0.3 : 3) + 0.4 * Math.sin(t * 3.1) + 3 * S.recoil; for (const m of rig.eyes) m.emissiveIntensity = eg;
  // ---- ground the feet, then jump on top
  rig.root.position.set(0, 0, rig.zOff); rig.root.rotation.y = G.yaw * S.fp; rig.root.updateMatrixWorld(true);
  let low = 1e9; for (const sd of 'LR') { const f = p['Foot' + sd]; low = Math.min(low, f.localToWorld(vA.set(-0.075, -0.094 * sx, 0)).y, f.localToWorld(vA.set(0.2, -0.094 * sx, 0)).y, f.localToWorld(vA.set(0.06, -0.094 * sx, 0)).y); }
  rig.root.position.y = GROUND - low + S.jump * 0.42;
  // ---- cape: spring-driven bend + ripples
  const yaw = p.Pelvis.rotation.y, c = rig.cape;
  const yawV = (yaw - rig.prev.yaw) / Math.max(dt, 1e-3), yV = (rig.root.position.y - rig.prev.y) / Math.max(dt, 1e-3); rig.prev.yaw = yaw; rig.prev.y = rig.root.position.y;
  const tb = 0.02 + 0.16 * w + 0.5 * r + 0.1 * cr - lean * 0.3, ts = clamp(-yawV * 0.05, -0.5, 0.5), tlf = clamp(-yV * 0.25, -0.2, 0.8);
  c.backV += ((tb - c.back) * 40 - c.backV * 7) * dt; c.back += c.backV * dt; c.sideV += ((ts - c.side) * 30 - c.sideV * 5) * dt; c.side += c.sideV * dt;
  c.liftV += ((tlf - c.lift) * 50 - c.liftV * 6) * dt; c.lift += c.liftV * dt;
  const span = rig.capeTop - rig.capeBot, amp = 0.012 + 0.03 * mv + 0.02 * Math.abs(c.sideV);
  for (const cm of rig.capeMeshes) {
    const a = cm.a.array, re = cm.rest;
    for (let i = 0; i < re.length; i += 3) {
      const v = clamp((rig.capeTop - re[i + 1]) / span, 0, 1), v2 = v * v;
      a[i] = re[i] - c.back * v2 * 0.9 - amp * v * Math.sin(t * (2.2 + 4 * mv) + re[i + 1] * 7 + re[i + 2] * 5) - 0.05 * cr * v2;
      a[i + 1] = re[i + 1] + (c.lift * 0.45 + c.back * 0.25) * v2 + 0.05 * cr * v;
      a[i + 2] = re[i + 2] + c.side * v2 * 0.8 + amp * 0.6 * v * Math.sin(t * 1.7 + re[i + 1] * 5);
    }
    cm.a.needsUpdate = true; cm.o.geometry.computeVertexNormals();
  }
}

// ---------------------------------------------------------------- effects
function radialTex(stops) {
  const cv = document.createElement('canvas'); cv.width = cv.height = 128; const x = cv.getContext('2d');
  const g = x.createRadialGradient(64, 64, 0, 64, 64, 64); stops.forEach(([o, c]) => g.addColorStop(o, c));
  x.fillStyle = g; x.fillRect(0, 0, 128, 128); const tx = new THREE.CanvasTexture(cv); tx.colorSpace = THREE.SRGBColorSpace; return tx;
}
const flashTex = radialTex([[0, 'rgba(255,250,220,1)'], [0.25, 'rgba(255,190,90,0.9)'], [0.6, 'rgba(255,90,20,0.25)'], [1, 'rgba(255,60,0,0)']]);
const flashes = [0, 1].map(() => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: flashTex, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true })); s.visible = false; scene.add(s); return s; });
let flashT = 0;
function muzzleFx() {
  let i = 0;
  for (const rig of rigs) {
    if (!rig.root.visible || !rig.gun) continue; const cfg = GUNS[rig.gunName], f = flashes[i++];
    rig.gunHold.updateWorldMatrix(true, false); f.position.copy(rig.gunHold.localToWorld(V(cfg.muzzle[0] + 0.03, cfg.muzzle[1], 0)));
    f.scale.setScalar(cfg.flash); f.material.color.set(cfg.purple ? 0xb080ff : 0xffffff); f.material.rotation = Math.random() * 6.28; f.visible = true;
    flashLight.position.copy(f.position); flashLight.color.set(cfg.purple ? 0x9a50ff : 0xffb060); flashLight.intensity = 4 * cfg.flash + 1;
  }
  flashT = 0.06;
}

// ---------------------------------------------------------------- actions
function locked(fn) { return async (...a) => { if (G.busy) return; G.busy = true; try { await fn(...a); } finally { G.busy = false; hud(); } }; }
const step = () => { noise(0.06, { type: 'lowpass', f: 500, gain: 0.25 }); };
async function setMove(m) {
  if (G.kneeling) await kneelSet(false);
  G.move = m; hud();
  to('walk', m === 'walk' ? 1 : 0, 0.45); to('run', m === 'run' ? 1 : 0, 0.5);
  if (m === 'run' && G.aiming) aimSet(false);
}
async function aimSet(on) { if (!G.gun) return; G.aiming = on; SFX.tick(0.2); hud(); await to('aim', on ? 1 : 0, on ? 0.3 : 0.26, on ? E.back : E.io); }
async function equip(name) {
  if (G.gun === name) return;
  if (G.gun) {                                              // sling the current weapon behind the back
    if (G.aiming) { G.aiming = false; to('aim', 0, 0.2); }
    to('ikL', 0, 0.2); await to('stow', 1, 0.38, E.io); SFX.clack(); await Promise.all([to('armed', 0, 0.12), to('ikR', 0, 0.25)]);
  }
  for (const rg of rigs) rg.setGun(name);
  G.gun = name; hud();
  if (name) {
    S.stow = 1; S.armed = 1; SFX.whoosh(); to('ikR', 1, 0.2);
    await to('stow', 0, 0.4, E.back); await to('ikL', 1, 0.22); SFX.clack();
  }
}
const cycle = (d) => { const ks = Object.keys(GUNS), i = ks.indexOf(G.gun); return equip(ks[(i + d + ks.length + (i < 0 && d < 0 ? 1 : 0)) % ks.length]); };
const lh = async (to_, dur, ease = E.io) => { G.lhA = G.lhB; G.lhB = to_; S.lhK = 0; await to('lhK', 1, dur, ease); G.lhA = to_; };
async function pumpCycle() { await wait(0.08); SFX.slideBack(); await to('pump', 1, 0.11, E.out); SFX.casing(); await to('pump', 0, 0.12, E.in); SFX.slideFwd(); }
async function boltCycle() {
  await wait(0.18); await to('rhK', 1, 0.2, E.io); SFX.tick(0.4); await to('boltRot', 1, 0.09); SFX.slideBack(); await to('bolt', 1, 0.13, E.out); SFX.casing();
  await to('bolt', 0, 0.13, E.in); SFX.slideFwd(); await to('boltRot', 0, 0.08); await to('rhK', 0, 0.22, E.io);
}
async function shotOnce() {
  const cfg = GUNS[G.gun]; G.shots++;
  if (cfg.purple) { tone(1900, 160, 0.3, { type: 'sawtooth', gain: 0.25 }); noise(0.5, { type: 'lowpass', f: 1200, gain: 1.0 }); tone(130, 40, 0.3, { gain: 0.9 }); }
  else { noise(0.3 + 0.2 * cfg.kick, { type: 'lowpass', f: 3600, gain: 1.2 + 0.5 * cfg.kick }); noise(0.9, { type: 'lowpass', f: 600, gain: 0.6 + 0.3 * cfg.kick }); tone(190, 36, 0.25, { gain: 0.9 }); }
  S.trig = 1; to('trig', 0, 0.12);
  muzzleFx(); S.recoil = 1; S.gact = 1; to('gact', 0, 0.09 + 0.12 * cfg.kick, E.out); S.flinch = 0.25 * cfg.kick; to('flinch', 0, 0.3, E.out); await to('recoil', 0, 0.09 + 0.16 * cfg.kick, E.out);
}
const fire = locked(async () => {
  if (!G.gun) return;
  if (!G.aiming) await aimSet(true);
  const g = G.gun, n = GUNS[g].auto;
  if (g === 'revolver') { SFX.tick(0.5); await to('cock', 1, 0.16, E.io); S.cock = 0; }
  if (g === 'charge') { tone(140, 2400, 0.55, { type: 'sawtooth', gain: 0.12 }); await to('charge', 1, 0.55, E.in); S.charge = 0; }
  for (let i = 0; i < n; i++) { await shotOnce(); if (n > 1) await wait(0.02); }
  if (g === 'shotgun') await pumpCycle();
  if (g === 'sniper') await boltCycle();
});
// every weapon has its own reload: magazines drop and are swapped from the belt, the revolver swings its cylinder and takes a
// speed-loader, the shotgun is fed shell by shell then racked, bolt guns are worked by hand, the charge rifle swaps its cell and spins up
const seat = () => { S.recoil = 0.3; to('recoil', 0, 0.22); };
const RELOAD = {
  async pistol() {
    S.slideLock = 1; to('reloadTilt', 1, 0.28); SFX.tick(0.5); await wait(0.1);
    SFX.magOut(); await to('magDrop', 1, 0.26, E.in);                                   // thumb the release, the empty falls clear
    await lh('belt', 0.32); G.hold = 'mag'; S.magDrop = 0; SFX.tick(0.2); await wait(0.08);
    await lh('mag', 0.36); SFX.magIn(); G.hold = null; seat(); await wait(0.06);
    await lh('rack', 0.2); SFX.slideFwd(); await to('slideLock', 0, 0.07, E.in);         // slingshot the slide
    to('reloadTilt', 0, 0.3); await lh('sup', 0.28);
  },
  async revolver() {
    await lh('cyl', 0.28); SFX.tick(0.5); await to('cylOut', 1, 0.2, E.out); SFX.clack();   // thumb the latch, swing the cylinder out
    await to('muzzleUp', 1, 0.24, E.io); SFX.casing(); setTimeout(() => SFX.casing(), 70); await wait(0.25);  // muzzle up, punch the ejector
    await to('muzzleUp', 0.15, 0.2); await lh('belt', 0.3); G.hold = 'round'; await wait(0.08);
    await lh('cyl', 0.34); SFX.magIn(); G.hold = null; await wait(0.08);
    await lh('sup', 0.22); to('muzzleUp', 0, 0.2); SFX.clack(); to('cylSpin', S.cylSpin + Math.PI * 2, 0.6, E.out); await to('cylOut', 0, 0.13, E.in);   // flick shut
  },
  async shotgun() {
    await to('reloadTilt', 1, 0.3);
    for (let i = 0; i < 4; i++) {                                                          // feed four shells into the tube
      await lh('pouch', 0.24); G.hold = 'shell'; SFX.tick(0.2); await lh('port', 0.26); SFX.magIn(); G.hold = null; S.recoil = 0.12; to('recoil', 0, 0.12);
    }
    await lh('sup', 0.25); to('reloadTilt', 0, 0.3); await pumpCycle();
  },
  async rifle() {
    to('reloadTilt', 1, 0.3); await lh('mag', 0.3); G.hold = 'mag'; SFX.magOut(); await wait(0.05);   // strip the empty
    await lh('belt', 0.34); G.hold = null; S.magDrop = 1; await wait(0.12); G.hold = 'mag'; S.magDrop = 0;   // stow it, draw a fresh one
    await lh('mag', 0.34); SFX.magIn(); G.hold = null; seat(); await wait(0.08);
    to('reloadTilt', 0.4, 0.2); await lh('bolt', 0.26); SFX.slideBack(); await to('bolt', 1, 0.12, E.out); await to('bolt', 0, 0.09, E.in); SFX.slideFwd();
    to('reloadTilt', 0, 0.3); await lh('sup', 0.3);
  },
  async sniper() {
    to('reloadTilt', 0.6, 0.3); await to('rhK', 1, 0.22); SFX.tick(0.4); await to('boltRot', 1, 0.1); SFX.slideBack(); await to('bolt', 1, 0.16, E.out);
    await lh('mag', 0.3); G.hold = 'mag'; SFX.magOut(); await lh('belt', 0.32); G.hold = null; S.magDrop = 1; await wait(0.1);
    G.hold = 'mag'; S.magDrop = 0; await lh('mag', 0.34); SFX.magIn(); G.hold = null; seat();
    await lh('sup', 0.26); await to('bolt', 0, 0.14, E.in); SFX.slideFwd(); await to('boltRot', 0, 0.09); SFX.clack(); to('reloadTilt', 0, 0.3); await to('rhK', 0, 0.24);
  },
  async charge() {
    to('reloadTilt', 1, 0.3); await lh('mag', 0.3); SFX.tick(0.5); G.hold = 'mag'; to('cellOut', 1, 0.2);
    tone(900, 120, 0.4, { type: 'sawtooth', gain: 0.1 }); await lh('belt', 0.36); G.hold = null; S.magDrop = 1; await wait(0.12);
    G.hold = 'mag'; S.magDrop = 0; await lh('mag', 0.36); SFX.magIn(); G.hold = null; seat();
    tone(120, 1600, 0.7, { type: 'sawtooth', gain: 0.1 }); await to('cellOut', 0, 0.2); to('charge', 0.6, 0.35, E.out).then(() => to('charge', 0, 0.5));
    to('reloadTilt', 0, 0.3); await lh('sup', 0.3);
  },
};
const reload = locked(async () => {
  if (!G.gun) return; if (G.fp && G.aiming) await aimSet(false);
  await RELOAD[G.gun](); G.hold = null; G.lhA = G.lhB = 'sup'; S.magDrop = 0;
});
const INSPECT = {         // after raising the weapon to look at it, each one gets its own fiddle
  async pistol() { await to('slideLock', 0.35, 0.18); SFX.slideBack(); await wait(0.35); await to('slideLock', 0, 0.1); SFX.slideFwd(); await wait(0.2); SFX.whoosh(); await to('flip', 1, 0.45, E.io); await wait(0.6); await to('flip', 0, 0.45, E.io); },
  async revolver() { for (let i = 0; i < 6; i++) setTimeout(() => SFX.tick(0.35), i * 70 + 40); await to('cylSpin', S.cylSpin + Math.PI * 3, 0.6, E.out); await wait(0.3); SFX.whoosh(); await to('flip', 1, 0.45, E.io); await wait(0.5); await to('flip', 0, 0.45, E.io); },
  async shotgun() { await to('pump', 0.45, 0.2); SFX.slideBack(); await wait(0.5); await to('pump', 0, 0.12); SFX.slideFwd(); await wait(0.6); },
  async rifle() { await to('magDrop', 0.15, 0.15); SFX.magOut(); await wait(0.35); await to('magDrop', 0, 0.1); SFX.magIn(); await wait(0.2); await to('bolt', 0.35, 0.16); SFX.slideBack(); await wait(0.3); await to('bolt', 0, 0.1); SFX.slideFwd(); },
  async sniper() { for (let i = 0; i < 5; i++) { SFX.tick(0.3); await to('turret', S.turret + 0.35, 0.1); } await wait(0.4); await to('boltRot', 1, 0.12); SFX.tick(0.4); await wait(0.4); await to('boltRot', 0, 0.1); SFX.clack(); },
  async charge() { tone(200, 1400, 0.6, { type: 'sawtooth', gain: 0.08 }); await to('charge', 0.8, 0.5); await wait(0.4); await to('charge', 0, 0.7); },
};
const inspect = locked(async () => {
  if (!G.gun) return; if (G.aiming) await aimSet(false);
  const short = !GUNS[G.gun].long;
  SFX.whoosh(); if (short) to('lhOff', 1, 0.25); await to('inspect', 1, 0.5, E.io); await wait(0.25);
  await INSPECT[G.gun](); await wait(0.2);
  to('lhOff', 0, 0.3); await to('inspect', 0, 0.45, E.io);
});
const melee = locked(async () => {
  if (!G.gun) return;
  await to('meleeWind', 1, 0.22, E.io); SFX.whoosh(); to('meleeWind', 0, 0.1); await to('melee', 1, 0.1, E.out);
  noise(0.12, { type: 'lowpass', f: 300, gain: 0.9 }); await wait(0.08); await to('melee', 0, 0.35, E.io);
});
const jump = locked(async () => {
  if (G.kneeling) return;
  await to('crouch', Math.max(S.crouch, 0.45), 0.14, E.out); step();
  to('crouch', G.crouched ? 1 : 0, 0.2); to('tuck', 0.7, 0.22, E.out); await to('jump', 1, 0.3, E.out);
  to('tuck', 0, 0.26); await to('jump', 0, 0.3, E.in); step(); S.crouch = Math.max(S.crouch, 0.4); await to('crouch', G.crouched ? 1 : 0, 0.3, E.out);
});
const crouch = locked(async () => { if (G.kneeling) return; G.crouched = !G.crouched; hud(); await to('crouch', G.crouched ? 1 : 0, 0.35, E.io); });
async function kneelSet(on) { G.kneeling = on; if (on) { G.move = 'idle'; to('walk', 0, 0.3); to('run', 0, 0.3); G.crouched = false; to('crouch', 0, 0.3); } hud(); await to('kneel', on ? 1 : 0, 0.6, E.io); }
const kneel = locked(() => kneelSet(!G.kneeling));
const emote = (key, hold, sfx) => locked(async () => {
  if (key === 'wave' && G.gun) to('ikL', 0, 0.25);
  if (key === 'victory' && G.gun) { if (G.aiming) aimSet(false); to('ikL', 0, 0.25); }
  if (key === 'salute' && G.gun) to('ikL', 0, 0.25);
  if (sfx) SFX.whoosh();
  await to(key, 1, 0.4, E.io); await wait(hold); await to(key, 0, 0.4, E.io);
  if (G.gun) await to('ikL', 1, 0.25);
});
const wave = emote('wave', 1.6, true), salute = emote('salute', 1.0, false), victory = emote('victory', 1.2, true), lookAround = emote('look', 2.6, false);
const flourish = locked(async () => { SFX.whoosh(); await to('spin', 1, 0.9, E.io); S.spin = 0; step(); });
// ---------------------------------------------------------------- first person
const fpQ = new THREE.Quaternion(), Q_CAM = new THREE.Quaternion().setFromEuler(new THREE.Euler(0, -Math.PI / 2, 0)), CAM3 = { p: V(0, 0, 0), t: V(0, 0, 0) };
const cross = document.createElement('div'); cross.id = 'cross';
cross.style.cssText = 'position:fixed;left:50%;top:50%;width:22px;height:22px;margin:-11px;pointer-events:none;display:none;z-index:5;' +
  'background:linear-gradient(#e8f0ff,#e8f0ff) center/2px 8px no-repeat,linear-gradient(#e8f0ff,#e8f0ff) center/8px 2px no-repeat;opacity:.75;mix-blend-mode:difference';
document.body.appendChild(cross);
function fpSet(on) {
  if (G.fp === on) return; G.fp = on; SFX.whoosh();
  if (on) { CAM3.p.copy(camera.position); CAM3.t.copy(controls.target); G.yaw = 0; G.pitch = 0; G.trackWas = G.track; G.track = false; if (G.who === 'B') { G.who = 'M'; layout(); } }
  else { camera.position.copy(CAM3.p); controls.target.copy(CAM3.t); G.track = G.trackWas ?? true; }
  controls.enabled = !on; to('fp', on ? 1 : 0, 0.01); camera.layers[on ? 'disable' : 'enable'](1); resize(); hud();
}
let drag = null;
canvas.addEventListener('pointerdown', (e) => { if (G.fp) { drag = [e.clientX, e.clientY]; canvas.setPointerCapture(e.pointerId); } });
canvas.addEventListener('pointermove', (e) => {
  if (!G.fp || !drag) return; const sens = G.aiming ? 0.0016 : 0.0032;
  G.yaw -= (e.clientX - drag[0]) * sens; G.pitch = clamp(G.pitch - (e.clientY - drag[1]) * sens, -0.7, 0.75); drag = [e.clientX, e.clientY];
});
canvas.addEventListener('pointerup', () => { drag = null; });
function fpCamera() {
  const rig = rigs.find((r) => r.root.visible); if (!rig) return;
  rig.p.Head.updateWorldMatrix(true, false);
  const eye = rig.p.Head.localToWorld(V(0.075, 0.135, 0));

  const look = new THREE.Quaternion().setFromEuler(new THREE.Euler(G.pitch - (rig.gun ? 0.1 * S.armed : 0), G.yaw - Math.PI / 2, 0, 'YXZ'));    // camera -Z = character +X
  let k = 0, pos = eye;
  if (rig.gun && rig.gp && S.aim > 0) {                              // aim down the sights: eye on the optic's axis
    k = E.io(S.aim) * S.armed * (1 - S.inspect) * (1 - Math.min(1, S.reloadTilt + S.rhK));
    const gh = rig.gunHold, s = rig.gp.sight, rel = GUNS[rig.gunName].scope ? 0.075 : 0.16;
    const ads = gh.localToWorld(V(s.x - rel + (rig.gp.sightBack - s.x), s.y, s.z));
    const gq = gh.getWorldQuaternion(new THREE.Quaternion()).multiply(Q_CAM);
    pos = eye.clone().lerp(ads, k); look.slerp(gq, k);
  }
  camera.position.copy(pos); camera.quaternion.copy(look);
  const fov = lerp(74, rig.gunName && GUNS[rig.gunName].scope ? 22 : 52, k);
  if (Math.abs(camera.fov - fov) > 0.01) { camera.fov = fov; camera.updateProjectionMatrix(); }
  cross.style.display = k < 0.3 ? 'block' : 'none';
}
function who() { G.who = { M: 'F', F: 'B', B: 'M' }[G.who]; layout(); hud(); SFX.tick(0.3); }
function layout() {
  const [m, f] = rigs; if (!m || !f) return;
  m.root.visible = G.who !== 'F'; f.root.visible = G.who !== 'M';
  m.zOff = G.who === 'B' ? 0.5 : 0; f.zOff = G.who === 'B' ? -0.5 : 0;
}

const ACTIONS = [
  ['MOVEMENT', 'Idle', 'Q', () => setMove('idle')], ['MOVEMENT', 'Walk', 'W', () => setMove('walk')], ['MOVEMENT', 'Run', 'E', () => setMove('run')],
  ['MOVEMENT', 'Crouch / stand', 'C', crouch], ['MOVEMENT', 'Jump', 'J', jump], ['MOVEMENT', 'Kneel / rise', 'B', kneel],
  ['WEAPON', 'Next weapon', 'N', locked(() => cycle(1))], ['WEAPON', 'Holster', 'H', locked(() => equip(null))], ['WEAPON', 'Aim / lower', 'A', locked(() => aimSet(!G.aiming))],
  ['WEAPON', 'Fire', 'F', fire], ['WEAPON', 'Reload', 'R', reload], ['WEAPON', 'Inspect weapon', 'I', inspect], ['WEAPON', 'Melee strike', 'V', melee],
  ['EMOTES', 'Wave', 'G', wave], ['EMOTES', 'Salute', 'T', salute], ['EMOTES', 'Victory', 'Y', victory], ['EMOTES', 'Look around', 'L', lookAround], ['EMOTES', 'Cape flourish', 'K', flourish],
  ['VIEW', 'First person', 'P', () => fpSet(!G.fp)],
  ['MODEL', 'Male / female / both', 'M', who], ['MODEL', 'Head tracks camera', 'O', () => { G.track = !G.track; hud(); }],
];

// ---------------------------------------------------------------- UI
const panel = $('#actions'); let lastGroup = '';
for (const [grp, label, k, fn] of ACTIONS) {
  if (grp !== lastGroup) { const h = document.createElement('h3'); h.textContent = grp; panel.appendChild(h); lastGroup = grp; }
  if (grp === 'WEAPON' && label === 'Next weapon') {
    for (const [name, cfg] of Object.entries(GUNS)) {
      const b = document.createElement('button'); b.innerHTML = `<span>${cfg.label}</span><kbd>${Object.keys(GUNS).indexOf(name) + 1}</kbd>`;
      b.onclick = () => { b.blur(); locked(() => equip(name))(); }; panel.appendChild(b);
    }
  }
  const b = document.createElement('button'); b.innerHTML = `<span>${label}</span><kbd>${k}</kbd>`;
  b.onclick = () => { b.blur(); fn(); }; panel.appendChild(b);
}
addEventListener('keydown', (e) => {
  if (e.repeat || e.ctrlKey || e.metaKey || e.altKey) return;
  const a = ACTIONS.find((x) => x[2] === e.key.toUpperCase()); if (a) { a[3](); e.preventDefault(); }
  const n = '123456'.indexOf(e.key); if (n >= 0) locked(() => equip(Object.keys(GUNS)[n]))();
  if (e.key === ' ') { toggle('rotate'); e.preventDefault(); }
});
function hud() {
  $('#ammo').textContent = { M: 'MALE', F: 'FEMALE', B: 'BOTH' }[G.who];
  const st = [G.kneeling ? 'KNEELING' : G.move.toUpperCase() + (G.crouched ? ' · CROUCHED' : ''), G.gun ? GUNS[G.gun].label : 'UNARMED',
    G.gun ? (G.aiming ? 'AIMING' : 'LOW READY') : 'HANDS FREE', G.fp ? 'FIRST PERSON · DRAG TO LOOK' : G.track ? 'HEAD TRACKING' : 'HEAD FREE'];
  $('#status').innerHTML = st.map((s) => `<i>${s}</i>`).join('');
  $('#shots').textContent = `SHOTS FIRED ${String(G.shots).padStart(3, '0')}`;
}
const TGT = () => V(0, GROUND + 0.95, 0);
const VIEWS = { '3/4': [2.5, 1.05, -3.2], Front: [4.2, 0.9, 0], Left: [0, 0.9, -4.2], Right: [0, 0.9, 4.2], Back: [-4.0, 1.1, 0.6], Face: [1.25, 1.45, -0.45], Top: [0.2, 5.2, -0.1] };
for (const [n, p] of Object.entries(VIEWS)) {
  const b = document.createElement('button'); b.textContent = n; $('#views').appendChild(b);
  b.onclick = () => {
    const from = camera.position.clone(), tgt0 = controls.target.clone(), dst = V(...p), t1 = n === 'Face' ? V(0, GROUND + 1.6, 0) : TGT(); const o = { k: 0 };
    to('k', 1, 0.7, E.io, o); tweens.add({ t: 0, dur: 0.7, res() {}, fn() { camera.position.lerpVectors(from, dst, o.k); controls.target.lerpVectors(tgt0, t1, o.k); } });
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
$('#hint').textContent = 'DRAG ORBIT · SCROLL ZOOM · RIGHT-DRAG PAN · 1–6 PICK A WEAPON';

// ---------------------------------------------------------------- load
function resize() {
  const w = innerWidth, h = innerHeight;
  renderer.setPixelRatio(OPT.perf ? 1 : Math.min(devicePixelRatio, 2)); renderer.setSize(w, h, false);
  camera.aspect = w / h; camera.fov = w < h ? 46 : 32;
  if (G.fp) { camera.clearViewOffset(); camera.fov = 74; camera.near = 0.03; camera.updateProjectionMatrix(); return; }
  camera.near = 0.02;
  if (w > 820) camera.setViewOffset(w, h, -120, -10, w, h); else camera.setViewOffset(w, h, 0, 70, w, h);
  camera.updateProjectionMatrix();
}
addEventListener('resize', resize); resize();
const loadGLB = (uri) => fetch(uri).then((r) => r.arrayBuffer()).then((buf) => new Promise((res, rej) => new GLTFLoader().parse(buf, '', (g) => res(g.scene), rej)));
Promise.all([loadGLB(A.tennaM), loadGLB(A.tennaF), ...Object.keys(GUNS).map((n) => loadGLB(A[n + '_glb']).then((s) => prepGun(n, s)))]).then(([m, f]) => {
  rigs.push(new Rig(m, false, 0), new Rig(f, true, 0)); layout();
  G.sound = true; hud(); $('#loading').classList.add('off');
  window.__ch = { S, G, rigs, ACTIONS, GUNS, camera, controls, renderer, equip, fpSet, advance(sec) { for (let i = 0; i < Math.round(sec * 60); i++) tick(1 / 60); if (G.fp) fpCamera(); renderer.render(scene, camera); } };
  camera.layers.enable(1);
}).catch((e) => { $('#loading').textContent = 'Load error: ' + e; });

// ---------------------------------------------------------------- loop
const clock = new THREE.Clock(); let fpsT = 0, fpsN = 0;
function tick(dt) {
  stepTweens(dt); T += dt;
  phase += dt * Math.PI * 2 * (0.95 * S.walk + 1.45 * S.run + 0.2 * (1 - Math.max(S.walk, S.run)) * 0);
  if (rigs.length) for (const rg of rigs) if (rg.root.visible) animate(rg, dt);
  if (flashT > 0) { flashT -= dt; if (flashT <= 0) { for (const f of flashes) f.visible = false; flashLight.intensity = 0; } }
}
function frame() {
  const dt = Math.min(clock.getDelta(), 0.05);
  tick(dt); if (G.fp) fpCamera(); else controls.update(); renderer.render(scene, camera);
  fpsT += dt; fpsN++; if (fpsT > 0.5) { $('#fps').textContent = Math.round(fpsN / fpsT) + ' FPS · ' + renderer.info.render.triangles.toLocaleString() + ' TRIS'; fpsT = fpsN = 0; }
  requestAnimationFrame(frame);
}
frame();
