// Black hole shot. A travelling singularity that bends the picture behind it (the finished frame is copied and re-sampled around the hole), opens where it lands, drags in
// everything loose for a second, then collapses into a purple antimatter blast.
import * as THREE from 'three';
const rr = (a, b) => a + Math.random() * (b - a), Q = 7;      // the picture quad is Q hole radii from centre to edge
const VS = `uniform float uS; varying vec2 vP; varying vec4 vC; varying vec4 vE; void main(){ vP = position.xy * ${Q}.0; vec4 c = modelViewMatrix * vec4(0.0, 0.0, 0.0, 1.0); vec4 e = c; e.xy += position.xy * uS * ${Q}.0; vC = projectionMatrix * c; gl_Position = projectionMatrix * e; vE = gl_Position; }`;
// uM.x: opening 0-1, uM.y: strength of the glow, uM.z: blast 0-1 (-1 = none)
const FS = `uniform sampler2D uF; uniform float uT; uniform vec3 uM; varying vec2 vP; varying vec4 vC; varying vec4 vE;
float h(vec2 p){ p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
float n2(vec2 x){ vec2 i = floor(x), f = fract(x); f = f * f * (3.0 - 2.0 * f); return mix(mix(h(i), h(i + vec2(1,0)), f.x), mix(h(i + vec2(0,1)), h(i + vec2(1,1)), f.x), f.y); }
float fb(vec2 p){ return n2(p) * 0.55 + n2(p * 2.1 + 7.0) * 0.3 + n2(p * 4.3 + 3.0) * 0.15; }
vec3 ramp(float t){ return mix(mix(vec3(0.16, 0.0, 0.42), vec3(0.62, 0.12, 1.0), smoothstep(0.0, 0.5, t)), vec3(1.0, 0.86, 1.0), smoothstep(0.55, 1.05, t)); }
float gas(float r, float a, float t){ float s = t * 5.0 / pow(max(r, 0.8), 1.5) + 5.0 / max(r, 0.6); vec2 d = vec2(cos(a + s), sin(a + s)); return fb(d * 2.2 + vec2(r * 2.6, r * 1.1)) * (0.55 + 0.9 * fb(vec2(r * 7.0, t * 0.4))); }
void main(){ vec2 p = vP, c0 = vC.xy / vC.w * 0.5 + 0.5, e = vE.xy / vE.w * 0.5 + 0.5; float r = length(p); if (r > ${Q}.0) discard; float edge = 1.0 - smoothstep(${Q}.0 * 0.55, ${Q}.0, r);
 if (uM.z >= 0.0) { float b = uM.z, R = ${Q}.0 * 0.93 * (1.0 - pow(1.0 - b, 3.0)), w = 0.35 + 1.1 * b, x = (r - R) / w, ring = exp(-x * x), k = 1.0 - b;      // blast: a shell of bent space with a violet edge, the picture turned to its negative inside for an instant
  vec2 u = c0 + (e - c0) * (1.0 - 0.30 * ring * k * edge); vec3 f = texture2D(uF, clamp(u, 0.001, 0.999)).rgb; float inv = (1.0 - smoothstep(0.10, 0.16, b)) * smoothstep(R, R - 0.4, r) * edge; f = mix(f, vec3(1.0, 0.72, 1.0) - f * vec3(0.8, 1.0, 0.45), inv);
  float a = atan(p.y, p.x), fil = pow(1.0 - abs(fb(vec2(a * 3.0, r * 0.5 - uT * 1.5)) * 2.0 - 1.0), 9.0); f += vec3(0.62, 0.22, 1.0) * (ring * 0.95 + fil * 0.9 * smoothstep(R, R * 0.35, r) * step(r, R)) * k * k * edge; gl_FragColor = vec4(f, 1.0); return; }
 float op = uM.x, E = 1.75 + 0.55 * op; float def = E * E / max(r * r, 0.25) * edge; float tw = 0.9 * exp(-r * 0.75) * (0.4 + op); vec2 off = e - c0; float asp = off.y == 0.0 ? 1.0 : 1.0; vec2 pd = p * (1.0 - def); float cs = cos(tw), sn = sin(tw); pd = mat2(cs, -sn, sn, cs) * pd;
 vec2 px = dFdx(p), py = dFdy(p); vec2 g = vec2((e.x - c0.x) / (abs(p.x) > 0.001 ? p.x : 0.001), (e.y - c0.y) / (abs(p.y) > 0.001 ? p.y : 0.001)); vec2 u = c0 + pd * abs(g); vec3 f;
 vec2 ca = pd * abs(g) * 0.025 * def; f = vec3(texture2D(uF, clamp(u - ca, 0.001, 0.999)).r, texture2D(uF, clamp(u, 0.001, 0.999)).g, texture2D(uF, clamp(u + ca, 0.001, 0.999)).b);
 f *= mix(1.0, 0.45, (1.0 - smoothstep(1.0, 3.6, r)) * (0.5 + 0.5 * op)); float shadow = 1.0 - smoothstep(0.97, 1.03, r); f *= 1.0 - shadow;
 float a = atan(p.y, p.x), dop = 0.72 + 0.45 * cos(a - 2.7);                                                                    // the side that turns toward you burns brighter
 float halo = smoothstep(1.02, 1.12, r) * (1.0 - smoothstep(1.2, 2.1, r)), gh = gas(r, a, uT); f += ramp(gh * 1.25 * dop + 0.12) * halo * (0.35 + gh) * 1.25 * uM.y;
 float ph = exp(-pow((r - 1.07) / 0.045, 2.0)); f += vec3(1.0, 0.82, 1.0) * ph * 0.95 * dop * uM.y;                              // photon ring
 float ro = -0.32; vec2 d = mat2(cos(ro), -sin(ro), sin(ro), cos(ro)) * p; float iy = d.y / 0.17, dr = length(vec2(d.x, iy)); float front = max(1.0 - shadow, step(d.y, 0.0)) ; float disc = smoothstep(1.25, 1.55, dr) * (1.0 - smoothstep(2.4, 4.3 + 0.8 * op, dr)) * front;
 float gd = gas(dr, atan(iy, d.x), uT), dd = 0.62 + 0.5 * (-d.x / max(dr, 0.5)); vec3 dc = ramp(gd * 1.5 * dd + 0.28 * (1.0 - smoothstep(1.4, 3.4, dr))) * (0.45 + 1.5 * gd) * dd * 1.5; f = mix(f, dc * uM.y, disc * clamp(0.25 + gd * 1.5, 0.0, 0.94));
 f += vec3(0.40, 0.08, 0.85) * exp(-max(r - 1.0, 0.0) * 1.15) * (1.0 - shadow) * 0.30 * uM.y * edge; gl_FragColor = vec4(f, 1.0); }`;
