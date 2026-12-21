// Crimson Scavenger - game animation test. WASD move (Shift run), hold LMB fire, RMB-drag orbit, wheel zoom,
// H hit, K death, R reset, C colliders, T cloth on/off, [ ] time scale, 1-6 clips.
import * as THREE from 'three';
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';
import { UpperRig } from './scav_aim.js';
import { TabardCloth, san } from './scav_cloth.js';

const $ = (id) => document.getElementById(id);
const renderer = new THREE.WebGLRenderer({ antialias: true });
renderer.setPixelRatio(Math.min(devicePixelRatio, 2)); renderer.setSize(innerWidth, innerHeight);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFShadowMap;
renderer.toneMapping = THREE.AgXToneMapping; renderer.toneMappingExposure = 1.15; renderer.outputColorSpace = THREE.SRGBColorSpace;
document.body.appendChild(renderer.domElement);
const scene = new THREE.Scene(); scene.background = new THREE.Color(0x10131a); scene.fog = new THREE.Fog(0x10131a, 25, 90);
scene.environment = new THREE.PMREMGenerator(renderer).fromScene(new RoomEnvironment(), 0.04).texture; scene.environmentIntensity = 0.45;
const camera = new THREE.PerspectiveCamera(45, innerWidth / innerHeight, 0.05, 300);
addEventListener('resize', () => { camera.aspect = innerWidth / innerHeight; camera.updateProjectionMatrix(); renderer.setSize(innerWidth, innerHeight); });

// ---------- stage
scene.add(new THREE.HemisphereLight(0x9fb4d8, 0x2a2520, 0.9));
const key = new THREE.DirectionalLight(0xfff0dd, 3.2); key.position.set(-6, 12, 8); key.castShadow = true;
key.shadow.mapSize.set(2048, 2048); Object.assign(key.shadow.camera, { left: -8, right: 8, top: 8, bottom: -8, near: 1, far: 40 }); key.shadow.bias = -0.0004;
scene.add(key, key.target);
const rimA = new THREE.DirectionalLight(0x7fa6ff, 1.6); rimA.position.set(-8, 6, -10); scene.add(rimA);
const rimB = new THREE.DirectionalLight(0xff9a50, 1.8); rimB.position.set(8, 5, -8); scene.add(rimB);
function concreteTex() {
  const c = document.createElement('canvas'); c.width = c.height = 512; const g = c.getContext('2d');
  g.fillStyle = '#4a4845'; g.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 9000; i++) { const v = 55 + Math.random() * 40; g.fillStyle = `rgba(${v},${v - 2},${v - 5},${Math.random() * 0.35})`; g.fillRect(Math.random() * 512, Math.random() * 512, 1 + Math.random() * 3, 1 + Math.random() * 3); }
  g.strokeStyle = 'rgba(20,20,20,0.55)'; g.lineWidth = 3; g.strokeRect(0, 0, 512, 512);
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(40, 40); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}
const ground = new THREE.Mesh(new THREE.PlaneGeometry(160, 160), new THREE.MeshStandardMaterial({ map: concreteTex(), roughness: 0.85 }));
ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; scene.add(ground);
const props = [];
const crateMat = new THREE.MeshStandardMaterial({ color: 0x3b3f46, roughness: 0.6, metalness: 0.4 });
for (const [x, z, w, h, d] of [[-7, 9, 2, 2, 2], [-9.5, 10, 2, 3.5, 2], [8, 12, 3, 1.4, 1.6], [6, -8, 1.6, 4, 1.6], [-6, -10, 4, 2.2, 1.2]]) {
  const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), crateMat); m.position.set(x, h / 2, z); m.castShadow = m.receiveShadow = true; scene.add(m); props.push(m);
}
const wall = new THREE.Mesh(new THREE.BoxGeometry(40, 9, 1), new THREE.MeshStandardMaterial({ color: 0x2c3038, roughness: 0.9 }));
wall.position.set(0, 4.5, 30); wall.receiveShadow = true; scene.add(wall); props.push(wall);

