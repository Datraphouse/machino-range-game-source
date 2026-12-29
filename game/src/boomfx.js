// Explosions. One draw call: camera-facing puffs whose SMOKE (sunlit, self-shaded, eroding) and FIRE (black-body light in the creases) are separate
// layers of the same particle, so the fireball cools into its own soot instead of cross-fading to a second sprite. Premultiplied blending lets one
// sorted batch both glow (add) and hide what is behind it (soot). Layers: 2-3 frame flash, shock ring, fireball, ejecta jets, ground dust skirt, rising plume,
// ember streaks, bouncing debris that smokes, scorch mark, flickering light.
import * as THREE from 'three';
const MAX = 760, rr = (a, b) => a + Math.random() * (b - a);
function puffAtlas() {                                       // 2x2 billow tiles: rg = normal, b = crease heat, a = density
  const N = 192, W = N * 2, D = new Uint8Array(W * W * 4), H = new Float32Array(N * N);
  for (let t = 0; t < 4; t++) {
    const h = (a, b) => { let q = Math.imul(a + 71 * t, 374761393) + Math.imul(b + 13 * t, 668265263); q = Math.imul(q ^ (q >>> 13), 1274126177); return ((q ^ (q >>> 16)) >>> 0) / 4294967296; };
    const vn = (a, b) => { const i = Math.floor(a), j = Math.floor(b), u = a - i, v = b - j, su = u * u * (3 - 2 * u), sv = v * v * (3 - 2 * v), p = h(i, j), q = h(i, j + 1); return p + (h(i + 1, j) - p) * su + ((q + (h(i + 1, j + 1) - q) * su) - (p + (h(i + 1, j) - p) * su)) * sv; };
    const bil = (a, b) => { let s = 0, m = 0.5, f = 1; for (let o = 0; o < 5; o++) { { const k = 2 * vn(a * f + o * 7, b * f + o * 3) - 1; s += m * (1 - Math.sqrt(k * k + 0.03)); } m *= 0.47; f *= 2.05; } return s; };   // rounded lobes with sharp creases = cauliflower
    for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) { const x = (i / N - 0.5) * 2, y = (j / N - 0.5) * 2, r = Math.hypot(x, y), wx = vn(x * 2 + 5, y * 2 + 9) - 0.5, wy = vn(x * 2 + 15, y * 2 + 2) - 0.5;
      const b = bil(x * 1.5 + wx * 0.9 + 4, y * 1.5 + wy * 0.9 + 4); H[j * N + i] = Math.sqrt(Math.max(0, 1 - r * r)) * 0.75 + (b - 0.55) * 0.62 * Math.max(0, 1 - r * 0.6); }
    for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) { const at = (a, b) => H[Math.min(N - 1, Math.max(0, b)) * N + Math.min(N - 1, Math.max(0, a))], h0 = at(i, j), gx = (at(i + 1, j) - at(i - 1, j)) * N * 0.085, gy = (at(i, j + 1) - at(i, j - 1)) * N * 0.085;
      const l = 1 / Math.hypot(gx, gy, 1), blur = (at(i + 7, j) + at(i - 7, j) + at(i, j + 7) + at(i, j - 7)) / 4, x = (i / N - 0.5) * 2, y = (j / N - 0.5) * 2, r = Math.hypot(x, y);
      const o = ((j + (t >> 1) * N) * W + i + (t & 1) * N) * 4, c8 = (v) => Math.max(0, Math.min(255, v * 255));
      D[o] = c8(0.5 - gx * l * 0.5); D[o + 1] = c8(0.5 - gy * l * 0.5); D[o + 2] = c8(0.42 + (blur - h0) * 4.2); { const lump = vn(x * 2.6 + 31, y * 2.6 + 17) * 0.65 + vn(x * 5.4 + 3, y * 5.4 + 8) * 0.35; D[o + 3] = c8(Math.max(0, h0 * 1.05 + (lump - 0.55) * (0.5 + r * 0.9)) * Math.min(1, Math.max(0, (0.97 - r) * 7))); } } }
  const T = new THREE.DataTexture(D, W, W); T.magFilter = T.minFilter = THREE.LinearFilter; T.needsUpdate = true; return T;
}
const VS = `attribute vec4 iP; attribute vec4 iA; attribute vec4 iB; attribute vec3 iC; attribute vec4 iV; uniform vec2 uG; varying vec2 vU; varying vec4 vA; varying vec4 vB; varying vec3 vC; varying float vY; varying float vZ; varying vec2 vR; varying float vG; varying float vF;
void main(){ vF = clamp(iP.w * 2.2, 0.06, 1.0); vU = position.xy; vA = iA; vB = iB; vC = iC; vG = iV.w; vec4 mv = viewMatrix * vec4(iP.xyz, 1.0); vec2 o; float c = cos(iB.x), s = sin(iB.x); vR = vec2(c, s);
 if (iB.w > 1.5 && iB.w < 2.5) { vec3 v = (viewMatrix * vec4(iV.xyz, 0.0)).xyz; float l = length(v.xy); vec2 d = l > 0.001 ? v.xy / l : vec2(1.0, 0.0); o = d * position.x * (iP.w + l * 0.012) + vec2(-d.y, d.x) * position.y * iP.w; mv.xy += o; }
 else if (iB.w > 2.5) { vec4 w = vec4(iP.xyz + vec3(position.x, 0.0, position.y) * iP.w, 1.0); mv = viewMatrix * w; }
 else { o = mat2(c, s, -s, c) * position.xy * iP.w; mv.xy += o; }
 vec3 right = vec3(viewMatrix[0][1], viewMatrix[1][1], viewMatrix[2][1]); vY = iP.y + (iB.w < 1.5 ? right.y * o.y + viewMatrix[1][0] * o.x : 1.0e3) - iV.w; vZ = -mv.z; gl_Position = projectionMatrix * mv; }`;
