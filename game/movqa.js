// movement QA: window.__mq(name) drives keys on a fixed 60 Hz clock and returns sampled curves
(() => { const S = __S, K = (c, d) => dispatchEvent(new KeyboardEvent(d ? 'keydown' : 'keyup', { code: c, bubbles: true }));
  const ALL = ['KeyW', 'KeyA', 'KeyS', 'KeyD', 'Space', 'ShiftLeft', 'KeyC'];
  const home = () => { for (const k of ALL) K(k, 0); __man.position.set(...(window.__mqHome || [0, 0, 0])); S.vel.set(0, 0, 0); S.vy = 0; S.airborne = false; S.move = 'normal'; S.crouch = false; S.fly = null; S.slideBoostT = -99; S.jumpLandT = -99; S.flyUsed = false; S.yaw = window.__mqYaw || 0; S.pitch = 0; };
  window.__mqHomeNow = home; window.__mqK = K;
  // ev: [[t, key, down]...], T total, every: sample step; cb(t) optional per-frame
  window.__mq = async (ev, T, every = 6, cb) => { window.__pause = true; home(); for (let i = 0; i < 30; i++) __step(1 / 60); const out = []; let k = 0, peak = 0, vmax = 0, air = 0, y0 = __man.position.y, p0 = __man.position.clone(), q = 0;
    for (let i = 0; i * (1 / 60) < T; i++) { const t = i / 60; while (k < ev.length && ev[k][0] <= t + 1e-6) { K(ev[k][1], ev[k][2]); k++; } const a0 = S.vel.x, a1 = S.vel.z; __step(1 / 60); if (i % 20 === 0) await null; if (cb) cb(t, i);
      const h = Math.hypot(S.vel.x, S.vel.z); peak = Math.max(peak, __man.position.y - y0); vmax = Math.max(vmax, h); if (S.airborne) air += 1 / 60;
      if (i % every === 0) out.push([+t.toFixed(2), +(__man.position.y - y0).toFixed(2), +S.vy.toFixed(1), +h.toFixed(1), S.fly ? (S.fly.out ? 'g' : 'f') : S.airborne ? 'a' : S.move[0]]); }
    for (const c of ALL) K(c, 0); return { peak: +peak.toFixed(2), vmax: +vmax.toFixed(2), air: +air.toFixed(2), dist: +Math.hypot(__man.position.x - p0.x, __man.position.z - p0.z).toFixed(1), s: out.map((r) => r.join(' ')).join(' | ') }; };
  return 1; })();
// contact sheet: window.__ms(events, times[], {fp, cam, cols}) -> canvas #sh over the page
window.__ms = async (ev, times, o = {}) => { const S = __S, src = document.getElementById('c'), cols = o.cols || 4, w = o.w || 480, h = Math.round(w * src.height / src.width); let sh = document.getElementById('sh');
  if (!sh || !o.add) { if (sh) sh.remove(); sh = document.createElement('canvas'); sh.id = 'sh'; sh.style.cssText = 'position:fixed;left:0;top:0;z-index:99;width:100vw'; document.body.appendChild(sh); sh.width = w * cols; sh.height = h * (o.rows || Math.ceil(times.length / cols)); sh.n = 0; }
  S.fp = o.fp !== false; window.__cam = null; const g = sh.getContext('2d'); let k = 0; const ov = document.getElementById('flyfx');
  await __mq(ev, times.at(-1) + 0.05, 99, (t) => { if (o.ads) S.ads = true; if (k < times.length && t >= times[k] - 1e-6) { if (o.cam) { window.__cam = [o.cam[0], o.cam[1], o.cam[2], 0, __man.position.y + 0.9, 0]; __step(1e-4); window.__cam = null; }
    const x = (sh.n % cols) * w, y = Math.floor(sh.n / cols) * h; g.drawImage(src, x, y, w, h); if (ov && S.fp && +ov.style.opacity > 0) { g.globalAlpha = +ov.style.opacity; g.drawImage(ov, x, y, w, h); g.globalAlpha = 1; } g.fillStyle = '#fff'; g.font = '15px sans-serif'; g.fillText((o.tag || '') + ' ' + t.toFixed(2) + 's', x + 8, y + 18); sh.n++; k++; } }); S.ads = false; return sh.n; };
window.__boot = async () => { window.__errs = []; addEventListener('error', (e) => __errs.push(e.message)); for (let i = 0; i < 900 && !(__S.gun && !__S.busy); i++) { window.__pause = true; __step(1 / 60); await null; if (i % 30 === 0) await new Promise((r) => { const c = new MessageChannel(); c.port1.onmessage = r; c.port2.postMessage(0); }); } window.__mqHome = [0, 0, 12]; };
window.__W = [[0, 'KeyW', 1], [0, 'ShiftLeft', 1]]; window.__FLY = [...__W, [.8, 'Space', 1], [.9, 'Space', 0], [1.1, 'Space', 1], [3.6, 'Space', 0]];