// ---------- character
const aimPoint = new THREE.Vector3();
const state = { aimW: 0, heading: 0, pos: new THREE.Vector3(), base: new THREE.Vector3(), speed: 0, fire: false, spin: 0, dead: false, oneShot: null, ts: 1, debug: false };
let model, mixer, actions = {}, cloth, meta, barrels, muzzle, rm = {}, hipsParent, tabMeshes = [];
const loader = new GLTFLoader();
const [gltf, metaJson] = await Promise.all([loader.loadAsync('./scavenger.glb'), fetch('./scav_meta.json').then((r) => r.json())]);
meta = metaJson; model = gltf.scene; scene.add(model);
model.traverse((o) => {
  if (o.isMesh) {
    o.castShadow = true; o.receiveShadow = true; o.frustumCulled = false;
    if (o.material) { o.material.vertexColors = !!o.geometry.attributes.color; metalize(o.material); }
  }
});
function metalize(m) {   // user: red paint metallic (candy-red painted metal), gun metallic
  const RM = { HP_paint_red: [0.9, 0.34], HP_paint_red_paul: [0.9, 0.34], HP_gun_metal: [1.0, 0.3], HP_dark_metal: [1.0, 0.34], HP_steel: [1.0, 0.24], HP_gun_bore: [1.0, 0.45] };
  const v = RM[m.name]; if (!v || m.userData.metal) return; m.userData.metal = true;
  m.metalness = v[0]; m.roughness = v[1]; m.envMapIntensity = 1.6;
}
model.getObjectByName('SCAV_tabard').traverse((o) => { if (o.isSkinnedMesh) tabMeshes.push(o); });
barrels = model.getObjectByName('HP_gun_barrels'); muzzle = model.getObjectByName('SCAV_muzzle');
mixer = new THREE.AnimationMixer(model);
const hips = model.getObjectByName('mixamorigHips'); hipsParent = hips.parent;
for (const clip of gltf.animations) {
  if (clip.name === 'gun_spin' || clip.name.startsWith('video')) continue;
  // root motion: keep hip height + sway, move the character instead for one-shots (hit/death)
  const tr = clip.tracks.find((t) => t.name === 'mixamorigHips.position');
  if (tr && (clip.name === 'mx_hit' || clip.name === 'mx_death')) {
    const v = tr.values, x0 = v[0], z0 = v[2]; rm[clip.name] = { times: tr.times.slice(), x: [], z: [] };
    for (let i = 0; i < v.length; i += 3) { rm[clip.name].x.push(v[i] - x0); rm[clip.name].z.push(v[i + 2] - z0); v[i] = x0; v[i + 2] = z0; }
  }
  // barrels may carry a spin track inside rig clips - drop it, the gun spin is driven at runtime
  clip.tracks = clip.tracks.filter((t) => !t.name.startsWith('HP_gun_barrels'));
  actions[clip.name] = mixer.clipAction(clip);
}
const UPPER = /mixamorig(Spine|Neck|Head|(Left|Right)(Shoulder|Arm|ForeArm|Hand))/;
function layered(name, lowerClip, upperClip, reverse = false) {
  const D = lowerClip.duration, k = D / upperClip.duration, tr = [];
  for (const t of lowerClip.tracks) if (!UPPER.test(t.name)) {
    const c = t.clone();
    if (reverse) { const n = c.times.length, st = c.getValueSize(), tm = new Float32Array(n), vv = new Float32Array(c.values.length);
      for (let i = 0; i < n; i++) { tm[i] = D - c.times[n - 1 - i]; vv.set(c.values.subarray((n - 1 - i) * st, (n - i) * st), i * st); } c.times = tm; c.values = vv; }
    tr.push(c);
  }
  // upper: repeat the fire loop so its kicks keep their cadence, cut at the walk length
  for (const t of upperClip.tracks) if (UPPER.test(t.name)) {
    const n = Math.ceil(D / upperClip.duration) + 1, st = t.getValueSize(), tm = [], vv = [];
    for (let r = 0; r < n; r++) for (let i = 0; i < t.times.length; i++) { const tt = t.times[i] + r * upperClip.duration; if (tt > D + 1e-4 || (r && i === 0)) continue; tm.push(tt); for (let j = 0; j < st; j++) vv.push(t.values[i * st + j]); }
    const c = t.clone(); c.times = new Float32Array(tm); c.values = new Float32Array(vv); tr.push(c);
  }
  const clip = new THREE.AnimationClip(name, D, tr); actions[name] = mixer.clipAction(clip); return clip;
}
layered('walk_fire', actions.mx_walk.getClip(), actions.brace_fire.getClip());
layered('walkback_fire', actions.mx_walk.getClip(), actions.brace_fire.getClip(), true);
console.log('clips', Object.keys(actions));
for (const n of ['mx_hit', 'mx_death']) if (actions[n]) { actions[n].setLoop(THREE.LoopOnce); actions[n].clampWhenFinished = true; }
let current = null;
function play(name, fade = 0.25) {
  const a = actions[name]; if (!a || current === a) return;
  a.reset(); a.enabled = true; a.setEffectiveWeight(1); a.play();
  if (current) current.crossFadeTo(a, fade, false);
  current = a; $('clip').textContent = name;
}
mixer.addEventListener('finished', (e) => {
  if (e.action === actions.mx_hit) { commitRoot('mx_hit'); state.oneShot = null; play('mx_idle', 0.35); }
});
function rootAt(name, t) {
  const r = rm[name]; if (!r) return [0, 0]; const ts = r.times; let i = 0;
  while (i < ts.length - 1 && ts[i + 1] < t) i++;
  const j = Math.min(i + 1, ts.length - 1), f = ts[j] > ts[i] ? Math.min(1, Math.max(0, (t - ts[i]) / (ts[j] - ts[i]))) : 0;
  return [r.x[i] + (r.x[j] - r.x[i]) * f, r.z[i] + (r.z[j] - r.z[i]) * f];
}
const _rv = new THREE.Vector3();
function rootOffset(name) {
  const a = actions[name]; const [x, z] = rootAt(name, a.time);
  _rv.set(x, 0, z).applyQuaternion(hipsParent.getWorldQuaternion(new THREE.Quaternion()).premultiply(model.quaternion.clone().invert())).applyAxisAngle(new THREE.Vector3(0, 1, 0), state.heading);
  return _rv.clone();
}
function commitRoot(name) { state.base.add(rootOffset(name)); }
play('mx_idle', 0);
model.updateMatrixWorld(true);
const rig = new UpperRig(model, { gunRoot: model.getObjectByName('GUN_root'), refPose: () => { mixer.stopAllAction(); current = null; play('brace_fire', 0); mixer.update(0); } });
{ play('brace_fire', 0); mixer.update(0); model.updateMatrixWorld(true); const bm = []; model.getObjectByName('SCAV_body').traverse((o) => { if (o.isSkinnedMesh) bm.push(o); }); rig.buildTorso(bm); }
console.log('gun fit', rig.fitGun());
mixer.stopAllAction(); current = null; play('mx_idle', 0); mixer.update(0); model.updateMatrixWorld(true);
cloth = new TabardCloth(model, meta); cloth.setupBand(tabMeshes); cloth.setupGuard(tabMeshes);

