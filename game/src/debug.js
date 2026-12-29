// Developer tools (press ` or F2, the DEV button, or open with ?debug). Off = nothing here runs; on = the game's own state is only read, never replaced:
// render views are temporary material copies, overlays live in their own scene, and the free camera is a second camera.
import * as THREE from 'three';
const VIEW = {   // final pixel written after tone mapping. std = needs a lit (standard) material
  lit: ['Final image', 'the normal game picture'], wire: ['Wireframe', 'every triangle edge'], clay: ['Clay', 'shape and lighting without paint'],
  albedo: ['Base colour', 'paint texture, no lighting', 'linearToOutputTexel(vec4(diffuseColor.rgb, 1.0)).rgb'], normal: ['Normals', 'surface direction, normal maps included', 'inverseTransformDirection(normalize(normal), viewMatrix) * 0.5 + 0.5', 1],
  rough: ['Roughness', 'white = matte, black = polished', 'vec3(roughnessFactor)', 1], metal: ['Metalness', 'white = bare metal', 'vec3(metalnessFactor)', 1],
  bake: ['Baked light', 'city light map; guns show baked corner shading', `
#ifdef USE_AOMAP
 vec3(texture2D(aoMap, vAoMapUv).r)
#else
 vec3(0.25)
#endif
`],
  uv: ['UV checker', 'texture layout and stretching', '(mod(floor(DUV.x * 64.0) + floor(DUV.y * 64.0), 2.0) * 0.45 + 0.3) * vec3(fract(DUV) + 0.4, 1.0)'],
  parts: ['Part colours', 'one colour per separate mesh', 'uDbg * (0.45 + 0.55 * DSH)'], over: ['Overdraw', 'brighter = pixels painted more often', 'vec3(0.10, 0.045, 0.02)'] };
const OV = { col: ['Collision boxes', 'green = floors, orange = walls, blue = player'], skel: ['Skeleton', 'body bones; arm bones in first person'], aim: ['Aim + barrel lines', 'yellow = eye to hit point, red = barrel to hit point'],
  shots: ['Shot history', 'path of the last 80 rounds'], hit: ['Target boxes', 'things that count damage'], path: ['Movement trail', 'blue = slow, red = fast'], light: ['Sun shadow volume', 'area covered by the live shadow map'], eye: ['Player camera', 'what the player sees (use with free camera)'], grid: ['1 m grid', 'at the player\'s feet'] };
const NW = '(normalize(cross(dFdx(vW), dFdy(vW))) * (dot(cross(dFdx(vW), dFdy(vW)), vW - cameraPosition) > 0.0 ? -1.0 : 1.0))', CHK = (v) => `(mod(floor(${v}.x * 4.0) + floor(${v}.y * 4.0), 2.0) * 0.45 + 0.3) * vec3(fract(${v}) + 0.4, 1.0)`;
const CITYV = { wire: 'vec3(0.45, 0.9, 1.0) * clamp(24.0 / length(vW - cameraPosition), 0.12, 0.8)', clay: `vec3(0.62) * (0.35 + 0.65 * clamp(dot(${NW}, normalize(vec3(4.0, 8.0, -3.0))), 0.0, 1.0))`, albedo: 'linearToOutputTexel(vec4(ALB, 1.0)).rgb', normal: NW + ' * 0.5 + 0.5', rough: 'vec3(0.5)', metal: 'vec3(0.0)', bake: 'BAKE', uv: CHK('vU'),
  parts: `uDbg * (0.45 + 0.55 * abs(dot(${NW}, normalize(vec3(0.4, 0.8, 0.45)))))`, over: 'vec3(0.10, 0.045, 0.02)' };
