// Flight VFX ("void lift"): everything additive, palette white-hot core -> electric cyan -> violet edges.
//  jets     = two boot thrusters: outer flame cone + white core, scrolling-noise shader, length/flicker by thrust
//  particles= one pooled Points cloud (CPU sim, GPU soft sprites): embers, plasma puffs, contrail motes, ring sparks
//  rings    = launch shockwave (ground ring + air ring at the boots), landing ring
//  glow     = ground glow disc under the player (shrinks/fades with altitude) + flickering point light at the boots
//  screen   = canvas overlay: radial speed streaks + cyan/violet energy vignette (sells it in first person)
import * as THREE from 'three';

const R = Math.random, rr = (a, b) => a + (b - a) * R();
const C_CORE = new THREE.Color(0xf4fbff), C_CYAN = new THREE.Color(0x6fc8ff), C_VIO = new THREE.Color(0x3a5cff), C_MAG = new THREE.Color(0x2a50c8), C_DUST = new THREE.Color(0x8d8577), C_DUST2 = new THREE.Color(0xa8a196);

// ---------- particles
function makeParticles(scene, MAXP = 1400, soft = false) {
  const g = new THREE.BufferGeometry(), pos = new Float32Array(MAXP * 3), col = new Float32Array(MAXP * 3), sz = new Float32Array(MAXP), al = new Float32Array(MAXP);
  g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('color', new THREE.BufferAttribute(col, 3));
  g.setAttribute('size', new THREE.BufferAttribute(sz, 1)); g.setAttribute('alpha', new THREE.BufferAttribute(al, 1));
  const m = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: soft ? THREE.NormalBlending : THREE.AdditiveBlending,
    uniforms: { uScale: { value: 600 } },
    vertexShader: `attribute float size; attribute float alpha; attribute vec3 color; varying vec3 vC; varying float vA; uniform float uScale;
      void main(){ vC = color; vA = alpha; vec4 mv = modelViewMatrix * vec4(position, 1.0); vA *= mix(1.0, smoothstep(0.7, 3.6, -mv.z), smoothstep(0.03, 0.07, size)); gl_PointSize = size * uScale / max(0.05, -mv.z); gl_Position = projectionMatrix * mv; }`,
    fragmentShader: `varying vec3 vC; varying float vA;
      void main(){ vec2 p = gl_PointCoord * 2.0 - 1.0; float r = dot(p, p); if (r > 1.0) discard; ${soft ? 'float k = 1.0 - r; gl_FragColor = vec4(vC, k * k * vA); return;' : ''} float core = exp(-r * 7.0), halo = (1.0 - r) * 0.45;
        gl_FragColor = vec4(mix(vC, vec3(1.0), core * 0.55) * (core + halo) * vA, 1.0); }` });
  const pts = new THREE.Points(g, m); pts.frustumCulled = false; pts.renderOrder = 5; scene.add(pts);
  const P = []; for (let i = 0; i < MAXP; i++) P.push({ life: 0, t: 1 });
  let head = 0, live = 0;
  function emit(p, v, life, size, c0, c1, drag = 1.5, grav = 0, grow = 0) {
    const q = P[head]; head = (head + 1) % MAXP;
    if (q.p) { q.p.copy(p); q.v.copy(v); } else { q.p = p.clone(); q.v = v.clone(); } live = Math.max(live, life); q.t = 0; q.life = life; q.s = size; q.c0 = c0; q.c1 = c1; q.drag = drag; q.grav = grav; q.grow = grow; }
  const tc = new THREE.Color();
  function tick(dt, camera, res) {
    pts.visible = live > -0.1; if (!pts.visible) return; live -= dt;      // nothing alive: no CPU sim, no upload, no draw
    m.uniforms.uScale.value = res / (2 * Math.tan(THREE.MathUtils.degToRad(camera.fov / 2)));
    for (let i = 0; i < MAXP; i++) { const q = P[i];
      if (q.t >= q.life) { al[i] = 0; sz[i] = 0; continue; }
      q.t += dt; const u = Math.min(1, q.t / q.life);
      q.v.multiplyScalar(Math.exp(-q.drag * dt)); q.v.y -= q.grav * dt; q.p.addScaledVector(q.v, dt);
      pos[i * 3] = q.p.x; pos[i * 3 + 1] = q.p.y; pos[i * 3 + 2] = q.p.z;
      tc.copy(q.c0).lerp(q.c1, u); col[i * 3] = tc.r; col[i * 3 + 1] = tc.g; col[i * 3 + 2] = tc.b;
      sz[i] = q.s * (1 + q.grow * u); al[i] = (1 - u) * (1 - u) * Math.min(1, q.t * 40); }
    g.attributes.position.needsUpdate = g.attributes.color.needsUpdate = g.attributes.size.needsUpdate = g.attributes.alpha.needsUpdate = true; }
  return { emit, tick };
}