// ---------- debug: capsules + cloth particles
const dbg = new THREE.Group(); scene.add(dbg); dbg.visible = false;
const capMeshes = cloth.caps.map((c) => {
  const m = new THREE.Mesh(new THREE.SphereGeometry(c.r, 12, 8), new THREE.MeshBasicMaterial({ color: 0x33ff99, wireframe: true, transparent: true, opacity: 0.3 })); dbg.add(m); return m;
});
const pGeo = new THREE.BufferGeometry(); const nP = cloth.sets.reduce((s, x) => s + x.cols.reduce((a, c) => a + c.p.length, 0), 0);
pGeo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(nP * 3), 3));
const pts = new THREE.Points(pGeo, new THREE.PointsMaterial({ color: 0xffe040, size: 0.05, depthTest: false })); dbg.add(pts);
function updateDebug() {
  const up = new THREE.Vector3(0, 1, 0);
  cloth.caps.forEach((c, i) => capMeshes[i].position.copy(c.w));
  const arr = pGeo.attributes.position.array; let k = 0;
  for (const s of cloth.sets) for (const c of s.cols) for (const p of c.p) { arr[k++] = p.x; arr[k++] = p.y; arr[k++] = p.z; }
  pGeo.attributes.position.needsUpdate = true;
}

// ---------- clip QA: every tabard vertex (skinned on the CPU) vs the leg capsules (rmax: all leg armour lies inside them)
const qa = { now: 0, max: 0, frames: 0, clipFrames: 0, log: [] };
const _sv = new THREE.Vector3(), _ca = new THREE.Vector3();
function clipCount() {
  let n = 0;
  for (const m of tabMeshes) {
    const pos = m.geometry.attributes.position;
    for (let i = 0; i < pos.count; i++) {
      m.getVertexPosition(i, _sv); _sv.applyMatrix4(m.matrixWorld);
      if (cloth.inside(_sv)) n++;
    }
  }
  return n;
}