// iA: alpha, heat, erosion, tile+seed | iB: rotation, albedo-lift, age, kind (0 puff, 1 flash, 2 ember, 3 ring)
const FS = `uniform sampler2D uT; uniform vec3 uSun; uniform vec3 uSunC; uniform vec3 uSky; uniform vec3 uGnd; varying vec2 vU; varying vec4 vA; varying vec4 vB; varying vec3 vC; varying float vY; varying float vZ; varying vec2 vR; varying float vG; varying float vF;
vec3 bb(float t){ t = clamp(t, 0.0, 1.3); float k = smoothstep(0.10, 0.42, t); return k * vec3(3.4 * t * t, 1.45 * pow(t, 3.6), 0.42 * pow(t, 6.5)); }
vec4 tile(vec2 p, float k){ vec2 b = vec2(mod(k, 2.0), floor(k * 0.5)); return texture2D(uT, (clamp(p * 0.5 + 0.5, 0.012, 0.988) + b) * 0.5); }
void main(){ float r = length(vU); vec4 o;
 if (vB.w > 2.5) { float w = smoothstep(0.72, 0.93, r) * (1.0 - smoothstep(0.93, 1.0, r)); o = vec4(vC * w * vA.x, w * vA.x * 0.25); }
 else if (vB.w > 1.5) { float g = max(0.0, 1.0 - r); g = g * g; o = vec4((bb(vA.y) * 2.2 * vC) * g * vA.x, 0.0); }
 else if (vB.w > 0.5) { float a = atan(vU.y, vU.x), sp = 0.62 + 0.38 * sin(a * 5.0 + vA.w * 9.0) * sin(a * 3.0 - vA.w * 5.0); float g = pow(max(0.0, 1.0 - r / sp), 2.0) * 1.3 + exp(-r * r * 26.0) * 2.0; g *= 1.0 - smoothstep(0.8, 1.0, r); o = vec4(vC * g * vA.x, 0.0); }
 else { float k = floor(vA.w), f = fract(vA.w); vec4 w = tile(vU * 0.55 + vec2(f - 0.5, 0.5 - f) * 0.5 + vec2(0.0, -vB.z * 0.10), mod(k + 1.0, 4.0));
  vec4 s = tile(vU + (w.rg - 0.5) * (0.16 + 0.22 * min(vB.z, 1.5)), k); float den = s.a * (0.72 + 0.56 * w.a);
  float a = smoothstep(vA.z, vA.z + 0.46, den) * vA.x; a *= smoothstep(-0.05, 0.7, vY) * smoothstep(0.35 * vF, 1.5 * vF, vZ); if (a < 0.004) discard;
  vec2 n2 = (s.rg * 2.0 - 1.0) * 0.85 + (w.rg - 0.5) * 0.5; n2 = vec2(n2.x * vR.x - n2.y * vR.y, n2.x * vR.y + n2.y * vR.x); vec3 n = normalize(vec3(n2, 0.75));
  float d = clamp(dot(n, uSun) * 0.62 + 0.38, 0.0, 1.0), up = clamp(n.y * 0.5 + 0.5, 0.0, 1.0), ao = 1.0 - 0.55 * smoothstep(0.35, 0.8, s.b);
  vec3 lit = vC * (uSunC * d * d + mix(uGnd, uSky, up)) * ao;
  float t = vA.y * (0.30 + 0.95 * s.b + 0.25 * w.b) * (0.55 + 0.75 * smoothstep(vA.z, 0.9, den)); vec3 e = bb(t) * mix(vec3(1.0), vB.y > 0.0 ? vec3(0.35, 0.9, 5.0) : vec3(1.0), abs(vB.y)); if (vB.y < 0.0) { float l = dot(e, vec3(0.42, 0.42, 0.16)); e = vec3(0.50, 0.085, 1.45) * l + vec3(0.9, 0.62, 1.0) * max(0.0, l - 1.6) * 0.55; }
  lit *= 1.0 - 0.5 * smoothstep(0.1, 0.7, vA.y); o = vec4((lit + e) * a, a); }
 gl_FragColor = o; float al = o.a; 
 #include <tonemapping_fragment>
 #include <colorspace_fragment>
 gl_FragColor.a = al; }`;