// ---------- jets
const JET_VS = `varying vec2 vUv; varying vec3 vN; varying vec3 vV;
  void main(){ vUv = uv; vec4 wp = modelMatrix * vec4(position, 1.0); vN = normalize(mat3(modelMatrix) * normal); vV = normalize(cameraPosition - wp.xyz); gl_Position = projectionMatrix * viewMatrix * wp; }`;
const JET_FS = `uniform float uT; uniform float uK; uniform vec3 uA; uniform vec3 uB; uniform float uCore; varying vec2 vUv; varying vec3 vN; varying vec3 vV;
  float h(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
  float n(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(h(i), h(i + vec2(1, 0)), f.x), mix(h(i + vec2(0, 1)), h(i + vec2(1, 1)), f.x), f.y); }
  void main(){ float y = vUv.y;                                       // 1 at the nozzle, 0 at the tip
    float fl = n(vec2(vUv.x * 6.0, y * 5.0 + uT * 14.0)) * 0.6 + n(vec2(vUv.x * 13.0, y * 11.0 + uT * 23.0)) * 0.4;
    float rim = pow(abs(dot(normalize(vN), normalize(vV))), 1.9);     // soft edges: fade where the cone turns away
    float a = pow(y, 1.15) * smoothstep(0.0, 0.3, y) * (0.45 + 0.85 * fl * fl) * rim * uK;
    vec3 c = mix(uB, uA, smoothstep(0.25, 0.95, y + fl * 0.25)); c = mix(c, vec3(1.0), uCore * smoothstep(0.6, 1.0, y));
    // shock diamonds: bright bands along the plume
    a *= 0.55 + 0.9 * smoothstep(0.7, 1.0, sin((1.0 - y) * 22.0 - uT * 30.0) * 0.5 + 0.5) * (1.0 - uCore);
    gl_FragColor = vec4(c * a * (1.15 + 0.7 * uCore), 1.0); }`;
function makeJet(scene) {
  const grp = new THREE.Group(); const mats = [];
  for (const [r, core] of [[0.075, 0], [0.03, 1]]) {
    const geo = new THREE.CylinderGeometry(r, r * 0.12, 1, 16, 1, true); geo.translate(0, -0.5, 0);   // nozzle at y=0, tip at y=-1
    const mat = new THREE.ShaderMaterial({ vertexShader: JET_VS, fragmentShader: JET_FS, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
      uniforms: { uT: { value: 0 }, uK: { value: 0 }, uA: { value: (core ? C_CORE : C_CYAN).clone() }, uB: { value: (core ? C_CYAN : C_VIO).clone() }, uCore: { value: core } } });
    const m = new THREE.Mesh(geo, mat); m.frustumCulled = false; m.renderOrder = 6; grp.add(m); mats.push(mat); }
  // nozzle flare: a camera-facing glow disc
  const fl = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex(), color: 0x9fefff, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending }));
  fl.scale.setScalar(0.3); grp.add(fl); grp.visible = false; scene.add(grp);
  return { grp, mats, fl };
}
let _gt = null;
function glowTex() { if (_gt) return _gt; const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d');
  const g = x.createRadialGradient(64, 64, 0, 64, 64, 64); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(0.18, 'rgba(160,240,255,0.85)'); g.addColorStop(0.45, 'rgba(120,80,255,0.3)'); g.addColorStop(1, 'rgba(80,0,255,0)');
  x.fillStyle = g; x.fillRect(0, 0, 128, 128); _gt = new THREE.CanvasTexture(c); _gt.colorSpace = THREE.SRGBColorSpace; return _gt; }

