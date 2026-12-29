// The 240 x 240 m city (built by blender/city). One vertex format, one material for all solid geometry (texture array + baked light),
// 40 m chunks with three detail levels, a grid of collision boxes for walking AND for bullets (no triangle raycasts).
import * as THREE from 'three';
export const SKY = `
uniform vec3 uSun; uniform float uT;
float h21(vec2 p){ p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
float vn(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(h21(i), h21(i + vec2(1,0)), f.x), mix(h21(i + vec2(0,1)), h21(i + vec2(1,1)), f.x), f.y); }
vec3 skyc(vec3 d){ float y = max(d.y, 0.); vec3 c = mix(vec3(.80,.80,.78), vec3(.36,.56,.86), 1. - exp(-y * 3.6)); c = mix(c, vec3(.13,.28,.58), smoothstep(.25, 1., y));
  float s = max(dot(d, uSun), 0.); return c + vec3(1.,.74,.42) * (pow(s, 8.) * .16 + pow(s, 64.) * .25); }`;
// surface maps: .xy = relief, .z = roughness. Read with explicit gradients so the lookup can sit behind a distance test.
export const SURF = `
#ifdef RELIEF
uniform sampler2DArray uNr;
vec3 relief(vec3 n, vec3 dp1, vec3 dp2, vec2 d1, vec2 d2, vec2 uv, float ly, float k, out float ro){ vec3 q = textureGrad(uNr, vec3(uv, ly), d1, d2).xyz; ro = q.z; vec2 b = (q.xy * 2. - 1.) * k; vec3 bp = cross(dp2, n), ap = cross(n, dp1), T = bp * d1.x + ap * d2.x, B = bp * d1.y + ap * d2.y; float m = max(dot(T, T), dot(B, B)); if (m <= 0.) return n; m = inversesqrt(m); return normalize(n * sqrt(max(1. - dot(b, b), .05)) + T * m * b.x + B * m * b.y); }
#endif
vec3 skyr(vec3 r, float ro){ vec3 d = normalize(vec3(r.x, abs(r.y) + ro * .4, r.z)); vec3 m = mix(vec3(.60,.66,.72), vec3(.30,.47,.74), d.y); return ro > .6 ? m : mix(skyc(d), m, smoothstep(.45, .6, ro)); }
float ggx(vec3 n, vec3 V, vec3 l, float ro){ vec3 h = normalize(l - V); float a = max(ro * ro, .02), a2 = a * a, nh = max(dot(n, h), 0.), d = nh * nh * (a2 - 1.) + 1., lh = max(dot(l, h), .1); return a2 / (d * d * lh * lh * (ro + .5) * 12.566) * max(dot(n, l), 0.); }`;
const VS = `
in vec4 aPos; in vec2 aUv; in vec2 aLm; in vec4 aCol; uniform float uSc; out vec2 vU; out vec2 vL; out vec4 vC; out vec3 vW; flat out int vI;
void main(){ vec4 w = modelMatrix * vec4(aPos.xyz * uSc, 1.); vW = w.xyz; vU = aUv / 512.; vL = aLm; vC = aCol; vI = int(aPos.w + .5); gl_Position = projectionMatrix * viewMatrix * w; }`;
const FS = `
precision highp sampler2DArray; uniform sampler2DArray uTex; uniform sampler2D uLm; uniform float uE, uK; uniform vec3 uFog; uniform vec2 uFd; uniform float uAir;
in vec2 vU; in vec2 vL; in vec4 vC; in vec3 vW; flat in int vI; out vec4 o;
${SKY} ${SURF}
vec3 room(vec2 q, vec3 d, vec3 n, vec3 id){                     // a furnished box behind every pane: no geometry needed
  vec3 T = normalize(cross(vec3(0,1,0), n)), r = vec3(dot(d, T), d.y, max(-dot(d, n), .05)); vec3 p = vec3(q.x * 1.4 + .9, q.y * 1.9 + .6, 0.), R = vec3(3.2, 3., 3.4);
  vec3 t = vec3((r.x > 0. ? R.x - p.x : p.x) / max(abs(r.x), 1e-3), (r.y > 0. ? R.y - p.y : p.y) / max(abs(r.y), 1e-3), R.z / r.z); float m = min(t.x, min(t.y, t.z)); vec3 h = p + r * m;
  vec3 wall = mix(vec3(.62,.50,.36), vec3(.36,.46,.52), fract(id.z * 7.3)), c = m == t.z ? wall : m == t.x ? wall * .72 : r.y > 0. ? vec3(.7) : vec3(.30,.20,.13);
  if (m == t.z) { vec2 g = h.xy; float f = step(.35, g.x) * step(g.x, 1.5) * step(g.y, 1.0 + id.x); c = mix(c, vec3(.18,.12,.09) * (1. + .6 * step(.5, fract(g.y * 3.))), f); f = step(1.9, g.x) * step(g.x, 2.7) * step(1.3, g.y) * step(g.y, 2.1); c = mix(c, vec3(fract(id.x * 5.), .35, fract(id.z * 9.)) * .7, f); }
  float lamp = exp(-length(h - vec3(1.6, 2.7, 1.7)) * .75); vec3 L = mix(vec3(.10,.12,.16) * (1.3 - h.z * .3), vec3(1.9,1.35,.8) * (lamp + .10), id.y); c *= L;
  float cw = .10 + .22 * fract(id.x * 13.); if (fract(id.z * 3.7) > .45 && (q.x < cw || q.x > 1. - cw)) c = mix(vec3(.62,.56,.48), vec3(.45,.2,.16), step(.5, fract(id.x * 3.))) * (.22 + .35 * id.y) * (.75 + .25 * sin(q.x * 90.));
  return c; }
void main(){
  int md = vI / 32, ly = vI - md * 32; vec3 tint = vC.rgb * vC.rgb, c; vec3 V = vW - cameraPosition; float dist = length(V); V /= dist;
  if (ly < 16) { vec3 tx = texture(uTex, vec3(vU, float(ly))).rgb; if (ly == 6) tx = mix(vec3(dot(tx, vec3(.35, .5, .15))), tx, .38) * 1.45; c = tx * tint; float sl = 1.;
    if (md == 0) { vec3 l = texture(uLm, vL).rgb; l *= l; sl = smoothstep(.10, .42, dot(l, vec3(.3, .6, .1))); l *= mix(vec3(.80, .93, 1.16), vec3(1.13, 1.02, .86), sl) * mix(.90, 1.10, sl); c *= l; }      // open shade is lit by blue sky, sunlit walls by a warm sun
#ifdef RELIEF
    float fd = smoothstep(55., 18., dist); vec3 d1 = dFdx(vW), d2 = dFdy(vW); vec2 u1 = dFdx(vU), u2 = dFdy(vU);
    if (fd > 0.) { vec3 g = normalize(cross(d1, d2)); if (dot(g, V) > 0.) g = -g; float ro, mt = ly == 5 || ly == 9 ? 1. : 0.; vec3 n = relief(g, d1, d2, u1, u2, vU, float(ly), fd, ro); mt *= smoothstep(.72, .55, ro); float a0 = max(dot(g, uSun), 0.), a1 = max(dot(n, uSun), 0.), up = (n.y - g.y) * .35 + 1.;
      float k = mix(up * (1. + (dot(n, -V) - dot(g, -V)) * .25), (a1 + .30) / (a0 + .30), sl * step(.02, a0)); c *= clamp(k, .30, 2.1); vec3 r = reflect(V, n); float f = pow(1. - max(-dot(V, n), 0.), 5.), sm = 1. - ro; vec3 F0 = mix(vec3(.04), c * .8 + .1, mt);
      c += (F0 * ggx(n, V, uSun, ro) * vec3(2.6, 2.2, 1.7) * sl + skyr(r, ro) * (F0 + (sm * .8) * f) * sm * sm * mix(.30, .55, sl) * (1. + mt)) * fd / (uE * uK); }
#endif
    c *= uE * uK; }
  else if (ly == 18) c = tint * 2.4;
  else { vec3 n = normalize(cross(dFdx(vW), dFdy(vW))); if (dot(n, V) > 0.) n = -n;
    if (ly == 19) { vec2 p = vW.xz * 1.6; n = normalize(vec3((vn(p + uT * .5) - .5) * .18, 1., (vn(p.yx - uT * .4) - .5) * .18)); }
    vec3 r = reflect(V, n); float f = .05 + .95 * pow(1. - clamp(-dot(V, n), 0., 1.), 5.); vec3 sk = skyc(normalize(vec3(r.x, abs(r.y), r.z)));
    float sil = smoothstep(-.03, .03, r.y - .22 - .25 * vn(vec2(atan(r.x, r.z) * 5., 1.))); sk = mix(vec3(.16,.15,.15), sk, sil);
    if (ly == 16) c = room(vU, V, n, vC.rgb) + sk * (f * .9 + .05);
    else if (ly == 17) { vec2 g = fract(vU), i = floor(vU); float w = step(.2, g.x) * step(g.x, .8) * step(.28, g.y) * step(g.y, .82), k = h21(i + floor(vW.xz * .04)); float aa = clamp(1.4 - fwidth(vU.x) * 2., 0., 1.); c = tint * uE * uK; c = mix(c, mix(c * .42 + sk * .18, vec3(1.1,.8,.45), step(.86, k)), w * aa); }
    else if (ly == 19) c = tint * uE * uK * .6 + sk * (f + .12);
    else c = tint * uE * uK + sk * (f * .6 + .03); }
  float g = clamp((dist - uFd.x) / (uFd.y - uFd.x), 0., 1.), sg = pow(max(dot(V, uSun), 0.), 5.); g = max(g * g * .92, (1. - exp(-max(dist - 18., 0.) * uAir)) * .62); c = mix(c, mix(uFog * vec3(.90, .97, 1.08), uFog * vec3(1.28, 1.10, .84), sg), g);      // air: cool away from the sun, golden towards it
  o = vec4(c, 1.);
  
#ifdef TONE_MAPPING
 o.rgb = toneMapping(o.rgb);
#endif
 o = linearToOutputTexel(o);
}`;
const FA = `
uniform sampler2D uS, uF; uniform float uE, uK; uniform vec3 uFog; uniform vec2 uFd; in vec2 vU; in vec2 vL; in vec4 vC; in vec3 vW; flat in int vI; out vec4 o;
void main(){ vec4 t = vI == 1 ? texture(uF, vU) : texture(uS, vU); if (t.a < .45) discard; vec3 c = t.rgb * vC.rgb * vC.rgb * uE * uK * (vI == 1 ? 1. : 1.15);
  float d = length(vW - cameraPosition), g = clamp((d - uFd.x) / (uFd.y - uFd.x), 0., 1.); c = mix(c, uFog, g * g * .92); o = vec4(c, 1.); 
#ifdef TONE_MAPPING
 o.rgb = toneMapping(o.rgb);
#endif
 o = linearToOutputTexel(o); }`;