// ---------- minigun fx
const flashMat = new THREE.MeshBasicMaterial({ color: 0xffa040, transparent: true, opacity: 0.95, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide });
const flash = new THREE.Group();
for (let k = 0; k < 3; k++) { const pl = new THREE.Mesh(new THREE.PlaneGeometry(0.28, 0.75), flashMat); pl.rotation.y = (k * Math.PI) / 3; pl.position.y = 0; flash.add(pl); }
const flashHolder = new THREE.Group(); flashHolder.add(flash); flash.rotation.x = Math.PI / 2; flash.position.z = 0.36; scene.add(flashHolder); flashHolder.visible = false;
const flashLight = new THREE.PointLight(0xff8a30, 0, 9, 1.6); scene.add(flashLight);
const tracers = []; const trMat = new THREE.LineBasicMaterial({ color: 0xffc070, transparent: true, opacity: 0.9, blending: THREE.AdditiveBlending });
const sparks = []; const spMat = new THREE.PointsMaterial({ color: 0xffb050, size: 0.12, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false });
const ray = new THREE.Raycaster();
let audio, motorOsc, motorGain;
function initAudio() {
  if (audio) return; audio = new AudioContext();
  motorOsc = audio.createOscillator(); motorOsc.type = 'sawtooth'; motorGain = audio.createGain(); motorGain.gain.value = 0;
  const lp = audio.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 900; motorOsc.connect(lp).connect(motorGain).connect(audio.destination); motorOsc.start();
}
function shotSound() {
  if (!audio) return; const t = audio.currentTime, len = 0.09;
  const buf = audio.createBuffer(1, audio.sampleRate * len, audio.sampleRate), d = buf.getChannelData(0);
  for (let i = 0; i < d.length; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / d.length, 3);
  const src = audio.createBufferSource(); src.buffer = buf; src.playbackRate.value = 0.9 + Math.random() * 0.2;
  const bp = audio.createBiquadFilter(); bp.type = 'bandpass'; bp.frequency.value = 1400 + Math.random() * 400; bp.Q.value = 0.7;
  const g = audio.createGain(); g.gain.setValueAtTime(0.5, t); g.gain.exponentialRampToValueAtTime(0.001, t + len);
  src.connect(bp).connect(g).connect(audio.destination); src.start(t);
  const o = audio.createOscillator(), og = audio.createGain(); o.frequency.setValueAtTime(140, t); o.frequency.exponentialRampToValueAtTime(45, t + 0.08);
  og.gain.setValueAtTime(0.6, t); og.gain.exponentialRampToValueAtTime(0.001, t + 0.1); o.connect(og).connect(audio.destination); o.start(t); o.stop(t + 0.12);
}
let shotT = 0;
function fireShot() {
  const a = muzzle.getWorldPosition(new THREE.Vector3()), b0 = barrels.getWorldPosition(new THREE.Vector3());
  const dir = a.clone().sub(b0).normalize(); dir.x += (Math.random() - 0.5) * 0.03; dir.y += (Math.random() - 0.5) * 0.03; dir.normalize();
  ray.set(a, dir); const hit = ray.intersectObjects([...props, ground], false)[0]; const end = hit ? hit.point : a.clone().addScaledVector(dir, 80);
  const g = new THREE.BufferGeometry().setFromPoints([a.clone().addScaledVector(dir, 0.6), end]); const l = new THREE.Line(g, trMat); scene.add(l); tracers.push({ l, life: 0.05 });
  if (hit) {
    const n = 14, pg = new THREE.BufferGeometry(), arr = new Float32Array(n * 3), vel = [];
    for (let i = 0; i < n; i++) { arr.set([hit.point.x, hit.point.y, hit.point.z], i * 3); vel.push(new THREE.Vector3().randomDirection().multiplyScalar(2 + Math.random() * 4).add(hit.face.normal.clone().multiplyScalar(3))); }
    pg.setAttribute('position', new THREE.BufferAttribute(arr, 3)); const p = new THREE.Points(pg, spMat); scene.add(p); sparks.push({ p, vel, life: 0.35 });
  }
  flashHolder.visible = true; flash.rotation.z = Math.random() * Math.PI; flash.scale.setScalar(0.7 + Math.random() * 0.6); flashLight.intensity = 60 + Math.random() * 40;
  shotSound();
}