// ---------- shock rings
const RING_FS = `uniform float uU; uniform vec3 uC; varying vec2 vUv; varying float vD;
  void main(){ float r = length(vUv - 0.5) * 2.0; float w = mix(0.08, 0.02, uU); float band = smoothstep(1.0, 1.0 - w, r) * smoothstep(1.0 - w * 4.0, 1.0 - w, r);
    float inner = smoothstep(1.0, 0.0, r) * 0.18 * (1.0 - uU); float a = (band + inner) * (1.0 - uU) * (1.0 - uU) * smoothstep(0.8, 2.6, vD);   // the camera can fly through a ring without a white flash
    gl_FragColor = vec4(mix(uC, vec3(1.0), band * 0.5) * a * 2.0, 1.0); }`;
function makeRings(scene) {
  const L = []; for (let i = 0; i < 6; i++) {
    const mat = new THREE.ShaderMaterial({ vertexShader: 'varying vec2 vUv; varying float vD; void main(){ vUv = uv; vec4 mv = modelViewMatrix * vec4(position, 1.0); vD = -mv.z; gl_Position = projectionMatrix * mv; }', fragmentShader: RING_FS,
      transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, uniforms: { uU: { value: 1 }, uC: { value: C_CYAN.clone() } } });
    const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), mat); m.rotation.x = -Math.PI / 2; m.visible = false; m.frustumCulled = false; m.renderOrder = 4; scene.add(m);
    L.push({ m, t: 1, T: 0.4, r0: 0.2, r1: 2.5 }); }
  let k = 0;
  const _z = new THREE.Vector3(0, 0, 1), _dn = new THREE.Vector3(0, 1, 0);
  function spawn(p, r0, r1, T, col, dir) { const q = L[k]; k = (k + 1) % L.length; q.m.position.copy(p); q.m.quaternion.setFromUnitVectors(_z, dir || _dn); q.t = 0; q.T = T; q.r0 = r0; q.r1 = r1; q.m.material.uniforms.uC.value.copy(col); q.m.visible = true; }
  function tick(dt) { for (const q of L) { if (!q.m.visible) continue; q.t += dt; const u = Math.min(1, q.t / q.T), e = 1 - (1 - u) ** 3;
    q.m.scale.setScalar(q.r0 + (q.r1 - q.r0) * e); q.m.material.uniforms.uU.value = u; if (u >= 1) q.m.visible = false; } }
  return { spawn, tick };
}

