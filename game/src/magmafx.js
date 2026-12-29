// Magma: globs of molten rock. One instanced draw call for everything molten: the flying globs, the drops they shed, the splatter thrown by a hit and the
// puddles it leaves. Each instance carries its own heat, so it runs from yellow-white through orange and red to black crust with glowing cracks as it cools.
import * as THREE from 'three';
const MAX = 220, rr = (a, b) => a + Math.random() * (b - a), G = 9.8;
const VS = `attribute vec4 iH; uniform float uT; varying vec3 vO; varying vec3 vN; varying vec4 vH; varying vec3 vV;
float w3(vec3 p){ return sin(p.x * 2.1 + sin(p.y * 1.7 + p.z)) * cos(p.y * 2.3 + sin(p.z * 1.9)) * 0.6 + sin(p.z * 3.7 + p.x * 2.9 + p.y) * 0.4; }
void main(){ vec3 n = normalize(position); float t = uT * iH.w + iH.y * 17.0; float d = w3(n * 1.25 + vec3(t * 1.3, -t, iH.y * 9.0)); vec3 p = position * (1.0 + iH.z * d);
 vO = n * 1.25 + iH.y * 31.0; vH = iH; vec4 wp = instanceMatrix * vec4(p, 1.0); vec4 mv = viewMatrix * modelMatrix * wp; vV = -mv.xyz; mat3 m = mat3(instanceMatrix); vec3 s2 = vec3(dot(m[0], m[0]), dot(m[1], m[1]), dot(m[2], m[2]));
 vN = normalize((viewMatrix * vec4(m * (n / s2), 0.0)).xyz); gl_Position = projectionMatrix * mv; }`;