const MOT = 260;
export function createVoidFX(scene, api) {                    // api: renderer, ground(x, z, y), boom, light() / free(L), hit(p, n), low(), pull(center, R, k, dt), let(center)
  let FT = null, seen = -1; const sz = new THREE.Vector2(), holes = [], mots = [], v = new THREE.Vector3(), u = new THREE.Vector3(), s3 = new THREE.Vector3(), q = new THREE.Quaternion(), m4 = new THREE.Matrix4(), X = new THREE.Vector3(1, 0, 0);
  const geo = new THREE.PlaneGeometry(2, 2), T0 = { value: 0 }, blank = new THREE.DataTexture(new Uint8Array([0, 0, 0, 255]), 1, 1); blank.needsUpdate = true;
  const grab = (r) => { r.getDrawingBufferSize(sz); if (r.getRenderTarget()) return; if (!FT || FT.image.width !== sz.x || FT.image.height !== sz.y) { FT?.dispose(); FT = new THREE.FramebufferTexture(sz.x, sz.y); FT.minFilter = FT.magFilter = THREE.LinearFilter; FT.generateMipmaps = false; } r.copyFramebufferToTexture(FT); };
  const mk = () => { const m = new THREE.Mesh(geo, new THREE.ShaderMaterial({ uniforms: { uF: { value: blank }, uT: T0, uM: { value: new THREE.Vector3(0, 1, -1) }, uS: { value: 0.3 } }, vertexShader: VS, fragmentShader: FS, depthWrite: false, transparent: true })); m.frustumCulled = false; m.renderOrder = 40; m.onBeforeRender = (r) => { grab(r); if (FT) m.material.uniforms.uF.value = FT; }; return m; };
  const warm = mk(); warm.scale.setScalar(1e-4); warm.material.uniforms.uS.value = 1e-5; warm.position.set(0, -50, 0); warm.onBeforeRender = () => {}; scene.add(warm);      // compiled at load, never on the first shot
  const streak = new THREE.InstancedMesh(new THREE.OctahedronGeometry(1, 0), new THREE.MeshBasicMaterial({ color: 0xffffff, blending: THREE.AdditiveBlending, transparent: true, depthWrite: false, toneMapped: false }), MOT); streak.frustumCulled = false; streak.count = 0; streak.renderOrder = 41; streak.setColorAt(0, new THREE.Color(1, 1, 1)); scene.add(streak); const col = new THREE.Color();
  const orb = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 2), new THREE.MeshBasicMaterial()); void orb;
  function fire(H) { H.off = H.a.clone().sub(H.o); H.p = H.a.clone(); H.e = H.o.clone(); H.t = 0; H.st = 'fly'; H.m = mk(); H.m.position.copy(H.p); scene.add(H.m); H.L = api.light(); H.L.color.setHex(0x9030ff); H.L.intensity = 50; H.L.position.copy(H.p); H.em = 0; holes.push(H); }
  function mote(H, R0) { if (mots.length >= MOT) return; const th = rr(0, 6.283), z = rr(-0.5, 0.75), k = Math.sqrt(1 - z * z); const p = new THREE.Vector3(k * Math.cos(th), z, k * Math.sin(th)).multiplyScalar(R0 * rr(0.45, 1)); p.add(H.p); const gy = api.ground(p.x, p.z, p.y + 0.5) + 0.03; if (p.y < gy) p.y = gy; mots.push({ H, p, v: new THREE.Vector3(-Math.sin(th), rr(-0.2, 0.2), Math.cos(th)).multiplyScalar(rr(1.5, 4)), w: rr(0.006, 0.02), c: Math.random(), t: 0 }); }
  function blast(H) { const p = H.p, K = H.K; H.st = 'blast'; H.t = 0; H.m.scale.setScalar(1); api.boom.blast(p, K * 0.95, { n: H.n, tint: -1 });
    for (let i = 0, e = api.low() ? 30 : 80; i < e; i++) { const th = rr(0, 6.283), z = rr(-1, 1), k = Math.sqrt(1 - z * z), s = rr(8, 34) * Math.sqrt(K), dx = k * Math.cos(th), dz = k * Math.sin(th); api.boom.add({ x: p.x, y: p.y, z: p.z, kind: 2, vx: dx * s, vy: z * s + 1, vz: dz * s, drag: rr(1.6, 3.4), grav: 1, s0: rr(0.016, 0.036), s1: 0.008, gk: 1, life: rr(0.35, 1.3), heat: 1.1, cool: 0.7, r: rr(0.45, 0.9), g: 0.2, b: 9, e0: 0, turb: 14, gy: -1e3 }); }
    for (let j = 0; j < 9; j++) { const a = j / 9 * 6.283, s = 15 * Math.sqrt(K); api.boom.add({ x: p.x, y: p.y, z: p.z, vx: Math.cos(a) * s, vy: rr(-0.5, 0.5), vz: Math.sin(a) * s, drag: 4.4, s0: 0.3 * K, s1: rr(1, 1.5) * K, gk: 5, life: rr(0.5, 0.9), heat: 1.1, cool: 2.8, tint: -1, r: 0.09, g: 0.05, b: 0.13, a: 0.5, e0: 0.16, spin: rr(-2, 2) }); }
    H.L.intensity = 900 * K; api.let(H); H.done(H); }
  function tick(dt) { T0.value += dt;
    for (let i = holes.length - 1; i >= 0; i--) { const H = holes[i], U = H.m.material.uniforms; H.t += dt;
      if (H.st === 'fly') { v.copy(H.o).addScaledVector(H.d, H.spd * H.t); const h = api.hit(H.e, v) || (H.t > 2.6 ? { point: v.clone(), h: null } : null); H.e.copy(v); const k = Math.max(0, 1 - H.t / 0.35); H.p.copy(h ? h.point : v).addScaledVector(H.off, h ? 0 : k * k);
        U.uS.value = H.r * (0.35 + 0.65 * Math.min(1, H.t * 7)) * (1 + 0.05 * Math.sin(H.t * 31)); U.uM.value.set(0, 1, -1); H.L.intensity = 45 + 20 * Math.sin(H.t * 40);
        if (h) { H.n = h.h && h.h.face ? h.h.face.normal.clone().transformDirection(h.h.object.matrixWorld) : h.ground ? new THREE.Vector3(0, 1, 0) : null; H.r1 = h; if (H.n) H.p.addScaledVector(H.n, H.R * 1.15); H.st = 'open'; H.t = 0; H.open(H); }
        api.pull(H, 2.6, 0.25, dt); }
      else if (H.st === 'open') { const x = Math.min(1, H.t / H.pullT), g = 1 - Math.pow(1 - Math.min(1, x * 3.2), 3), c = x > 0.9 ? Math.max(0.02, 1 - Math.pow((x - 0.9) / 0.1, 2)) : 1; U.uS.value = (H.r + (H.R - H.r) * g) * c * (1 + 0.03 * Math.sin(H.t * 47)); U.uM.value.set(g * (0.4 + 0.6 * x), 1 + 0.35 * x, -1); H.L.intensity = 60 + 240 * x * x;
        api.pull(H, 7 * H.K, 0.35 + 0.65 * x, dt); if (H.t >= H.pullT) blast(H); }
      else { const b = H.t / 0.55; U.uS.value = 5.2 * H.K / Q * 1.4; U.uM.value.set(0, 1, Math.min(1, b)); H.L.intensity = 900 * H.K * Math.exp(-H.t * 7); if (b >= 1) { scene.remove(H.m); H.m.material.dispose(); api.free(H.L); holes.splice(i, 1); continue; } }
      H.m.position.copy(H.p); H.L.position.copy(H.p);
      if (H.st !== 'blast') { H.em += dt * (H.st === 'fly' ? 45 : 170) * (api.low() ? 0.4 : 1); while (H.em > 1) { H.em--; mote(H, H.st === 'fly' ? 1.3 : 4.2 * H.K); } } }
    let w = 0; for (let i = mots.length - 1; i >= 0; i--) { const m = mots[i], H = m.H; m.t += dt; v.copy(H.p).sub(m.p); const d = v.length(), rs = H.m.material.uniforms.uS.value; if (H.st === 'blast' || d < rs * 0.9 || m.t > 2.2) { mots.splice(i, 1); continue; }
      v.divideScalar(d); const G = H.st === 'fly' ? 26 : 34; m.v.addScaledVector(v, G * dt / Math.max(0.25, d * 0.45)); m.v.multiplyScalar(Math.exp(-1.1 * dt)); m.p.addScaledVector(m.v, dt); if (H.st === 'fly') m.p.addScaledVector(H.d, H.spd * dt * 0.8);
      const sp = m.v.length(), l = 0.02 + sp * 0.022; q.setFromUnitVectors(X, u.copy(m.v).divideScalar(sp || 1)); const fade = Math.min(1, m.t * 6); streak.setMatrixAt(w, m4.compose(m.p, q, s3.set(l, m.w * fade, m.w * fade))); const hot = 1 / (1 + d * 0.8); streak.setColorAt(w++, col.setRGB(0.5 + 1.2 * hot, 0.12 + 0.75 * hot * m.c, 1.3 + hot)); }
    streak.count = w; if (w) { streak.instanceMatrix.needsUpdate = true; streak.instanceColor.needsUpdate = true; } }
  return { fire, tick, holes, mots };
}