// ---------- screen overlay
function makeScreen() {
  const c = document.createElement('canvas'); c.width = 480; c.height = 270; c.id = 'flyfx';
  c.style.cssText = 'position:fixed;inset:0;width:100vw;height:100vh;pointer-events:none;z-index:4;opacity:0;transition:none';
  document.body.appendChild(c); const x = c.getContext('2d'); const W = c.width, H = c.height;
  let on = false; const streaks = []; for (let i = 0; i < 34; i++) streaks.push({ a: R() * Math.PI * 2, d: R(), s: rr(0.6, 1.4), w: rr(0.6, 1.8) });
  function draw(dt, spd, thrust, look, dash = 0) {
    const sk = Math.min(1, Math.max(0, (spd - 7.4) / 7)), k = Math.min(0.55 + 0.4 * dash, sk * 0.5 + thrust * 0.22 + 0.6 * dash); c.style.opacity = k.toFixed(3);
    if (k < 0.01) { if (on) { x.clearRect(0, 0, W, H); on = false; } return; } on = true; x.clearRect(0, 0, W, H);
    // radial speed streaks from the travel direction's screen point (look = [sx, sy] in -1..1)
    const cx = W / 2 + look[0] * W / 2, cy = H / 2 - look[1] * H / 2;
    x.lineCap = 'round';
    for (const s of streaks) { s.d += dt * s.s * (1.2 + spd * 0.12); if (s.d > 1) { s.d = 0.15 + R() * 0.2; s.a = R() * Math.PI * 2; }
      const r0 = 130 - 5 * dash + s.d * W * (0.6 - 0.22 * dash), r1 = r0 + 14 + s.d * 70 * k + 46 * dash; const ca = Math.cos(s.a), sa = Math.sin(s.a) * (1 - 0.36 * dash);   // a dash squeezes the ring to the screen shape, so streaks show on all four sides
      x.strokeStyle = `rgba(${200 + 55 * R() | 0},245,255,${Math.min(1, 0.55 * s.d + 0.5 * dash)})`; x.lineWidth = s.w * (0.3 + 0.5 * s.d) * (1 + 0.8 * dash);
      x.beginPath(); x.moveTo(cx + ca * r0, cy + sa * r0); x.lineTo(cx + ca * r1, cy + sa * r1); x.stroke(); } }
  return { draw };
}

