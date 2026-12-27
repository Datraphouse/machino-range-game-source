window.__gait = async () => { const S = __S, T = __fp.THREE, out = {}; const yl = () => new Promise((r) => { const c = new MessageChannel(); c.port1.onmessage = r; c.port2.postMessage(0); });
  const eq = async (g) => { const p = __lazy.ensureGun(g); if (p) await p; let a = 0; const t0 = performance.now(); while ((S.gun !== g || S.busy) && performance.now() - t0 < 7000) { if (!S.busy && S.gun !== g && !S.loadWant && performance.now() - a > 400) { a = performance.now(); __equip(g); } __step(1 / 30); await yl(); } return S.gun === g; };
  const feet = []; __man.traverse((o) => { if (o.isBone && /ToeBase$/.test(o.name)) feet.push(o); });
  for (const g of ['rifle', 'pistol']) { const o = out[g] = { eq: await eq(g) }; S.fp = false;
    for (const [n, ks, back, ads] of [['F', ['KeyW']], ['B', ['KeyS'], 1], ['L', ['KeyA']], ['R', ['KeyD']], ['sprF', ['KeyW', 'ShiftLeft']], ['sprB', ['KeyS', 'ShiftLeft'], 1], ['crouch', ['KeyW', 'KeyC']], ['adsF', ['KeyW'], 0, 1], ['adsB', ['KeyS'], 1, 1]]) {
      __mqYaw = back ? Math.PI : 0; let last = null, sp = []; const dr = [];
      await __mq(ks.map((k) => [0, k, 1]), 1.3, 99, (t) => { if (ads) S.ads = true; if (t < 0.7) return; sp.push(Math.hypot(S.vel.x, S.vel.z)); const q = feet.map((f) => f.getWorldPosition(new T.Vector3()));
        if (last) { const i = q[0].y < q[1].y ? 0 : 1; dr.push(Math.hypot(q[i].x - last[i].x, q[i].z - last[i].z) * 60); } last = q; });
      S.ads = false; dr.sort((a, b) => a - b); o[n] = [Math.min(...sp).toFixed(2), Math.max(...sp).toFixed(2), 'slip ' + dr[dr.length >> 1].toFixed(2)].join(' '); } }
  __mqYaw = 0; return out; };
