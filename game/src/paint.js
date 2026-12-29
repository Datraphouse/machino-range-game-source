// Machino colours. Three zones are found from the painted textures themselves (so the weave, dirt and scratches stay): the leather jacket and gloves,
// the striped cloth, and the yellow / blue accents. Works on the original model's four pictures and on the light copy's joined picture.
import * as THREE from 'three';
export const SWATCH = [['ORIGINAL', null], ['CRIMSON', 0xa01a1c], ['EMBER', 0xc8501a], ['GOLD', 0xc89a22], ['MOSS', 0x5c7a2c], ['PINE', 0x1f6a48], ['TEAL', 0x1f8a8c], ['SKY', 0x3f86c8], ['COBALT', 0x23419c], ['VIOLET', 0x66369c], ['ROSE', 0xb8407c], ['BONE', 0xcfc6ae], ['STEEL', 0x7e8a96], ['COAL', 0x26282c]];
export const OG = [0, 0, 0]; const lum = (c) => c.r * 0.2126 + c.g * 0.7152 + c.b * 0.0722;
export const clean = (p) => (Array.isArray(p) && p.length === 3 ? p.map((v) => (SWATCH[v | 0] ? v | 0 : 0)) : OG.slice());
export const anyPaint = (r) => { const n = () => 1 + ((r() * (SWATCH.length - 1)) | 0); const j = n(); let c = n(), a = n(); while (c === j) c = n(); while (a === j || a === c) a = n(); return r() < 0.12 ? [0, c, a] : [j, c, a]; };
export function savedPaint() { try { return clean(JSON.parse(localStorage.getItem('mr_paint') || 'null')); } catch (e) { return OG.slice(); } }
export const uni = (p) => { const u = { uPj: { value: new THREE.Vector4() }, uPc: { value: new THREE.Vector4() }, uPa: { value: new THREE.Vector4() } }; setUni(u, p); return u; };
export function setUni(u, p) { [u.uPj, u.uPc, u.uPa].forEach((q, i) => { const h = SWATCH[p[i]] && SWATCH[p[i]][1]; if (h == null) { q.value.set(1, 1, 1, 0); return; } const c = new THREE.Color(h); q.value.set(c.r, c.g, c.b, 1); }); }
// zone: 0 head, 1 body and arms (jacket), 2 legs, 3 joined picture (jacket = its upper right and lower left quarters)
export function paint(m, u, zone) { const prev = m.onBeforeCompile; m.onBeforeCompile = (s, r) => { if (prev) prev.call(m, s, r); Object.assign(s.uniforms, u, { uPz: { value: zone } }); s.fragmentShader = 'uniform vec4 uPj, uPc, uPa; uniform float uPz;\n' + s.fragmentShader.replace('#include <map_fragment>', `#include <map_fragment>
  { vec3 c0 = diffuseColor.rgb / max(diffuse, vec3(1e-3)), s0 = pow(clamp(c0, 0., 1.), vec3(.4545)); float mx = max(s0.r, max(s0.g, s0.b)), mn = min(s0.r, min(s0.g, s0.b)), dl = max(mx - mn, 1e-4), sa = dl / max(mx, 1e-3), L = dot(c0, vec3(.2126, .7152, .0722)), h = (s0.g - s0.b) / dl; float isR = step(mx, s0.r + 1e-4);
    float red = isR * smoothstep(.40, .28, h) * smoothstep(.34, .46, sa), yel = isR * smoothstep(.55, .68, h) * smoothstep(.42, .55, sa) * smoothstep(.2, .32, mx), blu = step(mx, s0.b + 1e-4) * smoothstep(.40, .55, sa) * smoothstep(.12, .25, mx);
    vec2 q = fract(vMapUv); float jz = uPz > 2.5 ? step(.5, abs(step(.5, q.x) - step(.5, q.y))) : step(.5, 1. - abs(uPz - 1.)); float jk = jz * (1. - red) * (1. - yel) * smoothstep(.50, .40, mx) * smoothstep(.03, .08, sa);
    vec3 o = c0; o = mix(o, uPj.rgb * clamp(L / .036, .12, 2.2) * .30, jk * uPj.a * .86); o = mix(o, uPc.rgb * clamp(L / .045, .1, 2.4) * .8, red * uPc.a); o = mix(o, uPa.rgb * clamp(L / .20, .1, 1.8), max(yel, blu) * uPa.a); diffuseColor.rgb = o * diffuse; }`); }; m.needsUpdate = true; return m; }