// ---------- input + camera
const keys = {}; let mouseFire = false, orbit = false, camYaw = Math.PI, camPitch = 0.18, camDist = 8.5, lx = 0, ly = 0;
addEventListener('keydown', (e) => {
  keys[e.code] = true; initAudio();
  if (e.code === 'KeyH' && !state.dead) { state.oneShot = 'mx_hit'; play('mx_hit', 0.1); }
  if (e.code === 'KeyK' && !state.dead) { state.dead = true; state.oneShot = 'mx_death'; play('mx_death', 0.15); }
  if (e.code === 'KeyR') resetChar();
  if (e.code === 'KeyC') { state.debug = !state.debug; dbg.visible = state.debug; }
  if (e.code === 'KeyT') { cloth.enabled = !cloth.enabled; $('cloth').textContent = cloth.enabled ? 'ON' : 'OFF (rigid)'; }
  if (e.code === 'BracketLeft') state.ts = Math.max(0.1, state.ts / 2);
  if (e.code === 'BracketRight') state.ts = Math.min(1, state.ts * 2);
});
addEventListener('keyup', (e) => { keys[e.code] = false; });
renderer.domElement.addEventListener('contextmenu', (e) => e.preventDefault());
renderer.domElement.addEventListener('pointerdown', (e) => { initAudio(); if (e.button === 0) mouseFire = true; if (e.button === 2) { orbit = true; lx = e.clientX; ly = e.clientY; } });
addEventListener('pointerup', (e) => { if (e.button === 0) mouseFire = false; if (e.button === 2) orbit = false; });
addEventListener('pointermove', (e) => { if (!orbit) return; camYaw -= (e.clientX - lx) * 0.005; camPitch = Math.max(-0.3, Math.min(1.2, camPitch + (e.clientY - ly) * 0.004)); lx = e.clientX; ly = e.clientY; });
addEventListener('wheel', (e) => { camDist = Math.max(3, Math.min(20, camDist * (1 + Math.sign(e.deltaY) * 0.1))); });
document.querySelectorAll('[data-clip]').forEach((b) => b.addEventListener('click', () => {
  const n = b.dataset.clip; initAudio();
  if (n === 'mx_hit') { state.oneShot = 'mx_hit'; play('mx_hit', 0.1); } else if (n === 'mx_death') { state.dead = true; state.oneShot = 'mx_death'; play('mx_death', 0.15); }
  else { state.forced = n === 'auto' ? null : n; }
}));
function resetChar() { state.dead = false; state.oneShot = null; state.base.set(0, 0, 0); state.heading = 0; current = null; mixer.stopAllAction(); play('mx_idle', 0); cloth.reset(); qa.max = 0; qa.clipFrames = 0; qa.frames = 0; }
window.THREE = THREE; window.__scene = scene;
window.__scav = { rig, aimPoint, state, actions, play, cloth, qa, keys, setFire: (v) => (mouseFire = v), resetChar, clipCount };