export function createFlightFX(scene) {
  const DU = makeParticles(scene, 260, true), PT = makeParticles(scene), J = [makeJet(scene), makeJet(scene)], RG = makeRings(scene), SC = makeScreen();
  const light = new THREE.PointLight(0x66ccff, 0, 7, 2); scene.add(light);
  const gl = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: glowTex(), color: 0x7fd8ff, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending }));
  gl.rotation.x = -Math.PI / 2; gl.visible = false; gl.renderOrder = 3; scene.add(gl);
  const v = new THREE.Vector3(), d = new THREE.Vector3(), down = new THREE.Vector3(0, -1, 0), q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0);
  let T = 0, acc = 0, accC = 0, accS = 0, accD = 0, jk = 0;
  // ground dust: soft, lit-looking grey puffs that roll outward along the floor and lift as they slow down
  const dust = (x, y, z, n, s0, s1, size) => { for (let i = 0; i < n; i++) { const a = R() * 6.283, s = rr(s0, s1); DU.emit(v.set(x + Math.cos(a) * 0.15, y + rr(0.03, 0.12), z + Math.sin(a) * 0.15), d.set(Math.cos(a) * s, rr(0.1, 0.5), Math.sin(a) * s), rr(0.5, 1.1), size * rr(0.7, 1.3), C_DUST, C_DUST2, 3.2, -0.15, 2.4); } };
  return {
    kick(p, n, N = 9) { for (let i = 0; i < N; i++) DU.emit(v.set(p.x - n.x * 0.3, p.y + rr(0.2, 0.7), p.z - n.z * 0.3), d.set(n.x * rr(0.5, 2) + rr(-0.8, 0.8), rr(-0.6, 0.6), n.z * rr(0.5, 2) + rr(-0.8, 0.8)), rr(0.35, 0.7), rr(0.08, 0.16), C_DUST, C_DUST2, 3, 0.4, 2); },
    // launch: ground shockwave + air ring at the boots + plasma puff ring + sparks
    burst(p, ground, k = 1) { const h = p.y - ground;
      RG.spawn(new THREE.Vector3(p.x, p.y + 0.05, p.z), 0.15, 0.9 + 0.8 * k, 0.28, C_CYAN);       // pressure ring at the boots
      if (h < 2.5) { const n = 1 - h / 2.5; dust(p.x, ground, p.z, Math.round(26 * n * k), 1.5, 5.5, 0.22); }   // downwash hits the floor only when it is close
      for (let i = 0; i < 30 * k; i++) PT.emit(v.set(p.x + rr(-0.2, 0.2), p.y, p.z + rr(-0.2, 0.2)), d.set(rr(-1.6, 1.6), rr(-7, -2), rr(-1.6, 1.6)), rr(0.2, 0.5), rr(0.012, 0.024), C_CORE, C_CYAN, 1.6, 9);
      jk = k; },
    // air dash: a pressure ring punched through at chest height, a second one trailing, and a jet of sparks thrown out behind
    dash(p, dir) { const b = new THREE.Vector3(p.x - dir.x * 0.5, p.y + 0.95, p.z - dir.z * 0.5); RG.spawn(b, 0.3, 2.3, 0.3, C_CYAN, dir); RG.spawn(b.clone().addScaledVector(dir, -0.5), 0.2, 1.3, 0.42, C_VIO, dir);
      for (let i = 0; i < 46; i++) PT.emit(v.set(b.x + rr(-0.22, 0.22), p.y + rr(0.1, 1.2), b.z + rr(-0.22, 0.22)), d.set(-dir.x * rr(3, 11) + rr(-1.3, 1.3), rr(-1.1, 1.1), -dir.z * rr(3, 11) + rr(-1.3, 1.3)), rr(0.2, 0.5), rr(0.014, 0.03), C_CORE, C_CYAN, 2.4, 2);
      for (let i = 0; i < 14; i++) PT.emit(v.set(b.x + rr(-0.15, 0.15), p.y + rr(0.1, 0.8), b.z + rr(-0.15, 0.15)), d.set(-dir.x * rr(1, 4), rr(-0.5, 0.5), -dir.z * rr(1, 4)), rr(0.3, 0.55), rr(0.08, 0.16), C_CYAN, C_VIO, 2.2, 0, 1.6); jk = 1.1; },
    land(p, power) { dust(p.x, p.y, p.z, Math.round(6 + 22 * power), 0.8, 2 + 3 * power, 0.14 + 0.1 * power); },
    flameout(p) { for (let i = 0; i < 14; i++) PT.emit(v.set(p.x + rr(-0.1, 0.1), p.y, p.z + rr(-0.1, 0.1)), d.set(rr(-0.6, 0.6), rr(-1.5, 0.2), rr(-0.6, 0.6)), rr(0.4, 0.9), rr(0.06, 0.12), C_VIO, new THREE.Color(0x110822), 1.5, -0.5, 1.8); },
    // st: { thrust 0-1, glide 0-1, feet [V3, V3], pos V3, vel V3, ground, camera, res, fp }
    tick(dt, st) {
      T += dt; jk = Math.max(0, jk - dt * 3);
      const th = st.thrust, gd = st.glide, on = th > 0.01 || gd > 0.01, spd = st.vel.length();
      for (let i = 0; i < 2; i++) { const j = J[i], f = st.feet[i];
        j.grp.visible = on; if (!on) continue;
        // plume points down and trails against the velocity a little
        d.copy(down).addScaledVector(st.vel, -0.035).normalize(); q.setFromUnitVectors(down, d); j.grp.position.copy(f); j.grp.quaternion.copy(q);
        const fl = 0.85 + 0.3 * Math.sin(T * 61 + i * 2) * Math.sin(T * 37 + i), len = (0.1 + 0.6 * th + 0.14 * gd + 0.45 * jk) * fl;
        j.grp.children[0].scale.set(1 + 0.4 * jk, len, 1 + 0.4 * jk); j.grp.children[1].scale.set(1, len * 0.62, 1);
        for (const m of j.mats) { m.uniforms.uT.value = T + i * 3.1; m.uniforms.uK.value = Math.min(1, 0.08 + th + 0.4 * gd + jk); }
        j.fl.position.set(0, -0.02, 0); j.fl.scale.setScalar((0.18 + 0.28 * th + 0.1 * gd) * fl); j.fl.material.opacity = 0.5 + 0.5 * th; }
      // particles from the boots: hot embers fall out of the plume, plasma puffs, contrail motes at speed
      if (on) { acc += dt * (12 + 150 * th + 16 * gd); accC += dt * Math.max(0, spd - 6) * 5;
        while (acc >= 1) { acc -= 1; const f = st.feet[R() < 0.5 ? 0 : 1];
          if (R() < 0.6) PT.emit(v.copy(f).add(d.set(rr(-0.03, 0.03), -0.1 - 0.3 * th * R(), rr(-0.03, 0.03))), d.set(rr(-0.5, 0.5), -rr(3, 7) * (0.4 + th), rr(-0.5, 0.5)).addScaledVector(st.vel, 0.6), rr(0.25, 0.55), rr(0.012, 0.028), C_CORE, C_CYAN, 2.5, 3);
          else PT.emit(v.copy(f).add(d.set(rr(-0.05, 0.05), -0.25 - 0.4 * th, rr(-0.05, 0.05))), d.set(rr(-0.4, 0.4), -rr(1, 2.5), rr(-0.4, 0.4)).addScaledVector(st.vel, 0.3), rr(0.3, 0.6), rr(0.05, 0.11) * (0.6 + th), C_CYAN, C_VIO, 2.2, 0, 1.6); }
        while (accC >= 1) { accC -= 1; const f = st.feet[R() < 0.5 ? 0 : 1]; PT.emit(v.copy(f), d.set(0, 0, 0), rr(0.5, 0.9), rr(0.02, 0.035), C_CYAN, C_MAG, 0, -0.2); } }
      // boot light + ground glow (fades with altitude)
      const h = Math.max(0, st.pos.y - st.ground), lk = on ? Math.min(1, 0.08 + 0.9 * th + 0.25 * gd + jk) : 0;
      if (st.slide > 2.2) { accS += dt * Math.min(40, st.slide * 4.5); while (accS >= 1) { accS -= 1; const f = st.feet[R() < 0.5 ? 0 : 1]; DU.emit(v.set(f.x + rr(-0.12, 0.12), st.ground + 0.05, f.z + rr(-0.12, 0.12)), d.set(rr(-0.5, 0.5), rr(0.1, 0.5), rr(-0.5, 0.5)).addScaledVector(st.vel, 0.25), rr(0.35, 0.8), rr(0.07, 0.15), C_DUST, C_DUST2, 2.6, -0.1, 2.2); } }
      if (th > 0.2 && h < 2.2) { accD += dt * 45 * th * (1 - h / 2.2); while (accD >= 1) { accD -= 1; dust(st.pos.x, st.ground, st.pos.z, 1, 2, 4.5, 0.18); } }
      light.position.copy(st.feet[0]).add(st.feet[1]).multiplyScalar(0.5).add(v.set(0, -0.35, 0));
      light.intensity = lk * (2 + 0.6 * Math.sin(T * 47) * Math.sin(T * 29)); light.color.copy(C_CYAN).lerp(C_VIO, 0.3 + 0.3 * Math.sin(T * 5));
      gl.visible = lk > 0.01 && h < 7; if (gl.visible) { const s = 1.2 + h * 0.5; gl.position.set(st.pos.x, st.ground + 0.02, st.pos.z); gl.scale.setScalar(s); gl.material.opacity = lk * Math.max(0, 1 - h / 7) * 0.9; }
      RG.tick(dt); PT.tick(dt, st.camera, st.res); DU.tick(dt, st.camera, st.res);
      // screen streaks aim at where you're going
      v.copy(st.vel); if (v.lengthSq() > 0.01) { v.add(st.camera.position).project(st.camera); } else v.set(0, 0, 0);
      SC.draw(dt, st.fp ? spd : 0, st.fp ? Math.max(th * 0.5, jk) : 0, [THREE.MathUtils.clamp(v.x, -0.6, 0.6), THREE.MathUtils.clamp(v.y, -0.6, 0.6)], st.fp ? st.dash || 0 : 0);
    } };
}
