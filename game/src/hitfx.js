// What a round does where it lands, drawn through the explosion particle batch (one draw call): hot flash, spark spray, dust jet + drifting cloud, energy splash.
// Everything grows gently with distance so a hit still reads across the street.
const rr = (a, b) => a + Math.random() * (b - a);
const M = { concrete: { sparks: 7, dust: 6, c: [0.46, 0.43, 0.39], a: 0.62, v: 1 }, wood: { sparks: 3, dust: 5, c: [0.42, 0.31, 0.19], a: 0.55, v: 0.85 }, metal: { sparks: 20, dust: 2, c: [0.26, 0.26, 0.27], a: 0.34, v: 0.7 } };
export function createHitFX(boom, low) {
  return function hit(p, n, surf, o = {}) {
    const S = M[surf] || M.concrete, d = o.dist || 10, far = Math.min(2.6, Math.max(1, d / 13)), k = (o.k || 1) * far, q = (low() || boom.n > 420 ? 0.5 : 1) * (o.q || 1), C = { x: p.x + n.x * 0.03, y: p.y + n.y * 0.03, z: p.z + n.z * 0.03 }, col = o.col;
    const c = col ? [((col >> 16) & 255) / 255, ((col >> 8) & 255) / 255, (col & 255) / 255].map((v) => 0.12 + v * v) : [1, 0.68, 0.34], en = o.energy, dir = (b) => { const x = n.x * b + rr(-1, 1), y = n.y * b + rr(-1, 1), z = n.z * b + rr(-1, 1), l = Math.hypot(x, y, z) || 1; return [x / l, y / l, z / l]; };
    boom.add({ ...C, kind: 1, s0: 0.2 * k, s1: 0.34 * k, gk: 50, life: 0.07, a: (surf === 'metal' ? 1.1 : 0.8) * (o.pel ? 0.55 : 1), r: c[0] * 3.4, g: c[1] * 3.4, b: c[2] * 3.4 });
    if (en && !o.pel) boom.add({ ...C, kind: 1, s0: 0.3 * k, s1: 0.55 * k, gk: 12, life: 0.16, a: 0.3, r: c[0] * 2, g: c[1] * 2, b: c[2] * 2 });
    for (let i = 0, e = Math.round((en ? Math.max(10, S.sparks) : S.sparks) * q); i < e; i++) { const D = dir(1.1), s = rr(3, 13) * Math.sqrt(k);
      boom.add({ ...C, kind: 2, vx: D[0] * s, vy: D[1] * s + 1, vz: D[2] * s, drag: rr(1.5, 3.5), grav: 9, s0: rr(0.007, 0.014) * far, s1: 0.004, gk: 1, life: rr(0.16, 0.55), heat: rr(0.9, 1.25), cool: en ? 0.2 : 1, r: en ? c[0] * 0.9 : 1, g: en ? c[1] * 2 : 1, b: en ? c[2] * 6 : 1, e0: 0 }); }
    for (let i = 0, e = Math.max(1, Math.round(S.dust * q)); i < e; i++) { const jet = i < e / 2, D = dir(jet ? 3.2 : 0.9), s = (jet ? rr(2.6, 5.2) : rr(0.5, 1.5)) * S.v * Math.sqrt(k), f = rr(0.82, 1.12);
      boom.add({ ...C, vx: D[0] * s, vy: D[1] * s + 0.25, vz: D[2] * s, drag: jet ? 5.5 : 3, buoy: 0.12, grav: jet ? 0.5 : 0, s0: 0.05 * k, s1: (jet ? rr(0.16, 0.3) : rr(0.26, 0.46)) * k, gk: jet ? 7 : 3.4, life: jet ? rr(0.35, 0.7) : rr(0.7, 1.5), r: S.c[0] * f, g: S.c[1] * f, b: S.c[2] * f, a: S.a, e0: 0.06, e1: 0.85, spin: rr(-1.2, 1.2) }); }
  };
}