// ---------- loop
const clock = new THREE.Clock(); let fpsT = 0, fpsN = 0;
const camTarget = new THREE.Vector3();
let manualDt = null;
function tick(_t, manual) {
  const rdt = manual ? manualDt : Math.min(clock.getDelta(), 0.05), dt = rdt * state.ts;
  // movement intent (camera-relative)
  let ix = (keys.KeyD ? 1 : 0) - (keys.KeyA ? 1 : 0), iz = (keys.KeyW ? 1 : 0) - (keys.KeyS ? 1 : 0);
  const firing = (mouseFire || state.forced === 'brace_fire' || state.forced === 'walk_fire') && !state.dead && !state.oneShot;
  const aimYaw = camYaw + Math.PI, aimPitch = THREE.MathUtils.clamp(-(camPitch - 0.18) * 0.9, -0.7, 0.8);
  let want = 'mx_idle', spd = 0, moveAng = null, back = false;
  if (state.forced === 'walk_fire' && !(ix || iz)) iz = 1;   // QA/button: walk forward while firing
  if (!state.dead && !state.oneShot) {
    if (ix || iz) moveAng = Math.atan2(ix, iz) + camYaw + Math.PI;
    if (firing && moveAng !== null) {   // heavy gun: walk pace, legs follow the move, the spine aims; backpedal when aiming behind the legs
      spd = meta.speed.mx_walk; back = Math.abs(wrap(aimYaw - moveAng)) > THREE.MathUtils.degToRad(100);
      want = back ? 'walkback_fire' : 'walk_fire';
      state.heading = lerpAngle(state.heading, back ? moveAng + Math.PI : moveAng, 1 - Math.exp(-dt * 5));
    } else if (firing) { want = 'brace_fire'; state.heading = lerpAngle(state.heading, aimYaw, 1 - Math.exp(-dt * 6)); }
    else if (moveAng !== null) {
      const run = keys.ShiftLeft || keys.ShiftRight; want = run ? 'mx_run' : 'mx_walk'; spd = run ? meta.speed.mx_run : meta.speed.mx_walk;
      state.heading = lerpAngle(state.heading, moveAng, 1 - Math.exp(-dt * 5));
    } else if (state.forced && state.forced !== 'walk_fire') { want = state.forced; spd = want === 'mx_run' ? meta.speed.mx_run : want === 'mx_walk' ? meta.speed.mx_walk : 0; }
    play(want);
  }
  const mvAng = back ? state.heading + Math.PI : state.heading;
  if (spd) { state.base.x += Math.sin(mvAng) * spd * dt; state.base.z += Math.cos(mvAng) * spd * dt; spd = 0; }
  state.base.x += Math.sin(state.heading) * spd * dt; state.base.z += Math.cos(state.heading) * spd * dt;
  mixer.update(dt);
  model.rotation.y = state.heading; model.position.copy(state.base);
  if (state.oneShot) model.position.add(rootOffset(state.oneShot));
  // minigun spin + fire
  state.spin += ((firing ? 1 : 0) - state.spin) * (1 - Math.exp(-dt * (firing ? 4 : 1.2)));
  barrels.rotateZ(state.spin * 34 * dt);
  model.updateMatrixWorld(true);
  // aim offset: full while firing; otherwise only when the aim is within ~120 deg of the facing
  const off = Math.abs(wrap(aimYaw - state.heading));
  const aimGoal = state.dead || state.oneShot ? 0 : firing ? 1 : THREE.MathUtils.clamp((THREE.MathUtils.degToRad(120) - off) / THREE.MathUtils.degToRad(40), 0, 1);
  state.aimW += (aimGoal - state.aimW) * (1 - Math.exp(-dt * 8));
  const gunO = rig.gun.getWorldPosition(new THREE.Vector3());
  aimPoint.set(Math.sin(aimYaw) * Math.cos(aimPitch), Math.sin(aimPitch), Math.cos(aimYaw) * Math.cos(aimPitch)).multiplyScalar(40).add(gunO);
  rig.update(aimPoint, state.aimW, 1);
  flashHolder.visible = false; flashLight.intensity *= Math.exp(-rdt * 40);
  if (firing && state.spin > 0.6) { shotT -= dt; if (shotT <= 0) { shotT = 1 / 14; fireShot(); } }
  if (audio) motorGain.gain.setTargetAtTime(state.spin * 0.05, audio.currentTime, 0.05), motorOsc.frequency.setTargetAtTime(60 + state.spin * 160, audio.currentTime, 0.05);
  muzzle.getWorldPosition(flashHolder.position); flashHolder.lookAt(flashHolder.position.clone().multiplyScalar(2).sub(barrels.getWorldPosition(new THREE.Vector3())));   // +Z along the bore
  flashLight.position.copy(flashHolder.position);
  // cloth after animation, before render
  cloth.update(dt); model.updateMatrixWorld(true);
  // fx lifetimes
  for (let i = tracers.length - 1; i >= 0; i--) { const t = tracers[i]; t.life -= rdt; if (t.life <= 0) { scene.remove(t.l); t.l.geometry.dispose(); tracers.splice(i, 1); } }
  for (let i = sparks.length - 1; i >= 0; i--) {
    const s = sparks[i]; s.life -= rdt; const a = s.p.geometry.attributes.position.array;
    s.vel.forEach((v, k) => { v.y -= 9.8 * rdt; a[k * 3] += v.x * rdt; a[k * 3 + 1] += v.y * rdt; a[k * 3 + 2] += v.z * rdt; });
    s.p.geometry.attributes.position.needsUpdate = true; if (s.life <= 0) { scene.remove(s.p); s.p.geometry.dispose(); sparks.splice(i, 1); }
  }
  // camera
  if (window.__scav.camFocus) camTarget.copy(window.__scav.camFocus()); else { hips.getWorldPosition(camTarget); camTarget.y += 0.55; }
  const cp = new THREE.Vector3(Math.sin(camYaw) * Math.cos(camPitch), Math.sin(camPitch), Math.cos(camYaw) * Math.cos(camPitch)).multiplyScalar(camDist).add(camTarget);
  camera.position.lerp(cp, 1 - Math.exp(-rdt * 10)); camera.lookAt(camTarget);
  key.position.set(camTarget.x - 6, 12, camTarget.z + 8); key.target.position.copy(camTarget);
  // QA
  cloth.updateCaps(); qa.now = clipCount(); qa.max = Math.max(qa.max, qa.now); qa.frames++; if (qa.now) qa.clipFrames++;
  if (state.debug) updateDebug();
  renderer.render(scene, camera);
  fpsN++; fpsT += rdt; if (fpsT > 0.5) { $('fps').textContent = Math.round(fpsN / fpsT); fpsN = 0; fpsT = 0; }
  $('qa').textContent = `${qa.now} now · ${qa.clipFrames}/${qa.frames} frames · max ${qa.max}`; $('qa').className = qa.now ? 'bad' : 'good';
  $('ts').textContent = state.ts.toFixed(2) + 'x';
  if (!manual) requestAnimationFrame(tick);
}
window.__scav.aimPoint = aimPoint;
window.__scav.cam = (yaw, pitch, dist) => { camYaw = yaw; camPitch = pitch; camDist = dist; };
window.__scav.renderer = renderer;
window.__scav.step = (n = 1, dt = 1 / 60) => { manualDt = dt; for (let i = 0; i < n; i++) tick(0, true); };
function wrap(a) { while (a > Math.PI) a -= 2 * Math.PI; while (a < -Math.PI) a += 2 * Math.PI; return a; }
function lerpAngle(a, b, t) { let d = ((b - a + Math.PI) % (2 * Math.PI)) - Math.PI; if (d < -Math.PI) d += 2 * Math.PI; return a + d * t; }
$('loading').remove(); $('tris').textContent = meta.tris.toLocaleString();
requestAnimationFrame(tick);
// QA frame grab (works with the pane hidden): render one step, draw + label, POST to the local receiver
window.__scav.shot = async (name, label, w = 1280, h = 720, view = null) => {
  renderer.setPixelRatio(1); renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix();
  window.__scav.step(1);
  if (view) { const sv = camera.position.clone(), sq = camera.quaternion.clone(); camera.position.copy(view.pos); camera.lookAt(view.target); renderer.render(scene, camera); camera.position.copy(sv); camera.quaternion.copy(sq); }
  const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d');
  g.drawImage(renderer.domElement, 0, 0, w, h); g.fillStyle = 'rgba(10,12,16,.75)'; g.fillRect(0, 0, w, 40);
  g.fillStyle = '#fff'; g.font = '600 18px Segoe UI,sans-serif'; g.fillText(label, 14, 26);
  return fetch('http://127.0.0.1:8720/' + name, { method: 'POST', body: c.toDataURL('image/jpeg', 0.88) });
};