export const SUN_DIR = new THREE.Vector3(4, 8, -3).normalize();
export function loadCity({ scene, targets, COL, build, qual, onReady }) {
  const A = 'assets_map/', v = '?v=' + build, low = qual === 'low', U = { uTex: { value: null }, uLm: { value: null }, uS: { value: null }, uF: { value: null }, uE: { value: 2.5 }, uK: { value: 1.4 }, uFog: { value: new THREE.Color(.70, .73, .76) }, uFd: { value: new THREE.Vector2(60, 420) }, uSun: { value: SUN_DIR }, uT: { value: 0 }, uNr: { value: null }, uAir: { value: .0021 } };
  const base = new THREE.ShaderMaterial({ glslVersion: THREE.GLSL3, defines: low ? {} : { RELIEF: 1 }, uniforms: { ...U, uSc: { value: 1 / 512 } }, vertexShader: VS, fragmentShader: FS }), farM = new THREE.ShaderMaterial({ glslVersion: THREE.GLSL3, uniforms: { ...U, uSc: { value: 1 / 64 } }, vertexShader: VS, fragmentShader: FS });
  const alpha = new THREE.ShaderMaterial({ glslVersion: THREE.GLSL3, uniforms: { ...U, uSc: { value: 1 / 512 } }, vertexShader: VS, fragmentShader: FA, side: THREE.DoubleSide });
  // ---- sky dome: drawn last, behind everything
  const dome = new THREE.Mesh(new THREE.SphereGeometry(1, 32, 16), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false, defines: low ? {} : { CLOUDS: 1 }, uniforms: { uSun: U.uSun, uT: U.uT },
    vertexShader: 'varying vec3 vD; void main(){ vD = position; vec4 p = projectionMatrix * mat4(mat3(viewMatrix)) * vec4(position, 1.); gl_Position = p.xyww; }',
    fragmentShader: `varying vec3 vD; ${SKY}
void main(){ vec3 d = normalize(vD), c = skyc(d); c += vec3(1.,.9,.7) * smoothstep(.9994, .9998, dot(d, uSun)) * 6.;
#ifdef CLOUDS
 if (d.y > .03) { vec2 p = d.xz / (d.y + .18) * 1.6 + uT * .004; float n = vn(p) * .5 + vn(p * 2.1 + 3.) * .27 + vn(p * 4.3 + 7.) * .15 + vn(p * 9.1) * .08; float k = smoothstep(.50, .78, n) * smoothstep(.03, .22, d.y); c = mix(c, mix(vec3(.97,.94,.90), vec3(.62,.66,.74), smoothstep(.62, .95, n)), k * .85); }
#endif
 gl_FragColor = vec4(c, 1.);
 #include <tonemapping_fragment>
 #include <colorspace_fragment>
}` })); dome.frustumCulled = false; dome.renderOrder = 50; dome.name = 'sky'; scene.add(dome);
  const readBin = (f) => fetch(A + f + v).then((r) => r.arrayBuffer()).then((ab) => { const h = new Uint8Array(ab, 0, 2); return h[0] === 31 && h[1] === 139 ? new Response(new Blob([ab]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer() : ab; });
  // ---- textures
  const bmp = (f, o) => fetch(A + f + v).then((r) => r.blob()).then((b) => createImageBitmap(b, { colorSpaceConversion: 'none', premultiplyAlpha: 'none', ...o }));
  const tex = (b, srgb) => { const t = new THREE.Texture(b); t.flipY = false; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; t.anisotropy = 4; t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace; t.needsUpdate = true; return t; };
  const jobs = [
    bmp('city_lm' + (low ? '_s' : '') + '.webp', { imageOrientation: 'flipY' }).then((b) => { const t = tex(b, false); t.generateMipmaps = false; t.minFilter = THREE.LinearFilter; U.uLm.value = t; }),
    bmp('city_signs.webp').then((b) => { U.uS.value = tex(b, true); }), bmp('city_leaf.webp').then((b) => { U.uF.value = tex(b, true); }),
    bmp('city_tex2' + (low ? '_s' : '') + '.webp').then(async (b) => { const n = b.width / 4, c = new OffscreenCanvas(n, n).getContext('2d', { willReadFrequently: true }), d = new Uint8Array(n * n * 4 * 20);
      for (let i = 0; i < 20; i++) { c.setTransform(1, 0, 0, -1, 0, n); c.drawImage(b, (i % 4) * n, (i >> 2) * n, n, n, 0, 0, n, n); d.set(c.getImageData(0, 0, n, n).data, i * n * n * 4); if (i === 2 || i === 6) { const k = document.createElement('canvas'); k.width = k.height = 256; k.getContext('2d').drawImage(c.canvas, 0, 0, 256, 256); api.canv[i] = k; } if (i % 4 === 3) await new Promise((r) => setTimeout(r)); }
      const t = new THREE.DataArrayTexture(d, n, n, 20); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.anisotropy = low ? 2 : 4; t.needsUpdate = true; t.onUpdate = () => { t.image.data = null; t.onUpdate = null; }; U.uTex.value = t; b.close(); })];
  // relief and roughness, one grey picture each so nothing is lost to colour compression (not on Low)
  if (!low) jobs.push((async () => { const n = qual === 'med' ? 512 : 1024, d = new Uint8Array(n * n * 4 * 20), c = new OffscreenCanvas(n, n).getContext('2d', { willReadFrequently: true }); c.imageSmoothingQuality = 'high';
    for (const [k, f] of [[0, 'city_nx'], [1, 'city_ny'], [2, 'city_rg']]) { const b = await bmp(f + '.webp'), s = b.width / 4; for (let i = 0; i < 20; i++) { c.setTransform(1, 0, 0, -1, 0, n); c.drawImage(b, (i % 4) * s, (i >> 2) * s, s, s, 0, 0, n, n); const q = c.getImageData(0, 0, n, n).data; for (let p = 0, o = i * n * n * 4 + k; p < q.length; p += 4, o += 4) d[o] = q[p]; if (i % 3 === 2) await new Promise((r) => setTimeout(r)); } b.close(); }
    for (let p = 3; p < d.length; p += 4) d[p] = 255; const t = new THREE.DataArrayTexture(d, n, n, 20); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.anisotropy = 2; t.needsUpdate = true; t.onUpdate = () => { t.image.data = null; t.onUpdate = null; }; U.uNr.value = t; })());
  // ---- collision grid: 8 m cells, every box also listed in the cells within 1.5 m of it
  const CELL = 8, GRID = new Map(), key = (i, j) => (i + 512) * 1024 + j + 512, EMPTY = []; let stamp = 0;
  const addCol = (b) => { const a = Math.floor((b.min.x - 1.5) / CELL), c = Math.floor((b.max.x + 1.5) / CELL), d = Math.floor((b.min.z - 1.5) / CELL), e = Math.floor((b.max.z + 1.5) / CELL); b.q = 0; b.surf = b.surf || 0;
    for (let i = a; i <= c; i++) for (let j = d; j <= e; j++) { const k = key(i, j); let l = GRID.get(k); if (!l) GRID.set(k, l = []); l.push(b); } };
  for (const b of COL) { b.own = true; addCol(b); }                                     // plaza crates and walls: walked on, but bullets hit their real meshes
  const near = (x, z) => GRID.get(key(Math.floor(x / CELL), Math.floor(z / CELL))) || EMPTY;
  const proxy = ['concrete', 'metal', 'wood'].map((s) => { const o = new THREE.Object3D(); o.userData = { surface: s, world: true }; scene.add(o); return o; });
  function cast(o, d, n0, far) {                                                           // walk the grid, slab-test the boxes
    let best = far, hb = null, hn = 0; stamp++; const ix = 1 / (d.x || 1e-9), iy = 1 / (d.y || 1e-9), iz = 1 / (d.z || 1e-9);
    if (api.H) { const H = api.H; let t = Math.max(n0, 0.01), k = 0;                        // open land: step along the ray, longer steps the higher it is above the ground
      for (; t < best && k < 260; k++) { const y = o.y + d.y * t, c = y - Math.max(H(o.x + d.x * t, o.z + d.z * t), api.sea); if (c <= 0) { let a = Math.max(n0, t - api.lastS), b = t; for (let q = 0; q < 9; q++) { const m = (a + b) / 2; if (o.y + d.y * m > Math.max(H(o.x + d.x * m, o.z + d.z * m), api.sea)) a = m; else b = m; } if (b > n0) { best = b; hb = 'ground'; } break; } if (d.y > 0 && y > 115) break; api.lastS = Math.max(0.35, c * 0.55); t += api.lastS; } }
    else if (d.y < 0 && o.y > 0) { const t = -o.y * iy; if (t > n0 && t < best) { best = t; hb = 'ground'; } }
    let i = Math.floor(o.x / CELL), j = Math.floor(o.z / CELL); const si = d.x > 0 ? 1 : -1, sj = d.z > 0 ? 1 : -1; let tx = ((i + (si > 0 ? 1 : 0)) * CELL - o.x) * ix, tz = ((j + (sj > 0 ? 1 : 0)) * CELL - o.z) * iz; const dx = Math.abs(CELL * ix), dz = Math.abs(CELL * iz);
    for (let s = 0, t0 = 0; s < 130 && t0 <= best; s++) { const l = GRID.get(key(i, j));
      if (l) for (const b of l) { if (b.q === stamp || b.own) continue; b.q = stamp; const m = b.min, M = b.max;
        let a = (m.x - o.x) * ix, c = (M.x - o.x) * ix, lo = Math.min(a, c), hi = Math.max(a, c), ax = 0; a = (m.y - o.y) * iy; c = (M.y - o.y) * iy; let q = Math.min(a, c); if (q > lo) { lo = q; ax = 1; } hi = Math.min(hi, Math.max(a, c)); a = (m.z - o.z) * iz; c = (M.z - o.z) * iz; q = Math.min(a, c); if (q > lo) { lo = q; ax = 2; } hi = Math.min(hi, Math.max(a, c));
        if (lo <= hi && lo > n0 && lo < best) { best = lo; hb = b; hn = ax; } }
      if (tx < tz) { t0 = tx; tx += dx; i += si; } else { t0 = tz; tz += dz; j += sj; } }
    return hb ? { t: best, b: hb, ax: hb === 'ground' ? 1 : hn } : null; }
  proxy[0].raycast = (rc, out) => { const r = rc.ray, h = cast(r.origin, r.direction, rc.near, Math.min(rc.far, api.H ? 900 : 400)); if (!h) return; const n = new THREE.Vector3(); if (h.b === 'ground' && api.N) api.N(r.origin.x + r.direction.x * h.t, r.origin.z + r.direction.z * h.t, n); else n.setComponent(h.ax, r.direction.getComponent(h.ax) > 0 ? -1 : 1);
    out.push({ distance: h.t, point: r.at(h.t, new THREE.Vector3()), face: { normal: n, a: 0, b: 0, c: 0 }, object: proxy[h.b === 'ground' ? 0 : h.b.surf] }); };
  targets.push(proxy[0]);
  const meshes = [], api = { near, cast, meshes, U, dome, ready: false, draw: low ? [20, 66, 34] : qual === 'med' ? [42, 140, 62] : [60, 200, 90], ncol: 0, canv: {}, lod: 1, H: null, N: null, sea: -1e9, lastS: 1, addCol, GRID, alphaMat: () => alpha,
    tick(cam, t) { U.uT.value = t; const p = cam.position; for (const m of meshes) { if (m.k === 0) continue; const b = m.bb, dx = Math.max(b.min.x - p.x, 0, p.x - b.max.x), dy = Math.max(b.min.y - p.y, 0, p.y - b.max.y), dz = Math.max(b.min.z - p.z, 0, p.z - b.max.z), d = Math.sqrt(dx * dx + dy * dy + dz * dz); m.o.visible = d < api.lod * api.draw[m.k === 2 ? 0 : m.k === 3 ? 2 : 1]; } } };
  // battle royale: the city stands in open land, so the outer wall and the painted skyline go away (and come back for the range)
  const isWall = (x0, z0, x1, z1) => x1 <= -118.5 || x0 >= 118.5 || z1 <= -108.5 || z0 >= 128.5; let cut = null;
  api.open = (on) => { if (on === !!cut) return; if (on) { cut = { v: [], b: [] };
      for (const m of meshes) { if (m.kind === 'far') { m.o.visible = false; m.o.layers.disableAll(); continue; } if (m.bb.min.x > -118 && m.bb.max.x < 118 && m.bb.min.z > -108 && m.bb.max.z < 128) continue; const B = m.o.geometry.attributes.aPos.data, a = B.array, n = a.length / 40, o = m.o.position, s = 1 / 512; let ch = null;
        for (let q = 0; q < n; q++) { let x0 = 1e9, x1 = -1e9, z0 = 1e9, z1 = -1e9, y1 = -1e9; for (let k = 0; k < 4; k++) { const i = q * 40 + k * 10, x = a[i] * s + o.x, y = a[i + 1] * s + o.y, z = a[i + 2] * s + o.z; x0 = Math.min(x0, x); x1 = Math.max(x1, x); z0 = Math.min(z0, z); z1 = Math.max(z1, z); y1 = Math.max(y1, y); } if (y1 > 0.3 && isWall(x0, z0, x1, z1)) { ch ||= a.slice(); for (let k = 1; k < 4; k++) for (let c = 0; c < 3; c++) a[q * 40 + k * 10 + c] = a[q * 40 + c]; } }
        if (ch) { cut.v.push([B, ch]); B.needsUpdate = true; } }
      for (const [k, l] of GRID) { const w = l.filter((b) => !b.isl && b.max.y > 0.3 && isWall(b.min.x, b.min.z, b.max.x, b.max.z)); if (w.length) { cut.b.push([k, w]); GRID.set(k, l.filter((b) => !w.includes(b))); } } }
    else { for (const [B, ch] of cut.v) { B.array.set(ch); B.needsUpdate = true; } for (const [k, w] of cut.b) GRID.set(k, (GRID.get(k) || []).concat(w)); for (const m of meshes) if (m.kind === 'far') { m.o.visible = true; m.o.layers.enable(0); } cut = null; } };
  api.bin = readBin;
  api.img = (f) => bmp(f).then((b) => tex(b, true));
  jobs.push(readBin('city.bin').then((ab) => {
    const hl = new DataView(ab).getUint32(0, true), H = JSON.parse(new TextDecoder().decode(new Uint8Array(ab, 4, hl))), o0 = 4 + hl; U.uE.value = H.emax;
    const idx = new Uint32Array(H.maxq * 6); for (let i = 0, q = 0; q < H.maxq; q++) { const a = q * 4; idx[i++] = a; idx[i++] = a + 1; idx[i++] = a + 2; idx[i++] = a; idx[i++] = a + 2; idx[i++] = a + 3; }
    const IB = new THREE.BufferAttribute(idx, 1);
    for (const c of H.chunks) { const by = new Uint8Array(ab, o0 + c.off, c.n * 20), raw = by.slice().buffer, s16 = new THREE.InterleavedBuffer(new Int16Array(raw), 10), u16 = new THREE.InterleavedBuffer(new Uint16Array(raw), 10), u8 = new THREE.InterleavedBuffer(new Uint8Array(raw), 20), g = new THREE.BufferGeometry();
      g.setAttribute('aPos', new THREE.InterleavedBufferAttribute(s16, 4, 0)); g.setAttribute('aUv', new THREE.InterleavedBufferAttribute(s16, 2, 4)); g.setAttribute('aLm', new THREE.InterleavedBufferAttribute(u16, 2, 6, true)); g.setAttribute('aCol', new THREE.InterleavedBufferAttribute(u8, 4, 16, true)); g.setIndex(IB); g.setDrawRange(0, c.n / 4 * 6);
      const bb = new THREE.Box3(new THREE.Vector3(...c.lo), new THREE.Vector3(...c.hi)), org = new THREE.Vector3(...c.org); g.boundingBox = bb.clone().translate(org.clone().negate()); g.boundingSphere = g.boundingBox.getBoundingSphere(new THREE.Sphere());
      const m = new THREE.Mesh(g, c.kind === 'a' ? alpha : c.kind === 'far' ? farM : base); m.position.copy(org); m.updateMatrix(); m.updateMatrixWorld(); m.matrixAutoUpdate = false; m.matrixWorldAutoUpdate = false; m.castShadow = m.receiveShadow = false; m.visible = false; m.raycast = () => {}; scene.add(m); m.renderOrder = c.kind === 'far' ? 2 : 0; meshes.push({ o: m, bb, k: c.kind === '2' ? 2 : c.kind === '3' ? 3 : c.kind === '1' || c.kind === 'a' ? 1 : 0, kind: c.kind }); }
    const C = new Float32Array(ab.slice(o0 + H.col.off, o0 + H.col.off + H.col.n * 28)); api.ncol = H.col.n;
    for (let i = 0; i < C.length; i += 7) { const b = new THREE.Box3(new THREE.Vector3(C[i], C[i + 1], C[i + 2]), new THREE.Vector3(C[i + 3], C[i + 4], C[i + 5])); b.surf = C[i + 6]; addCol(b); } }));
  Promise.all(jobs).then(() => { for (const m of meshes) m.o.visible = true; api.ready = true; onReady && onReady(api); }).catch((e) => console.error('city', e));
  return api;
}