// iH: heat 0-1.2, seed, wobble, flow speed
const FS = `uniform float uT; varying vec3 vO; varying vec3 vN; varying vec4 vH; varying vec3 vV;
float h(vec3 p){ p = fract(p * 0.3183099 + 0.1); p *= 17.0; return fract(p.x * p.y * p.z * (p.x + p.y + p.z)); }
float n3(vec3 x){ vec3 i = floor(x), f = fract(x); f = f * f * (3.0 - 2.0 * f); return mix(mix(mix(h(i), h(i + vec3(1,0,0)), f.x), mix(h(i + vec3(0,1,0)), h(i + vec3(1,1,0)), f.x), f.y), mix(mix(h(i + vec3(0,0,1)), h(i + vec3(1,0,1)), f.x), mix(h(i + vec3(0,1,1)), h(i + vec3(1,1,1)), f.x), f.y), f.z); }
void main(){ float fl = uT * 0.35 * vH.w; vec3 q = vO * 2.3 + vec3(0.0, fl, fl * 0.6); float a = n3(q), b = n3(q * 2.3 + a * 1.8), c = n3(q * 5.1), n = a * 0.55 + b * 0.3 + c * 0.15;
 float crack = 1.0 - smoothstep(0.0, 0.10, abs(a * 0.6 + b * 0.4 - 0.5)); float heat = vH.x, skin = smoothstep(heat * 0.95 - 0.12, heat * 0.95 + 0.10, n + 0.10);
 float t = heat * (1.0 - 0.72 * skin) + crack * skin * heat * 0.75 + (0.5 - n) * 0.35 * heat; t = clamp(t, 0.0, 1.25);
 vec3 e = vec3(3.0 * smoothstep(0.06, 0.80, t), 1.0 * pow(max(t - 0.14, 0.0), 2.0), 0.16 * pow(max(t - 0.5, 0.0), 3.0));
 vec3 N = normalize(vN), V = normalize(vV); float up = 0.5 + 0.5 * N.y, f = pow(1.0 - max(dot(N, V), 0.0), 2.0); vec3 rock = vec3(0.045, 0.040, 0.038) * (0.5 + 1.2 * up) * (0.6 + 0.8 * c);
 gl_FragColor = vec4(rock * skin + e * (1.0 - 0.35 * f), 1.0);
 #include <tonemapping_fragment>
 #include <colorspace_fragment>
}`;
export function createMagmaFX(scene, api) {                   // api: ground(x, z, y), boom (createBoomFX), light() / free(L), glow (texture), low()
  const g = new THREE.IcosahedronGeometry(1, 3), iH = new THREE.InstancedBufferAttribute(new Float32Array(MAX * 4), 4); iH.setUsage(THREE.DynamicDrawUsage); g.setAttribute('iH', iH);
  const U = { uT: { value: 0 } }, mesh = new THREE.InstancedMesh(g, new THREE.ShaderMaterial({ uniforms: U, vertexShader: VS, fragmentShader: FS }), MAX); mesh.frustumCulled = false; mesh.count = 0; scene.add(mesh);
  const globs = [], bits = [], m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), s3 = new THREE.Vector3(), v = new THREE.Vector3(), Z = new THREE.Vector3(0, 0, 1), Y = new THREE.Vector3(0, 1, 0);
  const bit = (p, vel, r, o = {}) => { if (bits.length > MAX - 24) { const i = bits.findIndex((b) => b.stuck); bits.splice(i < 0 ? 0 : i, 1); } bits.push({ p: p.clone(), v: vel.clone(), r, heat: 0.85, seed: Math.random(), t: 0, life: rr(4.5, 7), ...o }); };
  const path = (B, t, out) => { out.copy(B.o).addScaledVector(B.d, B.spd * t); out.y -= 0.5 * B.g * t * t; return out; };
  // o: eye, d: direction, spd m/s, g m/s2, a: barrel tip, r: glob radius, done(hit): called when it lands. The hit test runs along the flight, one short ray per frame, so a shot never stalls.
  function fire(B) { B.off = B.a.clone().sub(B.o); B.t = 0; B.seed = Math.random(); B.p = B.a.clone(); B.e = B.o.clone(); B.v = B.d.clone(); B.drip = 0; B.tr = 0;
    B.sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: api.glow, color: 0xff6a1a, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, opacity: 0.32, toneMapped: false })); B.sp.frustumCulled = false; B.sp.position.copy(B.p); scene.add(B.sp);
    if (B.lit) { B.L = api.light(); B.L.color.setHex(0xff6a20); B.L.intensity = 60; B.L.position.copy(B.p); } globs.push(B); }
  function spit(a, d, n = 9) { for (let i = 0; i < n; i++) bit(a, v.copy(d).multiplyScalar(rr(3, 9)).add(new THREE.Vector3(rr(-1.3, 1.3), rr(-0.4, 1.8), rr(-1.3, 1.3))), rr(0.006, 0.016), { life: rr(0.8, 1.6), noP: 1 }); }
  function splat(p, n, K, pool = true) {                                   // lava thrown out of the hit: fat gobs, thin strings, and a pool where it landed
    const N = n ? n.clone() : Y.clone(), e = Math.round((api.low() ? 7 : 15) * (0.5 + 0.5 * K));
    for (let i = 0; i < e; i++) { const d = new THREE.Vector3(rr(-1, 1), rr(-0.2, 1), rr(-1, 1)).normalize().addScaledVector(N, 0.9).normalize(); bit(v.copy(p).addScaledVector(N, 0.08).clone(), d.multiplyScalar(rr(2.2, 7.5) * Math.sqrt(K)), rr(0.025, 0.075) * K * (i % 4 ? 1 : 1.5)); }
    if (n && pool) bits.push({ p: p.clone().addScaledVector(N, 0.01), v: new THREE.Vector3(), r: rr(0.42, 0.55) * K, heat: 0.95, seed: Math.random(), t: 0, life: rr(6.5, 8.5), stuck: 1, n: N, st: 0 }); }
  function tick(dt) {
    U.uT.value += dt; let w = 0;
    for (let i = globs.length - 1; i >= 0; i--) { const B = globs[i]; B.t += dt; const e1 = path(B, B.t, new THREE.Vector3()), hit = api.hit(B.e, e1) || (B.t > 3 ? { point: e1.clone(), t: 3, h: null } : null); s3.copy(B.p); B.e.copy(e1); if (hit) B.p.copy(hit.point); else { const k = Math.max(0, 1 - B.t / 0.3); B.p.copy(e1).addScaledVector(B.off, k * k); } if (dt > 0) B.v.copy(B.p).sub(s3).divideScalar(Math.max(dt, 1e-3));
      B.sp.position.copy(B.p); B.sp.scale.setScalar(B.r * rr(5.4, 6.4)); if (B.L) B.L.position.copy(B.p);
      if ((B.tr -= dt) < 0) { B.tr = api.low() ? 0.04 : 0.022; const c = rr(0.05, 0.09), bk = Math.min(B.t, 0.012 + B.r * 0.05); api.boom.add({ x: B.p.x - B.v.x * bk, y: B.p.y - B.v.y * bk + B.r * 0.3, z: B.p.z - B.v.z * bk, vx: B.v.x * 0.12 + rr(-0.4, 0.4), vy: B.v.y * 0.12 + rr(0, 0.6), vz: B.v.z * 0.12 + rr(-0.4, 0.4), drag: 3, buoy: 1.4, s0: B.r * 0.7, s1: B.r * rr(1.3, 2.1), gk: 6, life: rr(0.14, 0.32), heat: rr(0.8, 1.05), cool: 4.5, a: 0.3, r: c, g: c * 0.9, b: c * 0.8, e0: 0.12, spin: rr(-2, 2), gy: -99 }); }
      if ((B.drip -= dt) < 0) { B.drip = rr(0.03, 0.07); bit(B.p, v.copy(B.v).multiplyScalar(0.55).add(new THREE.Vector3(rr(-0.8, 0.8), rr(-1, 0.5), rr(-0.8, 0.8))), B.r * rr(0.14, 0.3), { life: rr(1.2, 2.4) }); }
      if (hit) { scene.remove(B.sp); B.sp.material.dispose(); if (B.L) api.free(B.L); globs.splice(i, 1); B.done(hit); } }
    for (const B of globs) { const l = Math.min(0.55, B.v.length() * 0.012), th = 1 / Math.sqrt(1 + l); q.setFromUnitVectors(Z, s3.copy(B.v).normalize()); m4.compose(B.p, q, s3.set(B.r * th, B.r * th, B.r * (1 + l))); mesh.setMatrixAt(w, m4); iH.setXYZW(w++, 0.74, B.seed, 0.24, 2.6); }
    for (let i = bits.length - 1; i >= 0; i--) { const b = bits[i]; b.t += dt; if (b.t > b.life) { bits.splice(i, 1); continue; }
      if (!b.stuck) { b.v.y -= G * dt; b.v.multiplyScalar(Math.exp(-0.5 * dt)); b.p.addScaledVector(b.v, dt); b.heat *= Math.exp(-0.45 * dt); const gy = api.ground(b.p.x, b.p.z, b.p.y + 0.4);
        if (b.p.y <= gy + b.r * 0.4 && b.v.y < 0) { if (b.noP) { bits.splice(i, 1); continue; } b.p.y = gy + 0.004; b.stuck = 1; b.n = Y; b.st = b.t; b.r *= rr(1.5, 2.1); } }
      else b.heat *= Math.exp(-(b.r > 0.15 ? 0.2 : 0.34) * dt); }
    for (const b of bits) { if (w >= MAX) break; const out = Math.min(1, (b.life - b.t) / 0.7);
      if (b.stuck) { const k = 1 - Math.exp(-(b.t - b.st) * 11); q.setFromUnitVectors(Z, b.n); s3.set(b.r * (0.45 + 0.55 * k) * out, b.r * (0.45 + 0.55 * k) * out * (0.75 + 0.25 * b.seed), b.r * (0.5 - 0.36 * k) * out); m4.compose(b.p, q, s3); iH.setXYZW(w, b.heat, b.seed, 0.24, 0.5); }
      else { const sp = b.v.length(), l = Math.min(1.6, sp * 0.16), th = 1 / Math.sqrt(1 + l); q.setFromUnitVectors(Z, sp > 0.01 ? s3.copy(b.v).divideScalar(sp) : Z); m4.compose(b.p, q, s3.set(b.r * th * out, b.r * th * out, b.r * (1 + l) * out)); iH.setXYZW(w, b.heat, b.seed, 0.22, 2); }
      mesh.setMatrixAt(w++, m4); }
    mesh.count = w; if (w) { mesh.instanceMatrix.needsUpdate = true; iH.needsUpdate = true; }
  }
  return { fire, spit, splat, tick, globs, bits };
}