export function createDebug(X) {
  const { S, GUNS, ORDER, TIER, DMG, scene, camera, renderer, targets, MV } = X, D = { on: false, cam: null, view: 'lit', ov: new Set(), speed: 1, paused: false, stats: true, ammo: false, auto: false, clean: false, n: 0 };
  const el = document.createElement('div'), tag = document.createElement('button'), read = document.createElement('div'); let built = false, armed = false;
  const css = document.createElement('style'); css.textContent = `#dbg{display:none;position:fixed;left:16px;top:16px;width:min(330px,calc(100% - 32px));max-height:calc(100% - 32px);overflow:auto;background:#0b0d10ee;padding:12px 14px;border-radius:8px;box-sizing:border-box;z-index:20;font-size:12px}
#dbg{color-scheme:dark}#dbg h4{margin:12px 0 5px;color:#7fe3ff;font-size:12px}#dbg button,#dbg select,#dbg input[type=text]{background:#22272e;color:#dfe6ea;border:1px solid #3a414a;border-radius:4px;padding:4px 7px;margin:2px 2px 2px 0;font:inherit}#dbg button{cursor:pointer}#dbg button.a{background:#1f6f8b;border-color:#7fe3ff;color:#fff}
#dbg button:focus-visible,#dbgtag:focus-visible{outline:2px solid #ffd27a}#dbg label{display:block;margin:3px 0}#dbg .k{opacity:.7;margin:2px 0}#dbg input[type=text]{width:100%;box-sizing:border-box}#dbg input[type=range]{width:150px;vertical-align:middle}#dbg pre{margin:4px 0;white-space:pre-wrap;font:inherit}
#dbgtag{position:fixed;left:16px;top:16px;z-index:19;background:#0009;color:#dfe6ea;border:1px solid #3a414a;border-radius:4px;padding:5px 9px;font:12px ui-monospace,Consolas,monospace;cursor:pointer}
#dbgread{display:none;position:fixed;right:16px;top:16px;z-index:18;background:#0b0d10cc;padding:9px 12px;border-radius:6px;font-size:12px;white-space:pre;pointer-events:none;max-width:calc(100% - 32px);box-sizing:border-box;overflow:hidden}#dbgread canvas{display:block;margin-bottom:6px}`;
  document.head.append(css); el.id = 'dbg'; tag.id = 'dbgtag'; tag.textContent = 'DEV F2'; tag.title = 'Developer tools'; read.id = 'dbgread'; const gr = document.createElement('canvas'), txt = document.createElement('div'); gr.width = 240; gr.height = 46; read.append(gr, txt); document.body.append(el, tag, read);
  const gx = gr.getContext('2d'), $ = (q) => el.querySelector(q), $$ = (q) => [...el.querySelectorAll(q)];

  // ---- render views
  let cache = new Map(), swapped = [], hid = []; const hue = (id) => new THREE.Color().setHSL((id * 0.61803) % 1, 0.75, 0.55);
  function variant(m, mesh) {
    const key = D.view === 'parts' ? mesh.uuid + m.uuid : m.uuid; let v = cache.get(key); if (v) return v;
    const ud = m.userData, un = m.uniforms; m.userData = {}; if (un) m.uniforms = {}; try { v = m.clone(); } finally { m.userData = ud; if (un) m.uniforms = un; }
    const k = D.view, V = VIEW[k], std = !!m.isMeshStandardMaterial, col = { value: hue(mesh.id) }; v.fog = k === 'clay' && m.fog;
    if (k === 'over') Object.assign(v, { transparent: true, blending: THREE.AdditiveBlending, depthTest: false, depthWrite: false, opacity: 1, alphaTest: 0 });
    if (k === 'wire') Object.assign(v, { wireframe: true, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, opacity: 1, alphaTest: 0 });
    if (un) { const F0 = m.fragmentShader, H = (q) => F0.includes(q), solid = H('ly = vI'), quad = !!m.uniforms.uSc, land = H('uNm'), src = land ? F0.replace('float nl = max(dot(m, uSun)', 'vec3 LAND = c; float nl = max(dot(m, uSun)') : F0, i2 = src.lastIndexOf('}'); v.uniforms = { ...un, uDbg: col };   // the city's own shader
      v.fragmentShader = 'uniform vec3 uDbg;\n' + src.slice(0, i2) + (solid ? ' vec3 ALB = ly < 16 ? texture(uTex, vec3(vU, float(ly))).rgb * tint : ly == 16 ? vec3(0.03, 0.045, 0.06) : tint;' : ' vec3 ALB = ' + (land ? 'LAND' : H('in vec3 vT') ? 'vT' : H('vec4 t =') ? (H('vC') ? 't.rgb * vC.rgb * vC.rgb' : 't.rgb') : 'vec3(0.02, 0.07, 0.08)') + ';')
        + (H('uLm;') || H('uLm,') ? ' vec3 BAKE = ly < 16 && md == 0 ? texture(uLm, vL).rgb : vec3(0.25);' : ' vec3 BAKE = vec3(0.25);') + ` o = vec4(${(H('in vec2 vU') ? CITYV[k] : CITYV[k].replaceAll('vU', '(vW.xz * 0.1)'))}, 1.0); }`;
      if (k === 'wire' && quad) { Object.assign(v, { wireframe: false, transparent: m.transparent, blending: m.blending, depthWrite: true }); v.side = THREE.DoubleSide; v.vertexShader = 'out vec2 vQ;\n' + m.vertexShader.replace('void main(){', 'void main(){ int qi = gl_VertexID % 4; vQ = vec2(qi == 1 || qi == 2 ? 1. : 0., qi > 1 ? 1. : 0.);');   // city = quads only: edges and the diagonal come from the corner number
        v.fragmentShader = 'in vec2 vQ;\n' + v.fragmentShader.replace(/void main\(\)\s*\{(?![\s\S]*void main)/, 'void main(){ vec2 qf = max(fwidth(vQ), 1e-5), qe = min(vQ, 1. - vQ) / qf; float qd = min(min(qe.x, qe.y), abs(vQ.x - vQ.y) / max(fwidth(vQ.x - vQ.y), 1e-5)); if (qd > .7) discard;'); }
      cache.set(key, v); return v; }
    v.onBeforeCompile = (s, r) => { m.onBeforeCompile(s, r); s.uniforms.uDbg = col; let ex = k === 'wire' ? 'vec3(0.10, 0.20, 0.23)' : V[2];
      if (k === 'clay') { s.fragmentShader = s.fragmentShader.replace('#include <lights_physical_fragment>', 'diffuseColor.rgb = vec3(0.5); metalnessFactor = 0.0; roughnessFactor = 0.75;\n#include <lights_physical_fragment>'); return; }
      if (V[3] && !std) ex = 'vec3(0.5)';
      s.fragmentShader = 'uniform vec3 uDbg;\n' + s.fragmentShader.replace('#include <colorspace_fragment>', `
#ifdef USE_MAP
 vec2 DUV = vMapUv;
#else
 vec2 DUV = vec2(0.0);
#endif
 float DSH = ${std ? 'clamp(normalize(normal).z, 0.0, 1.0)' : '1.0'}; gl_FragColor.rgb = ${ex};`); };
    v.customProgramCacheKey = () => m.customProgramCacheKey() + '|dbg:' + k; cache.set(key, v); return v; }
  const okMat = (m) => m && (m.isShaderMaterial && m.uniforms.uSun && m.side !== THREE.BackSide && m.colorWrite && m.fragmentShader.includes('air(') || m.isMeshStandardMaterial || m.isMeshBasicMaterial || m.isMeshLambertMaterial) && m.blending !== THREE.AdditiveBlending;
  function swap(root) { root.traverseVisible((o) => { if (!o.isMesh || !o.material) return; const m = o.material, a = Array.isArray(m); if (m.isShaderMaterial && m.side === THREE.BackSide && m.uniforms.uSun && D.view !== 'clay') { hid.push(o); o.visible = false; return; } if (a ? !m.some(okMat) : !okMat(m)) return;
    swapped.push(o, m); o.material = a ? m.map((q) => (okMat(q) ? variant(q, o) : q)) : variant(m, o); }); }
  function unswap() { for (let i = 0; i < swapped.length; i += 2) swapped[i].material = swapped[i + 1]; swapped.length = 0; for (const o of hid) o.visible = true; hid.length = 0; }
  function setView(k) { if (!VIEW[k]) return; for (const v of cache.values()) v.dispose(); cache = new Map(); D.view = k; ui(); }

  // ---- overlays: own scene, drawn on top of the finished frame
  const ov = new THREE.Scene(), mkL = (n, th) => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * 6), 3).setUsage(THREE.DynamicDrawUsage)); g.setAttribute('color', new THREE.BufferAttribute(new Float32Array(n * 6), 3).setUsage(THREE.DynamicDrawUsage));
    const l = new THREE.LineSegments(g, new THREE.LineBasicMaterial({ vertexColors: true, depthTest: !th, transparent: true, toneMapped: false, fog: false })); l.frustumCulled = false; l.n = 0; l.max = n; ov.add(l); return l; };
  const L = { col: mkL(24000), skel: mkL(300, 1), aim: mkL(40, 1), shots: mkL(400), hit: mkL(2000), path: mkL(1200), mark: mkL(8, 1) }, fpSk = mkL(300, 1), fpS = new THREE.Scene(); fpS.add(fpSk);
  const seg = (l, a, b, c, c2) => { if (l.n >= l.max) return; const P = l.geometry.attributes.position.array, C = l.geometry.attributes.color.array, i = l.n++ * 6; a.toArray(P, i); b.toArray(P, i + 3); c.toArray(C, i); (c2 || c).toArray(C, i + 3); };
  const done = (l) => { l.geometry.setDrawRange(0, l.n * 2); l.geometry.attributes.position.needsUpdate = l.geometry.attributes.color.needsUpdate = true; };
  const C = (h) => new THREE.Color(h), GRN = C(0x40ff80), ORG = C(0xff9a30), BLU = C(0x40a0ff), YEL = C(0xffe040), RED = C(0xff4040), WHT = C(0xffffff), CYN = C(0x40ffff);
  const _a = new THREE.Vector3(), _b = new THREE.Vector3();
  function box(l, lo, hi, c) { const p = (i) => new THREE.Vector3(i & 1 ? hi.x : lo.x, i & 2 ? hi.y : lo.y, i & 4 ? hi.z : lo.z); for (const [i, j] of [[0, 1], [2, 3], [4, 5], [6, 7], [0, 2], [1, 3], [4, 6], [5, 7], [0, 4], [1, 5], [2, 6], [3, 7]]) seg(l, p(i), p(j), c); }
  const shotsLog = [], seen = new WeakSet(), trail = []; let colT = 0, light = null, eyeH = null, gridH = null, aim = null, marks = [];
  const ray = new THREE.Raycaster(), mid = new THREE.Vector2();
  function aimHit(c = D.cam || camera) { c.updateMatrixWorld(); ray.setFromCamera(mid, c); ray.far = 400; const h = ray.intersectObjects(targets, false)[0]; return h ? { p: h.point.clone(), n: h.face ? h.face.normal.clone().transformDirection(h.object.matrixWorld) : new THREE.Vector3(0, 1, 0), d: h.distance, surf: h.object.userData.surface || 'metal', world: !!h.object.userData.world } : null; }
  const boneLines = (l, root) => { l.n = 0; root.traverse((o) => { if (o.isBone && /^mixamorig/.test(o.name) && o.parent && /^mixamorig/.test(o.parent.name)) seg(l, o.parent.getWorldPosition(_a), o.getWorldPosition(_b), CYN, WHT); }); done(l); };
  function overlays() { const man = X.man(), O = D.ov, now = performance.now(), mp = man.position;
    for (const k in L) L[k].visible = k === 'mark' || O.has(k);
    if (O.has('col') && now - colT > 200) { colT = now; const l = L.col, set = new Set(); l.n = 0; for (let x = -24; x <= 24; x += 8) for (let z = -24; z <= 24; z += 8) for (const b of X.near(mp.x + x, mp.z + z) || []) set.add(b); D.nCol = set.size;
      for (const b of set) box(l, b.min, b.max, b.max.y <= mp.y + MV.step ? GRN : ORG); }
    if (O.has('col')) { const l = L.col, r = MV.radius, n0 = l.n; box(l, _a.set(mp.x - r, mp.y, mp.z - r), _b.set(mp.x + r, mp.y + 1.8, mp.z + r), BLU); done(l); l.n = n0; }
    if (O.has('skel') && !S.fp) boneLines(L.skel, man); else L.skel.visible = false;
    aim = O.has('aim') ? aimHit(camera) : null; if (O.has('aim')) { const l = L.aim; l.n = 0; if (aim && S.gun) { const m = X.muzzle(S.gun, new THREE.Vector3()), e = camera.getWorldPosition(new THREE.Vector3()); e.y -= 0.02; seg(l, e, aim.p, YEL); seg(l, m, aim.p, RED); seg(l, aim.p, _b.copy(aim.n).multiplyScalar(0.4).add(aim.p), GRN);
        for (const [x, y, z] of [[1, 0, 0], [0, 1, 0], [0, 0, 1]]) seg(l, _a.set(x, y, z).multiplyScalar(-0.06).add(aim.p), _b.set(x, y, z).multiplyScalar(0.06).add(aim.p), WHT); } done(l); }
    for (const t of X.tracers) if (!seen.has(t)) { seen.add(t); shotsLog.push([t.a.clone(), t.a.clone().addScaledVector(t.d, t.dist)]); if (shotsLog.length > 80) shotsLog.shift(); }
    if (O.has('shots')) { const l = L.shots; l.n = 0; shotsLog.forEach(([a, b], i) => { seg(l, a, b, YEL, RED); for (const [x, y, z] of [[1, 0, 0], [0, 1, 0], [0, 0, 1]]) seg(l, _a.set(x, y, z).multiplyScalar(-0.04).add(b), _b.set(x, y, z).multiplyScalar(0.04).add(b), WHT); }); done(l); }
    if (O.has('hit')) { const l = L.hit, bb = new THREE.Box3(); l.n = 0; for (const t of targets) { if (t.userData.world) continue; bb.setFromObject(t); if (isFinite(bb.min.x)) box(l, bb.min, bb.max, t.userData.hit > 0 ? WHT : RED); } done(l); }
    if (O.has('path')) { const q = trail[trail.length - 1]; if (!D.paused && (!q || q[0].distanceTo(mp) > 0.12)) { trail.push([mp.clone(), new THREE.Color().setHSL(0.62 * (1 - Math.min(1, Math.hypot(S.vel.x, S.vel.z) / 11)), 1, 0.55)]); if (trail.length > 1200) trail.shift(); }
      const l = L.path; l.n = 0; for (let i = 1; i < trail.length; i++) if (trail[i][0].distanceTo(trail[i - 1][0]) < 3) seg(l, _a.copy(trail[i - 1][0]).setY(trail[i - 1][0].y + 0.05), _b.copy(trail[i][0]).setY(trail[i][0].y + 0.05), trail[i - 1][1], trail[i][1]); done(l); }
    if (O.has('light') && !light) { light = new THREE.CameraHelper(X.sun.shadow.camera); ov.add(light); } if (light) { light.visible = O.has('light'); if (light.visible) light.update(); }
    if (O.has('eye') && !eyeH) { eyeH = new THREE.Group(); D.eyeC = new THREE.PerspectiveCamera(55, 1, 0.1, 6); eyeH.h = new THREE.CameraHelper(D.eyeC); ov.add(eyeH.h); } if (eyeH) { eyeH.h.visible = O.has('eye') && !!D.cam; if (eyeH.h.visible) { const c = D.eyeC; c.position.copy(camera.position); c.quaternion.copy(camera.quaternion); c.fov = camera.fov; c.aspect = camera.aspect; c.updateProjectionMatrix(); c.updateMatrixWorld(); eyeH.h.update(); } }
    if (O.has('grid') && !gridH) { gridH = new THREE.GridHelper(40, 40, 0xffd27a, 0x7fe3ff); gridH.material.transparent = true; gridH.material.opacity = 0.5; ov.add(gridH); } if (gridH) { gridH.visible = O.has('grid'); gridH.position.set(Math.round(mp.x), mp.y + 0.04, Math.round(mp.z)); }
    { const l = L.mark; l.n = 0; for (const p of marks) seg(l, p, _b.copy(p).setY(p.y + 0.3), YEL); if (marks.length > 1) seg(l, marks[0], marks[1], WHT, YEL); done(l); } }

  // ---- drawing (called by the game instead of renderer.render while the tools are on)
  const BLK = new THREE.Color(0x05070a);
  D.draw = () => { const c = D.cam || camera, bg = scene.background; if (D.cam && c.aspect !== camera.aspect) { c.aspect = camera.aspect; c.updateProjectionMatrix(); }
    const alt = D.view !== 'lit'; if (alt) { swap(scene); if (D.view !== 'clay') scene.background = BLK; } try { renderer.render(scene, c); } finally { unswap(); scene.background = bg; }
    overlays(); renderer.autoClear = false; renderer.render(ov, c); renderer.autoClear = true; if (D.shot && !(S.fp && X.fp())) snap(); };
  D.drawFP = () => { const fp = X.fp(); if (D.view !== 'lit') swap(fp.vmScene); try { fp.render(); } finally { unswap(); }
    if (D.ov.has('skel')) { boneLines(fpSk, fp.vmScene); renderer.autoClear = false; renderer.render(fpS, fp.vmCam); renderer.autoClear = true; } if (D.shot) snap(); };
  function snap() { D.shot = false; renderer.domElement.toBlob((b) => { const a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = 'machino-range-' + (S.gun || 'view') + '-' + D.view + '.png'; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 5000); }, 'image/png'); }

  // ---- time, free camera, readout
  const held = {}, cv = new THREE.Vector3(); let cy = 0, cp = 0, cs = 4, step1 = false, t0 = performance.now(), ft = new Float32Array(240).fill(16.7), fi = 0, semi = 0;
  D.time = (dt) => { if (D.cam) fly(dt); if (D.paused && !step1) return -1; if (step1) { step1 = false; return 1 / 60; } return Math.min(dt, 0.05) * D.speed; };
  function fly(dt) { const v = cv.set(0, 0, 0), f = (held.KeyW ? 1 : 0) - (held.KeyS ? 1 : 0), r = (held.KeyD ? 1 : 0) - (held.KeyA ? 1 : 0), u = (held.KeyE || held.Space ? 1 : 0) - (held.KeyQ || held.KeyC ? 1 : 0), k = cs * (held.ShiftLeft ? 4 : 1) * Math.min(dt, 0.05);
    const F = new THREE.Vector3(Math.sin(cy) * Math.cos(cp), Math.sin(cp), Math.cos(cy) * Math.cos(cp)); v.addScaledVector(F, f).addScaledVector(new THREE.Vector3(-Math.cos(cy), 0, Math.sin(cy)), r); v.y += u; D.cam.position.addScaledVector(v, k); D.cam.lookAt(_a.copy(D.cam.position).add(F)); }
  function freecam(on) { if (on === !!D.cam) return; if (on) { D.cam = new THREE.PerspectiveCamera(60, camera.aspect, 0.03, camera.far); D.cam.position.copy(camera.position); const d = camera.getWorldDirection(new THREE.Vector3()); cy = Math.atan2(d.x, d.z); cp = Math.asin(Math.max(-1, Math.min(1, d.y))); D.wasFP = S.fp; if (S.fp) { S.fp = false; const fp = X.fp(); if (fp) fp.hide(); } S.ads = false; for (const k in X.keys) X.keys[k] = false; }
    else { D.cam = null; for (const k in held) held[k] = false; if (D.wasFP) S.fp = true; } const x = document.getElementById('x'); if (x) x.style.visibility = on || D.clean ? 'hidden' : ''; ui(); }
  let gunKey = '', gunInfo = '';
  function gunStat() { const g = S.gun; if (!g) return ''; const k = g + X.ready(g); if (k === gunKey) return gunInfo; gunKey = k; const c = GUNS[g], cl = X.cls(g), dm = DMG[cl] || DMG.ar; let tr = 0, me = 0; const mt = new Set(), tx = new Set(), rt = X.root(g);
    if (rt) rt.traverse((o) => { if (!o.isMesh) return; me++; const G = o.geometry; tr += (G.index ? G.index.count : G.attributes.position.count) / 3; for (const m of [].concat(o.material)) { mt.add(m); for (const q of ['map', 'normalMap', 'roughnessMap', 'metalnessMap', 'aoMap', 'emissiveMap']) if (m[q] && m[q].image) tx.add(m[q]); } });
    const px = [...tx].map((t) => t.image.width).sort((a, b) => b - a); gunInfo = `${c.label}\nid ${g} · ${TIER[g] || 'no tier set'} · ${cl}\n${Math.round(tr).toLocaleString('en-US')} triangles · ${me} meshes · ${mt.size} materials\n${tx.size} textures${px.length ? ', largest ' + px[0] + ' px' : ''}\ndamage ${X.dmg(g, 0, false)} · head ×${dm[1]} · falloff ${dm[2]}-${dm[3]} m\nmag ${c.mag} · ${c.auto ? 'auto' : 'semi'} · shot gap ${c.rate || c.auto || '-'} s`; return gunInfo; }
  D.tick = (ms) => { const now = performance.now(), d = now - t0; t0 = now; ft[fi++ % 240] = d; if (D.ammo && S.gun) S.ammo[S.gun] = GUNS[S.gun].mag;
    if (D.auto && S.gun && !D.paused) { if (GUNS[S.gun].auto) S.trigger = true; else if (now - semi > 700 && !S.busy) { semi = now; X.fire(); } }
    const I = renderer.info.render, calls = I.calls, tris = I.triangles; renderer.info.reset(); D.last = { calls, tris, ms }; D.n++;
    if (!D.stats || D.clean) { read.style.display = 'none'; return; } read.style.display = 'block'; if (D.n % 6) return;
    const s = [...ft].sort((a, b) => a - b), avg = s.reduce((a, b) => a + b, 0) / 240; gx.fillStyle = '#0006'; gx.clearRect(0, 0, 240, 46); gx.fillRect(0, 0, 240, 46); for (let i = 0; i < 240; i++) { const v = ft[(fi + i) % 240], h = Math.min(46, v * 0.9); gx.fillStyle = v < 18 ? '#40ff80' : v < 34 ? '#ffd040' : '#ff5040'; gx.fillRect(i, 46 - h, 1, h); } gx.fillStyle = '#fff5'; gx.fillRect(0, 46 - 15, 240, 1);
    const M = renderer.info.memory, p = X.man().position, hp = performance.memory, sp = Math.hypot(S.vel.x, S.vel.z);
    txt.textContent = `${(1000 / avg).toFixed(0)} fps  avg ${avg.toFixed(1)} ms  worst 1% ${s[237].toFixed(1)} ms\ngame + draw submit ${ms.toFixed(1)} ms\ndraw calls ${calls}  triangles ${(tris / 1000).toFixed(0)}k\ngeometries ${M.geometries}  textures ${M.textures}  shaders ${renderer.info.programs.length}${hp ? `\nJS memory ${(hp.usedJSHeapSize / 1048576).toFixed(0)} MB` : ''}\nrender scale ${renderer.getPixelRatio().toFixed(2)}  quality ${X.qual()}\n\npos ${p.x.toFixed(1)}, ${p.y.toFixed(1)}, ${p.z.toFixed(1)}  speed ${sp.toFixed(1)} m/s\nstate ${S.dead ? 'down' : S.fly ? 'fly' : S.climbing ? 'climb' : S.mantle ? 'mantle' : S.airborne ? 'air' : S.move === 'slide' ? 'slide' : S.crouch ? 'crouch' : S.sprint ? 'sprint' : sp > 0.3 ? 'walk' : 'idle'}${S.ads ? ' + aim' : ''}${S.busy ? ' + busy' : ''}  view ${D.cam ? 'free camera' : S.fp ? 'first person' : 'third person'}`
      + (D.speed !== 1 || D.paused ? `\ntime ${D.paused ? 'PAUSED' : D.speed + '×'}` : '') + (D.ov.has('col') ? `\ncollision boxes near ${D.nCol || 0}` : '') + (aim ? `\naim ${aim.d.toFixed(1)} m  ${aim.world ? 'city' : 'target'}, ${aim.surf}  normal ${aim.n.toArray().map((v) => v.toFixed(1)).join(' ')}` : '') + (marks.length > 1 ? `\nmeasured ${marks[0].distanceTo(marks[1]).toFixed(2)} m` : '') + '\n\n' + gunStat(); };

  // ---- actions
  const msg = (t) => X.toast(t), num = (v) => +v.toFixed(2);
  function mark() { const h = aimHit(); if (!h) return msg('Nothing under the crosshair'); if (marks.length > 1) marks = []; marks.push(h.p); msg(marks.length > 1 ? marks[0].distanceTo(marks[1]).toFixed(2) + ' m' : 'First point set: aim at the second'); }
  function go(x, y, z) { const m = X.man(); m.position.set(x, y, z); S.vel.set(0, 0, 0); S.vy = 0; S.mantle = null; }
  function teleport() { const h = aimHit(); if (!h) return msg('Nothing under the crosshair'); const p = h.p.addScaledVector(h.n, 0.6); go(p.x, h.n.y > 0.5 ? h.p.y - 0.55 : X.ground(p.x, p.z, p.y), p.z); }
  const link = () => { const p = X.man().position, q = new URLSearchParams({ debug: '1', gun: S.gun || 'rifle', view: D.view, show: [...D.ov].join('.'), at: [p.x, p.y, p.z, S.yaw, S.pitch].map(num).join('_') }); return location.origin + location.pathname + '?' + q + (S.fp ? '&fp' : ''); };
  const copy = (t, ok) => { const f = () => { const a = document.createElement('textarea'); a.value = t; el.append(a); a.select(); const r = document.execCommand('copy'); a.remove(); msg(r ? ok : 'Could not copy'); }; navigator.clipboard && navigator.clipboard.writeText ? navigator.clipboard.writeText(t).then(() => msg(ok), f) : f(); };
  const report = () => JSON.stringify({ build: X.build, view: D.view, overlays: [...D.ov], gun: S.gun, class: S.gun && X.cls(S.gun), quality: X.qual(), renderScale: num(renderer.getPixelRatio()), size: [innerWidth, innerHeight], fps: num(1000 / (ft.reduce((a, b) => a + b, 0) / 240)), drawCalls: D.last && D.last.calls, triangles: D.last && D.last.tris, geometries: renderer.info.memory.geometries, textures: renderer.info.memory.textures, pos: X.man().position.toArray().map(num), yaw: num(S.yaw), pitch: num(S.pitch), firstPerson: S.fp, link: link() }, null, 1);
  const fog0 = () => (D.fog = D.fog || scene.fog);
  const ACT = { pause: () => { D.paused = !D.paused; }, step: () => { D.paused = true; step1 = true; }, free: () => freecam(!D.cam), mark, tele: teleport, home: () => { go(0, 0, 0); S.yaw = 0; S.pitch = 0; }, insp: () => { freecam(false); D.paused = false; toggle(false); X.inspector(); },
    png: () => { D.shot = true; }, link: () => copy(link(), 'Link copied'), rep: () => copy(report(), 'Debug report copied'), clear: () => { shotsLog.length = trail.length = 0; marks = []; }, person: () => { if (!D.cam) { S.fp = !S.fp; if (!S.fp && X.fp()) X.fp().hide(); } }, reload: X.reload, fire: X.fire, clean, off };
  function clean() { D.clean = !D.clean; for (const e of [X.hud, document.getElementById('x')]) if (e) e.style.visibility = D.clean || (e.id === 'x' && D.cam) ? 'hidden' : ''; tag.style.visibility = D.clean ? 'hidden' : ''; if (D.clean) { toggle(false); msg('Screen text hidden: press U to bring it back'); } }
  function build() { built = true; const b = (a, t, h = '') => `<button data-a="${a}" title="${h}">${t}</button>`;
    el.innerHTML = `<b style="font-size:14px;color:#ffd27a">DEVELOPER TOOLS</b> <span class=k>F2 or \` to hide</span><div class=k>Click the game to play with these on. Nothing here is saved.</div>
<h4>RENDER VIEW</h4>${Object.entries(VIEW).map(([k, v]) => `<button data-v="${k}" title="${v[1]}">${v[0]}</button>`).join('')}<div class=k id=dv></div>
<h4>SHOW IN WORLD</h4>${Object.entries(OV).map(([k, v]) => `<label title="${v[1]}"><input type=checkbox data-o="${k}"> ${v[0]} <span class=k>${v[1]}</span></label>`).join('')}${b('clear', 'Clear lines')}
<h4>CAMERA AND TIME</h4>${b('free', 'Free camera (N)', 'WASD fly, E / Q up and down, Shift faster, wheel changes speed')}${b('person', 'First / third person')}${b('pause', 'Pause (P)')}${b('step', 'Next frame (O)')}<div>Speed ${[1, 0.5, 0.25, 0.1].map((s) => `<button data-s="${s}">${s}×</button>`).join('')}</div>
<h4>WEAPON</h4><input type=text id=dg placeholder="Search ${ORDER.length} guns by name, id or tier" aria-label="Search guns"><select id=dl size=6 style="width:100%" aria-label="Guns"></select>${b('fire', 'Fire')}${b('reload', 'Reload')}<label><input type=checkbox data-c=ammo> Unlimited ammo</label><label><input type=checkbox data-c=auto> Keep firing <span class=k>to watch effects from the free camera</span></label>
<h4>WORLD</h4>${b('home', 'Back to start')}${b('tele', 'Go where I aim')}${b('mark', 'Measure (L)', 'Aim and press twice: distance between the two points')}<label><input type=checkbox data-c=shadow checked> Live shadows</label><label><input type=checkbox data-c=fog checked> Distance fog</label><label>Exposure <input type=range id=dx min=0.3 max=2.5 step=0.05 value=1></label>
<label>Render scale <input type=range id=dr min=0.3 max=2 step=0.1 value=1> <span id=drt>auto</span></label>
<h4>SHARE</h4>${b('png', 'Save picture')}${b('link', 'Copy link to this view')}${b('rep', 'Copy debug report')}${b('insp', 'Animation inspector')}${b('clean', 'Hide all text (U)')}<label><input type=checkbox data-c=stats checked> Performance readout</label><div style="margin-top:8px">${b('off', 'Turn everything off')}</div>`;
    el.onclick = (e) => { const t = e.target.closest('button'); if (!t) return; const d = t.dataset; if (d.a) ACT[d.a](); if (d.v) setView(d.v); if (d.s) D.speed = +d.s; t.blur(); ui(); };
    el.onchange = (e) => { const d = e.target.dataset, on = e.target.checked; if (d.o) on ? D.ov.add(d.o) : D.ov.delete(d.o); if (d.c === 'shadow') X.sun.castShadow = on; else if (d.c === 'fog') { fog0(); scene.fog = on ? D.fog : null; } else if (d.c) { D[d.c] = on; if (d.c === 'auto' && !on) S.trigger = false; } if (d.o || d.c) e.target.blur(); };
    $('#dx').oninput = (e) => { renderer.toneMappingExposure = +e.target.value; }; $('#dr').oninput = (e) => { D.scaled = true; X.DYN.skip = Infinity; renderer.setPixelRatio(+e.target.value); $('#drt').textContent = (+e.target.value).toFixed(1); };
    const list = () => { const q = $('#dg').value.trim().toLowerCase(); $('#dl').replaceChildren(...ORDER.filter((g) => !q || (g + ' ' + GUNS[g].label + ' ' + (TIER[g] || 'no tier set')).toLowerCase().includes(q)).map((g) => { const o = document.createElement('option'); o.value = g; o.textContent = GUNS[g].label.split(' — ')[0] + '  (' + (TIER[g] || 'no tier set') + ')'; o.selected = g === S.gun; return o; })); };
    $('#dg').oninput = list; $('#dl').onchange = (e) => X.equip(e.target.value); $('#dg').onkeydown = (e) => { if (e.key === 'Enter' && $('#dl').options.length) { $('#dl').selectedIndex = 0; X.equip($('#dl').value); } }; list();
    for (const t of ['keydown', 'keyup', 'wheel', 'mousedown']) el.addEventListener(t, (e) => { if (e.code !== 'Backquote' && e.code !== 'F2') e.stopPropagation(); }); }
  function ui() { if (!built) return; $$('[data-v]').forEach((b) => b.classList.toggle('a', b.dataset.v === D.view)); $$('[data-s]').forEach((b) => b.classList.toggle('a', +b.dataset.s === D.speed)); $('#dv').textContent = VIEW[D.view][1]; $('[data-a=free]').classList.toggle('a', !!D.cam); $('[data-a=pause]').classList.toggle('a', D.paused); $$('[data-o]').forEach((i) => { i.checked = D.ov.has(i.dataset.o); }); }
  function toggle(show) { if (show) { if (!X.man() || X.inspecting()) return; if (!built) build(); D.on = armed = true; renderer.info.autoReset = false; if (D.clean) clean(); if (document.pointerLockElement) document.exitPointerLock(); } el.style.display = show ? 'block' : 'none'; tag.style.display = show || document.pointerLockElement ? 'none' : ''; ui(); }
  function off() { freecam(false); setView('lit'); D.ov.clear(); D.paused = false; D.speed = 1; D.ammo = false; if (D.auto) S.trigger = false; D.auto = false; D.stats = true; if (D.clean) clean(); X.sun.castShadow = true; if (D.fog) scene.fog = D.fog; renderer.toneMappingExposure = 1; if (D.scaled) { D.scaled = false; X.DYN.skip = 0; renderer.setPixelRatio(X.HQ ? Math.min(devicePixelRatio, 2) : 1); } ACT.clear(); D.on = armed = false; renderer.info.autoReset = true; read.style.display = 'none'; built = false; toggle(false); }
  tag.onclick = () => { tag.blur(); toggle(true); }; document.addEventListener('pointerlockchange', () => { tag.style.display = document.pointerLockElement || el.style.display === 'block' ? 'none' : ''; });
  const QUICK = { KeyN: 'free', KeyP: 'pause', KeyO: 'step', KeyL: 'mark', KeyU: 'clean' }, inBox = (e) => e.target instanceof Node && el.contains(e.target);
  addEventListener('keydown', (e) => { if (e.code === 'Backquote' || e.code === 'F2') { e.preventDefault(); e.stopImmediatePropagation(); if (!e.repeat) toggle(el.style.display !== 'block'); return; }
    if (!D.on || inBox(e) || X.inspecting() || e.ctrlKey || e.metaKey) return; if (armed && QUICK[e.code]) { e.stopImmediatePropagation(); if (!e.repeat) { ACT[QUICK[e.code]](); ui(); } return; }
    if (D.cam) { held[e.code] = true; if (e.code !== 'KeyR' && !/^Digit|^Minus/.test(e.code)) { e.stopImmediatePropagation(); if (e.code === 'Space') e.preventDefault(); } } }, true);
  addEventListener('keyup', (e) => { held[e.code] = false; }, true); addEventListener('blur', () => { for (const k in held) held[k] = false; });
  addEventListener('mousemove', (e) => { if (D.cam && document.pointerLockElement === renderer.domElement) { e.stopImmediatePropagation(); cy -= e.movementX * 0.0022; cp = Math.max(-1.55, Math.min(1.55, cp - e.movementY * 0.0022)); } }, true);
  addEventListener('wheel', (e) => { if (D.cam && !inBox(e)) { e.stopImmediatePropagation(); cs = Math.max(0.3, Math.min(60, cs * (e.deltaY > 0 ? 0.8 : 1.25))); msg('Camera speed ' + cs.toFixed(1) + ' m/s'); } }, true);
  D.start = () => { const q = new URLSearchParams(location.search); if (!q.has('debug')) return; toggle(true); const v = q.get('view'), g = q.get('gun'), at = (q.get('at') || '').split('_').map(Number); if (v && Object.hasOwn(VIEW, v)) setView(v); for (const k of (q.get('show') || '').split('.')) if (Object.hasOwn(OV, k)) D.ov.add(k);
    if (g && Object.hasOwn(GUNS, g)) setTimeout(() => X.equip(g), 400); if (at.length === 5 && at.every(Number.isFinite)) { go(at[0], at[1], at[2]); S.yaw = at[3]; S.pitch = Math.max(-0.6, Math.min(0.6, at[4])); } ui(); };
  Object.assign(D, { toggle, setView, freecam, off, ACT, report, link, orbit: (x, y, z, a, b) => { D.cam.position.set(x, y, z); cy = a; cp = b; } }); return D;
}
