// Unpacks the compact gun models the cloud copy ships (cloud/mq.py writes them) back into a normal float GLB. Any other file passes straight through.
export function unpackGLB(ab) {
  const B = new Uint8Array(ab); if (!(B[0] === 77 && B[1] === 81 && B[2] === 49 && B[3] === 0)) return ab;
  const dv = new DataView(ab), hl = dv.getUint32(4, true), H = JSON.parse(new TextDecoder().decode(B.subarray(8, 8 + hl))), J = H.j, A = J.accessors; let o = 8 + hl, sz = 0;
  const NC = { SCALAR: 1, VEC2: 2, VEC3: 3 }, W = (a) => (a.componentType === 5123 ? 2 : 4);
  J.bufferViews = A.map((a, i) => { const n = a.count * NC[a.type] * W(a), v = { buffer: 0, byteOffset: sz, byteLength: n }; a.bufferView = i; sz += n + 3 & ~3; return v; }); J.buffers = [{ byteLength: sz }];
  const js = new TextEncoder().encode(JSON.stringify(J)), jl = js.length + 3 & ~3, out = new ArrayBuffer(28 + jl + sz), D = new DataView(out), U = new Uint8Array(out), base = 28 + jl;
  D.setUint32(0, 0x46546C67, true); D.setUint32(4, 2, true); D.setUint32(8, out.byteLength, true); D.setUint32(12, jl, true); D.setUint32(16, 0x4E4F534A, true); U.fill(32, 20, 20 + jl); U.set(js, 20); D.setUint32(20 + jl, sz, true); D.setUint32(24 + jl, 0x004E4942, true);
  A.forEach((a, i) => { const m = H.m[i], n = a.count, at = base + J.bufferViews[i].byteOffset;
    if (m[0] === 0) { const x = a.componentType === 5123 ? new Uint16Array(out, at, n) : new Uint32Array(out, at, n), w = m[1]; let hw = 0;
      for (let k = 0; k < n; k++) { let u = B[o + k] | B[o + n + k] << 8; if (w === 4) u = (u | B[o + 2 * n + k] << 16 | B[o + 3 * n + k] << 24) >>> 0; const t = hw - ((u >>> 1) ^ -(u & 1)); x[k] = t; if (t >= hw) hw = t + 1; }
      o += w * n; return; }
    const F = new Float32Array(out, at, n * NC[a.type]), c = NC[a.type], nq = m[0] === 2 ? 2 : c;
    for (let j = 0; j < nq; j++) { let q = 0; const lo = m[0] === 1 ? m[1][j] : -1, st = m[0] === 1 ? m[2][j] : 2 / 4095;
      for (let k = 0; k < n; k++) { const u = B[o + k] | B[o + n + k] << 8; q = q + ((u >>> 1) ^ -(u & 1)) & 65535; F[k * c + j] = q * st + lo; } o += 2 * n; }
    if (m[0] === 2) for (let k = 0; k < n * 3; k += 3) { let x = F[k], y = F[k + 1]; const z = 1 - Math.abs(x) - Math.abs(y), t = Math.max(-z, 0); x += x >= 0 ? -t : t; y += y >= 0 ? -t : t; const l = Math.hypot(x, y, z) || 1; F[k] = x / l; F[k + 1] = y / l; F[k + 2] = z / l; } });
  return out;
}