export function createBoomFX(scene, camera, api) {           // api: ground(x, z, y), sun (DirectionalLight), light() / free(L), low()
  const g = new THREE.InstancedBufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array([-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0]), 3)); g.setIndex([0, 1, 2, 0, 2, 3]);
  const A = {}; for (const [n, k] of [['iP', 4], ['iA', 4], ['iB', 4], ['iC', 3], ['iV', 4]]) { const a = new THREE.InstancedBufferAttribute(new Float32Array(MAX * k), k); a.setUsage(THREE.DynamicDrawUsage); g.setAttribute(n, a); A[n] = a; }
  const U = { uT: { value: puffAtlas() }, uSun: { value: new THREE.Vector3() }, uSunC: { value: new THREE.Color(1.5, 1.38, 1.2) }, uSky: { value: new THREE.Color(0.50, 0.58, 0.68) }, uGnd: { value: new THREE.Color(0.17, 0.15, 0.13) } };
  const mat = new THREE.ShaderMaterial({ uniforms: U, vertexShader: VS, fragmentShader: FS, transparent: true, depthWrite: false, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor, blendSrcAlpha: THREE.OneFactor, blendDstAlpha: THREE.OneMinusSrcAlphaFactor });
  const mesh = new THREE.Mesh(g, mat); mesh.frustumCulled = false; mesh.renderOrder = 20; g.instanceCount = 0; mesh.visible = true; scene.add(mesh);   // stays in the scene so its shader is compiled at load, not on the first shot
  const P = [], CH = [], LG = [], SC = [], v = new THREE.Vector3(), q = new THREE.Quaternion(), m4 = new THREE.Matrix4(), one = new THREE.Vector3();
  const NC = 72, chunks = new THREE.InstancedMesh(new THREE.DodecahedronGeometry(1, 0), new THREE.MeshStandardMaterial({ color: 0x38332d, roughness: 0.95 }), NC); chunks.frustumCulled = false; chunks.count = 0; scene.add(chunks);
  const scT = (() => { const N = 128, c = document.createElement('canvas'); c.width = c.height = N; const x = c.getContext('2d'); for (let i = 0; i < 150; i++) { const a = rr(0, 6.283), l = rr(14, 62) * (Math.random() < 0.3 ? 1 : 0.7); x.strokeStyle = `rgba(8,7,6,${rr(0.05, 0.3)})`; x.lineWidth = rr(1, 7); x.beginPath(); x.moveTo(64, 64); x.lineTo(64 + Math.cos(a) * l, 64 + Math.sin(a) * l); x.stroke(); }
    const r = x.createRadialGradient(64, 64, 4, 64, 64, 60); r.addColorStop(0, 'rgba(6,5,5,0.92)'); r.addColorStop(0.45, 'rgba(12,10,9,0.6)'); r.addColorStop(1, 'rgba(20,16,13,0)'); x.fillStyle = r; x.fillRect(0, 0, N, N); return new THREE.CanvasTexture(c); })(), scG = new THREE.PlaneGeometry(1, 1);
  const add = (o) => { if (P.length < MAX) P.push(Object.assign({ x: 0, y: 0, z: 0, vx: 0, vy: 0, vz: 0, s0: 1, s1: 2, gk: 5, life: 1, t: 0, a: 1, heat: 0, cool: 3, drag: 3, buoy: 0, grav: 0, rot: rr(0, 6.28), spin: 0, seed: Math.floor(rr(0, 4)) + rr(0.02, 0.98), kind: 0, tint: 0, r: 0.1, g: 0.09, b: 0.08, e0: 0.05, e1: 0.75, gy: -1e3 }, o)); };
  function blast(p, K = 1, o = {}) {
    const n = o.n || v.set(0, 1, 0), N = [n.x, n.y, n.z], gy = api.ground(p.x, p.z, p.y + 0.3), hg = p.y - gy, busy = P.length > 260 || api.low(), q1 = busy ? 0.55 : 1, tint = o.tint || 0, C = { x: p.x + N[0] * 0.35 * K, y: Math.max(gy + 0.35 * K, p.y + N[1] * 0.35 * K), z: p.z + N[2] * 0.35 * K, gy };
    const dir = (bias = 0.75) => { let x, y, z, l; do { x = rr(-1, 1); y = rr(-1, 1); z = rr(-1, 1); l = Math.hypot(x, y, z); } while (l > 1 || l < 0.1); x = x / l + N[0] * bias; y = y / l + N[1] * bias; z = z / l + N[2] * bias; l = Math.hypot(x, y, z) || 1; return [x / l, y / l, z / l]; };
    const hot = tint < 0 ? [2.9, 0.9, 9] : tint ? [2.2, 4.5, 9] : [6, 4.1, 2.3];
    add({ ...C, kind: 1, s0: 2.6 * K, s1: 4.2 * K, gk: 60, life: 0.05, a: 1.2, r: hot[0], g: hot[1], b: hot[2] }); add({ ...C, kind: 1, s0: 2.6 * K, s1: 4.4 * K, gk: 8, life: 0.4, a: 0.3, r: hot[0] * 0.6, g: hot[1] * 0.42, b: hot[2] * 0.3 });
    if (hg < 2.2 * K) add({ ...C, y: gy + 0.06, kind: 3, s0: 0.5 * K, s1: 7.5 * K, gk: 9, life: 0.24, a: 0.34, r: 0.9, g: 0.85, b: 0.78 });
    for (let i = 0, e = 26 * q1; i < e; i++) { const d = dir(), k = Math.sqrt(i / e), s = rr(5.5, 9.5) * (0.25 + 0.75 * k) * K, c = rr(0.05, 0.1);          // fireball: thrown hard, stopped by the air in ~0.2 s, then boils and turns to soot
      add({ ...C, x: C.x + d[0] * 0.25 * K, y: C.y + d[1] * 0.25 * K, z: C.z + d[2] * 0.25 * K, vx: d[0] * s, vy: d[1] * s, vz: d[2] * s, drag: 6.5, buoy: rr(1.2, 2.6), s0: 0.35 * K, s1: rr(1.1, 1.75) * K, gk: 9, life: rr(1.1, 2.1), heat: rr(0.95, 1.2), cool: rr(1.5, 2.9), spin: rr(-0.9, 0.9), tint, r: c, g: c * 0.92, b: c * 0.86 }); }
    for (let j = 0, e = busy ? 5 : 9; j < e; j++) { const d = dir(1), s = rr(11, 19) * K; for (let i = 0; i < 5; i++) { const f = 1 - i * 0.17, c = rr(0.07, 0.14);          // ejecta jets: the spiky outline of a real detonation
      add({ ...C, vx: d[0] * s * f, vy: d[1] * s * f, vz: d[2] * s * f, drag: 5, grav: 2.5, s0: 0.12 * K, s1: (0.28 + i * 0.13) * K, gk: 6, life: rr(0.35, 0.75), heat: 1.15 * f, cool: 3.6, tint, r: c, g: c * 0.9, b: c * 0.8, a: 0.55, e0: 0.22, spin: rr(-2, 2) }); } }
    for (let i = 0, e = 15 * q1; i < e; i++) { const c = rr(0.07, 0.2);                                                                                            // plume: the hot core climbs, rolls and lingers
      add({ ...C, x: C.x + rr(-0.5, 0.5) * K, z: C.z + rr(-0.5, 0.5) * K, t: -rr(0.05, 0.3), vx: rr(-1.7, 1.7) + 0.5, vy: rr(1.4, 5.6) * K, vz: rr(-1.7, 1.7), drag: 1.7, buoy: 0.9, s0: 0.7 * K, s1: rr(1.0, 2.5) * K, gk: 1.5, life: rr(1.9, 4.6), heat: rr(0.6, 0.95), cool: 2.1, spin: rr(-0.35, 0.35), tint, r: c, g: c * 0.95, b: c * 0.9, a: 0.74, e0: 0.12, e1: 0.9 }); }
    if (hg < 1.6 * K) for (let i = 0, e = 20 * q1; i < e; i++) { const a = (i + Math.random()) / e * 6.283, s = rr(6, 11) * K, c = rr(0.13, 0.2);                    // dust skirt races out along the ground
      add({ ...C, x: C.x + Math.cos(a) * 0.5 * K, z: C.z + Math.sin(a) * 0.5 * K, y: gy + 0.25 * K, vx: Math.cos(a) * s, vz: Math.sin(a) * s, vy: rr(0.3, 1.1), drag: 3.6, s0: 0.4 * K, s1: rr(1.0, 1.8) * K, gk: 2.6, life: rr(1.2, 2.5), r: c, g: c * 0.9, b: c * 0.77, a: 0.34, e0: 0.04, spin: rr(-0.4, 0.4) }); }
    for (let i = 0, e = 64 * q1; i < e; i++) { const d = dir(0.8), s = rr(5, 24) * Math.sqrt(K); add({ ...C, kind: 2, vx: d[0] * s, vy: d[1] * s + 1.5, vz: d[2] * s, drag: rr(1.2, 2.6), grav: 8.5, s0: rr(0.012, 0.03), s1: 0.01, gk: 1, life: rr(0.35, 1.5), heat: rr(0.8, 1.2), cool: 0.8, r: tint < 0 ? 0.55 : tint ? 0.4 : 1, g: tint < 0 ? 0.25 : tint ? 1.6 : 1, b: tint ? 7 : 1, e0: 0, turb: 9 }); }
    for (let i = 0, e = busy ? 7 : 16; i < e; i++) { if (CH.length >= NC) CH.shift(); const d = dir(1), s = rr(4, 12) * Math.sqrt(K); CH.push({ p: new THREE.Vector3(C.x, C.y, C.z), v: new THREE.Vector3(d[0] * s, d[1] * s + 2, d[2] * s), q: new THREE.Quaternion().random(), w: new THREE.Vector3(...dir(0)), sp: rr(6, 22), s: new THREE.Vector3(rr(0.5, 1), rr(0.35, 0.9), rr(0.5, 1.2)).multiplyScalar(rr(0.018, 0.055) * Math.sqrt(K)), t: 0, life: rr(1.8, 3.2), gy, smk: i < 5 ? 0.02 : 1e9 }); }
    if (o.n || hg < 0.9 * K) { const m = new THREE.Mesh(scG, new THREE.MeshBasicMaterial({ map: scT, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4, opacity: 0.9 })); const nn = o.n ? new THREE.Vector3(...N) : new THREE.Vector3(0, 1, 0);
      m.position.set(p.x, o.n ? p.y : gy, p.z).addScaledVector(nn, 0.012); m.quaternion.setFromUnitVectors(v.set(0, 0, 1), nn); m.rotateZ(rr(0, 6.28)); m.scale.setScalar(rr(2.2, 2.9) * K); scene.add(m); SC.push({ m, t: 0 }); if (SC.length > 14) { const s = SC.shift(); scene.remove(s.m); s.m.material.dispose(); } }
    const L = api.light(); L.color.setHex(tint < 0 ? 0xa040ff : tint ? 0x80c8ff : 0xff9a48); L.position.set(C.x, C.y + 0.7 * K, C.z); LG.push({ L, t: 0, I: 1100 * K });
  }
  function tick(dt) {
    if (!P.length && !CH.length && !LG.length && !SC.length) { g.instanceCount = 0; return; }
    U.uSun.value.copy(api.sun.position).sub(api.sun.target.position).normalize().transformDirection(camera.matrixWorldInverse);
    for (let i = LG.length - 1; i >= 0; i--) { const l = LG[i]; l.t += dt; l.L.intensity = l.I * Math.exp(-l.t * 6.5) * (0.82 + 0.18 * Math.sin(l.t * 71) * Math.sin(l.t * 43)); if (l.t > 0.75) { api.free(l.L); LG.splice(i, 1); } }
    for (let i = CH.length - 1; i >= 0; i--) { const c = CH[i]; c.t += dt; if (c.t > c.life) { CH.splice(i, 1); continue; } c.v.y -= 12 * dt; c.p.addScaledVector(c.v, dt); c.q.premultiply(q.setFromAxisAngle(c.w, c.sp * dt));
      if (c.p.y < c.gy + c.s.y && c.v.y < 0) { c.p.y = c.gy + c.s.y; c.v.y *= -0.32; c.v.x *= 0.55; c.v.z *= 0.55; c.sp *= 0.45; if (Math.abs(c.v.y) < 0.6) c.v.y = 0; }
      if (c.t < 0.7 && (c.smk -= dt) < 0) { c.smk = 0.035; add({ x: c.p.x, y: c.p.y, z: c.p.z, s0: 0.05, s1: 0.26, gk: 4, life: 0.8, heat: 0.8 * (1 - c.t / 0.5), cool: 7, a: 0.5, r: 0.16, g: 0.15, b: 0.14, gy: c.gy }); } }
    chunks.count = CH.length; CH.forEach((c, i) => { chunks.setMatrixAt(i, m4.compose(c.p, c.q, one.copy(c.s).multiplyScalar(Math.min(1, (c.life - c.t) * 4)))); }); if (CH.length) chunks.instanceMatrix.needsUpdate = true;
    for (let i = SC.length - 1; i >= 0; i--) { const s = SC[i]; s.t += dt; if (s.t > 9) s.m.material.opacity = 0.9 * Math.max(0, 1 - (s.t - 9) / 4); if (s.t > 13) { scene.remove(s.m); s.m.material.dispose(); SC.splice(i, 1); } }
    let w = 0; for (let i = 0; i < P.length; i++) { const p = P[i]; p.t += dt; if (p.t > p.life) continue; P[w++] = p; if (p.t < 0) continue; const d = Math.exp(-p.drag * dt); p.vx *= d; p.vz *= d; p.vy = p.vy * d + (p.buoy * (0.4 + p.heat) - p.grav) * dt;
      if (p.turb) { p.vx += rr(-p.turb, p.turb) * dt * 4; p.vz += rr(-p.turb, p.turb) * dt * 4; } p.x += p.vx * dt; p.y += p.vy * dt; p.z += p.vz * dt; if (p.y < p.gy + 0.03) { p.y = p.gy + 0.03; if (p.kind === 2) { p.vy = Math.abs(p.vy) * 0.35; p.vx *= 0.6; p.vz *= 0.6; } else p.vy = Math.max(0, p.vy); }
      p.heat *= Math.exp(-p.cool * dt); p.rot += p.spin * dt; } P.length = w;
    const e = camera.matrixWorldInverse.elements; for (const p of P) p.d = p.kind === 1 ? 1e6 : e[2] * p.x + e[6] * p.y + e[10] * p.z + e[14]; P.sort((a, b) => a.d - b.d);   // far to near
    let n = 0; for (const p of P) { if (p.t < 0) continue; const u = p.t / p.life, s = p.s0 + (p.s1 - p.s0) * (1 - Math.exp(-p.gk * p.t)); let a = p.a, er = p.e0;
      if (p.kind === 0) { a *= Math.min(1, p.t * 45 + 0.35) * (1 - Math.pow(u, 3)); er += (p.e1 - p.e0) * u * u; } else if (p.kind === 1) a *= 1 - u; else a *= 1 - u * u;
      A.iP.setXYZW(n, p.x, p.y, p.z, s); A.iA.setXYZW(n, a, p.heat, er, p.seed); A.iB.setXYZW(n, p.rot, p.tint, p.t, p.kind); A.iC.setXYZ(n, p.r, p.g, p.b); A.iV.setXYZW(n, p.vx, p.vy, p.vz, p.gy); n++; }
    g.instanceCount = n; for (const k in A) { A[k].clearUpdateRanges(); A[k].addUpdateRange(0, n * A[k].itemSize); A[k].needsUpdate = true; }
  }
  return { blast, tick, add, parts: P, chunks: CH, get n() { return P.length; }, clear() { P.length = CH.length = 0; } };
}
