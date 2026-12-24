// footage recorder for the trailer: drives the game on a fixed clock and posts frames to the local recorder
(() => { const S = __S, U = 'http://localhost:8799', K = (c, d) => document.body.dispatchEvent(new KeyboardEvent(d ? 'keydown' : 'keyup', { code: c, bubbles: true })); window.VK = K;
  const W = 1920, H = 1080, cv = new OffscreenCanvas(W, H), g = cv.getContext('2d', { alpha: false }), src = () => document.getElementById('c');
  const tick = () => new Promise((r) => { const c = new MessageChannel(); c.port1.onmessage = r; c.port2.postMessage(0); });
  // sound: the game's own audio graph rendered in an offline context that advances with the video frames
  let AX = null, at = 0, fin; const adv = async (d) => { if (!AX) return; at += d; const p = AX.suspend(at); AX.resume(); await p; };
  window.vaudio = async (sec) => { const Real = window.AudioContext, ax = new OfflineAudioContext(2, sec * 44100, 44100); window.AudioContext = function () { return ax; }; document.getElementById('c').dispatchEvent(new MouseEvent('mousedown', { button: 0, bubbles: true })); window.AudioContext = Real; if (document.pointerLockElement) document.exitPointerLock();
    window.vmus = __music.toggle(); const p = ax.suspend(0.05); fin = ax.startRendering(); await p; at = 0.05; AX = ax; };
  window.vaudioEnd = async (name) => { const a = AX; AX = null; if (!a) return; const end = at; a.resume(); const b = await fin, n = Math.ceil((end + 1) * 44100), o = new Int16Array(n * 2), L = b.getChannelData(0), Rr = b.getChannelData(1); let pk = 0; for (let i = 0; i < n; i++) { pk = Math.max(pk, Math.abs(L[i])); o[i * 2] = Math.max(-1, Math.min(1, L[i] * 0.7)) * 32767; o[i * 2 + 1] = Math.max(-1, Math.min(1, Rr[i] * 0.7)) * 32767; } await fetch(U + '/au/' + name, { method: 'POST', body: o.buffer }); return pk; };
  window.vstep = async (n) => { for (let i = 0; i < n; i++) { __step(1 / 60); await null; if (i % 10 === 9) await tick(); } };
  const ALL = ['KeyW', 'KeyA', 'KeyS', 'KeyD', 'Space', 'ShiftLeft', 'KeyC'];
  window.vhome = (p = [0, 0, 12], yaw = 0, pitch = 0) => { for (const k of ALL) K(k, 0); __man.position.set(...p); S.vel.set(0, 0, 0); S.vy = 0; S.airborne = false; S.move = 'normal'; S.crouch = false; S.ck = 0; S.fly = null; S.mantle = null; S.slideBoostT = -99; S.jumpLandT = -99; S.flyUsed = false; S.yaw = yaw; S.pitch = pitch; S.trigger = false; S.ads = false; window.__cam = null; };
  window.vgun = async (id) => { const p = __lazy.ensureGun(id); if (p) await p; for (let k = 0; k < 8 && (S.gun !== id || S.busy); k++) { __equip(id); await vstep(50); } S.ammo[id] = 99; };
  // o: fp, gun, pre (frames to settle), home [p,yaw,pitch], ev [[t, fn]], per(t) each frame, ads
  window.vcap = async (clip, T, o = {}) => { window.__pause = true; vhome(...(o.home || [])); S.fp = o.fp !== false; if (!S.fp && __fp.hide) __fp.hide(); if (o.gun) await vgun(o.gun); vhome(...(o.home || [])); if (o.init) await o.init(); const ev = (o.ev || []).slice().sort((a, b) => a[0] - b[0]); let k = 0, log = []; window.vlog = (n) => log.push([+(vt).toFixed(3), n]); let vt = 0;
    if (o.per) o.per(0); await vstep(o.pre ?? 30); await adv(o.quiet ?? 1.2); const a0 = at; const ch = []; const enc = new VideoEncoder({ output: (c) => { const b = new Uint8Array(c.byteLength); c.copyTo(b); ch.push(b); }, error: (e) => { window.verr.push(clip + ' enc ' + e.message); } }); enc.configure({ codec: 'avc1.640033', width: W, height: H, bitrate: 28e6, framerate: 30, hardwareAcceleration: 'prefer-hardware', avc: { format: 'annexb' }, latencyMode: 'quality' });
    for (let i = 0; i < T * 30; i++) { for (let s = 0; s < 2; s++) { vt = (i * 2 + s) / 60; while (k < ev.length && ev[k][0] <= vt + 1e-6) { ev[k][1](); k++; } if (o.per) o.per(vt); if (o.ads) S.ads = o.ads === true ? true : o.ads(vt); __step((o.slow || 1) / 60); if (s === 0) await null; }
      await adv(1 / 30);
      const c = src(), a = c.width / c.height, b = W / H, sw = a > b ? c.height * b : c.width, sh = a > b ? c.height : c.width / b; g.drawImage(c, (c.width - sw) / 2, (c.height - sh) / 2, sw, sh, 0, 0, W, H);
      const ov = document.getElementById('flyfx'); if (ov && S.fp && +ov.style.opacity > 0 && !window.__cam) { g.globalAlpha = +ov.style.opacity; g.drawImage(ov, 0, 0, W, H); g.globalAlpha = 1; }
      const x = document.getElementById('x'); if (x && x.width && !window.__cam && !o.nox) g.drawImage(x, 0, 0, W, H);
      const vf = new VideoFrame(cv, { timestamp: Math.round(i * 1e6 / 30) }); enc.encode(vf, { keyFrame: i % 60 === 0 }); vf.close(); while (enc.encodeQueueSize > 4) await tick(); }
    await enc.flush(); enc.close(); await fetch(U + '/f/' + clip, { method: 'POST', body: new Blob(ch) }); await fetch(U + '/ev/' + clip, { method: 'POST', body: JSON.stringify({ a0, T, log }) }); vhome(); window.__cam = null; (window.vdone ??= []).push(clip); return clip; };
  window.vrun = async (list) => { window.verr = []; window.vdone = []; window.vbusy = 1; for (const [c, T, o] of list) { try { await vcap(c, T, o); } catch (e) { verr.push(c + ': ' + e.message); } } window.vbusy = 0; };
  window.vfire = () => { __fire(); vlog('fire:' + S.gun); };
})();
