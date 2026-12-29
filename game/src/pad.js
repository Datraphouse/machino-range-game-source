// Controllers. Buttons, sticks and vibration come from the browser's Gamepad API (Xbox, PlayStation, Switch, generic pads). Gyro is not in that API, so PlayStation and
// Switch pads are also read raw over WebHID (Chrome / Edge, one click to allow). Report layouts follow the Linux hid-playstation / hid-nintendo drivers.
// Raw PlayStation pads also deliver their own buttons and take their own rumble, because Bluetooth pads stop talking to the Gamepad API once motion is switched on.
const clamp = (v, a, b) => (v < a ? a : v > b ? b : v), DEG = Math.PI / 180;
export const DEF = { look: 5, vert: 0.7, ads: 0.75, invert: false, dead: 0.1, assist: true, swap: false, vib: 1, gyro: 'aim', gsens: 3, ginv: false };
const B = { A: 0, B: 1, X: 2, Y: 3, LB: 4, RB: 5, LT: 6, RT: 7, BACK: 8, START: 9, L3: 10, R3: 11, UP: 12, DOWN: 13, LEFT: 14, RIGHT: 15, HOME: 16, TOUCH: 17 };
export const LABEL = {
  xbox: ['A', 'B', 'X', 'Y', 'LB', 'RB', 'LT', 'RT', 'View', 'Menu', 'L3', 'R3'],
  ps: ['✕', '○', '□', '△', 'L1', 'R1', 'L2', 'R2', 'Create / Share', 'Options', 'L3', 'R3'],
  switch: ['B', 'A', 'Y', 'X', 'L', 'R', 'ZL', 'ZR', '−', '+', 'L stick', 'R stick'] };
const SONY = 0x054c, NIN = 0x057e, DS4 = [0x05c4, 0x09cc, 0x0ba0], DS5 = [0x0ce6, 0x0df2], SWP = [0x2009, 0x2006, 0x2007];
export function kindOf(id) { return /054c|dualshock|dualsense|playstation|sony/i.test(id) ? 'ps' : /057e|nintendo|joy-?con|pro controller/i.test(id) ? 'switch' : 'xbox'; }
// radial dead zone with a response curve: small tilts stay fine, full tilt is full speed
export function stick(x, y, dz, exp = 1) { const m = Math.hypot(x, y); if (m <= dz) return [0, 0, 0]; const k = Math.pow(Math.min(1, (m - dz) / (0.96 - dz)), exp); return [x / m * k, y / m * k, k]; }
const CRC = (() => { const t = new Uint32Array(256); for (let i = 0; i < 256; i++) { let c = i; for (let k = 0; k < 8; k++) c = c & 1 ? (c >>> 1) ^ 0xedb88320 : c >>> 1; t[i] = c >>> 0; } return t; })();
export function crc32(...parts) { let c = 0xffffffff; for (const p of parts) for (const b of p) c = CRC[(c ^ b) & 255] ^ (c >>> 8); return (c ^ 0xffffffff) >>> 0; }
const HAT = [[1, 0, 0, 0], [1, 0, 0, 1], [0, 0, 0, 1], [0, 1, 0, 1], [0, 1, 0, 0], [0, 1, 1, 0], [0, 0, 1, 0], [1, 0, 1, 0]];   // up, down, left, right
const ax8 = (v) => (Math.abs(v - 128) < 3 ? 0 : clamp((v - 127.5) / 127.5, -1, 1));

// ---- raw reports -> { ax:[4], bt:[18], gyro:[pitch up, yaw left, roll] deg/s, acc:[x, y up, z] g }
export function parseSony(ds5, id, d) { const u = (i) => d.getUint8(i), s = (i) => d.getInt16(i, true); let o, bt = false;
  if (id === 0x01 && d.byteLength >= 40) o = 0; else if (ds5 && id === 0x31) { o = 1; bt = true; } else if (!ds5 && id >= 0x11 && id <= 0x19) { o = 2; bt = true; } else return null;
  const b = o + (ds5 ? 7 : 4), b0 = u(b), b1 = u(b + 1), b2 = u(b + 2), h = HAT[b0 & 15] || [0, 0, 0, 0], t = o + (ds5 ? 4 : 7), g = o + (ds5 ? 15 : 12);
  return { bt, ax: [ax8(u(o)), ax8(u(o + 1)), ax8(u(o + 2)), ax8(u(o + 3))], b: [b0 >> 5 & 1, b0 >> 6 & 1, b0 >> 4 & 1, b0 >> 7 & 1, b1 & 1, b1 >> 1 & 1, u(t) / 255, u(t + 1) / 255, b1 >> 4 & 1, b1 >> 5 & 1, b1 >> 6 & 1, b1 >> 7 & 1, ...h, b2 & 1, b2 >> 1 & 1],
    gyro: [s(g), s(g + 2), s(g + 4)], acc: [s(g + 6) / 8192, s(g + 8) / 8192, s(g + 10) / 8192] }; }
export function parseSwitch(pid, id, d) { if (id !== 0x30 || d.byteLength < 48) return null; const u = (i) => d.getUint8(i), g = [0, 0, 0], a = [0, 0, 0], r = pid === 0x2007 ? -1 : 1;
  for (let k = 0; k < 3; k++) for (let j = 0; j < 3; j++) { a[j] += d.getInt16(12 + k * 12 + j * 2, true) / 3; g[j] += d.getInt16(18 + k * 12 + j * 2, true) / 3; }   // three samples, 5 ms apart
  const R = u(2), M = u(3), L = u(4), st = (o) => [u(o) | (u(o + 1) & 15) << 8, u(o + 1) >> 4 | u(o + 2) << 4].map((v) => clamp((v - 2048) / 1500, -1, 1)), l = st(5), q = st(8);
  return { ax: [l[0], -l[1], q[0], -q[1]], b: [R >> 2 & 1, R >> 3 & 1, R & 1, R >> 1 & 1, L >> 6 & 1, R >> 6 & 1, L >> 7 & 1, R >> 7 & 1, M & 1, M >> 1 & 1, M >> 3 & 1, M >> 2 & 1, L >> 1 & 1, L & 1, L >> 3 & 1, L >> 2 & 1, M >> 4 & 1, 0],
    gyro: [-g[1] * r, g[2] * r, -g[0]], acc: [-a[1] * r / 4096, a[2] * r / 4096, -a[0] / 4096] }; }
export function sonyCal(ds5, usb, d) {           // factory calibration -> deg/s per count for pitch, yaw, roll (WebHID keeps the report id in byte 0)
  const s = (i) => d.getInt16(i, true), v = s(19) + s(21), bias = [s(1), s(3), s(5)], pr = ds5 || usb ? [[7, 9], [11, 13], [15, 17]] : [[7, 13], [9, 15], [11, 17]];
  return pr.map(([p, m], i) => { const k = v / (Math.abs(s(p) - bias[i]) + Math.abs(s(m) - bias[i])); return k > 0.03 && k < 0.13 ? k : 1 / 16.4; }); }
export function sonyRumble(ds5, bt, strong, weak, seq = 0) { const S = Math.round(clamp(strong, 0, 1) * 255), K = Math.round(clamp(weak, 0, 1) * 255);
  if (!bt) { const r = new Uint8Array(ds5 ? 47 : 31); if (ds5) { r[0] = 3; r[2] = K; r[3] = S; } else { r[0] = 1; r[3] = K; r[4] = S; } return [ds5 ? 2 : 5, r]; }
  const r = new Uint8Array(77), id = ds5 ? 0x31 : 0x11; if (ds5) { r[0] = (seq & 15) << 4; r[1] = 0x10; r[2] = 3; r[4] = K; r[5] = S; } else { r[0] = 0xc0; r[2] = 1; r[5] = K; r[6] = S; }
  const c = crc32([0xa2, id], r.subarray(0, 73)); r[73] = c & 255; r[74] = c >>> 8 & 255; r[75] = c >>> 16 & 255; r[76] = c >>> 24; return [id, r]; }

// ---- motion: bias (drift) learned whenever the pad lies still, gravity tracked so that turning works however the pad is held ("player space")
export class Motion { constructor() { this.bias = [0, 0, 0]; this.up = null; this.win = []; this.yaw = this.pitch = 0; this.force = 0; this.n = 0; }
  add(g, a, dt) { const raw = g.slice(); this.n++; const W = this.win; W.push([...raw, ...a, dt]); let T = 0; for (const w of W) T += w[6]; while (T - W[0][6] > 0.7 && W.length > 8) T -= W.shift()[6];
    if (T > 0.6 && this.n % 8 === 0) { let still = true; const m = [0, 0, 0]; for (let i = 0; i < 6; i++) { let lo = 1e9, hi = -1e9; for (const w of W) { lo = Math.min(lo, w[i]); hi = Math.max(hi, w[i]); if (i < 3) m[i] += w[i] / W.length; } if (hi - lo > (i < 3 ? 1.6 : 0.04)) still = false; }
      const off = Math.hypot(...m.map((v, i) => v - this.bias[i]));      // a steady slow aim also looks still: after the first reading only small corrections count, unless the player asked to calibrate
      if (still && off < (this.force > 0 ? 15 : this.ok ? 0.8 : 4)) { for (let i = 0; i < 3; i++) this.bias[i] += (m[i] - this.bias[i]) * (this.force > 0 || !this.ok ? 1 : 0.35); this.force = 0; this.ok = true; } }
    const w = raw.map((v, i) => v - this.bias[i]), al = Math.hypot(...a) || 1; let u = this.up; if (!u) u = this.up = a.map((v) => v / al);
    const r = w.map((v) => v * DEG * dt); let n = [u[0] - (r[1] * u[2] - r[2] * u[1]), u[1] - (r[2] * u[0] - r[0] * u[2]), u[2] - (r[0] * u[1] - r[1] * u[0])];   // gravity stays put in the world while the pad turns
    const k = al > 0.7 && al < 1.3 ? Math.min(1, dt * 2) : 0; n = n.map((v, i) => v + (a[i] / al - v) * k); const nl = Math.hypot(...n) || 1; this.up = n.map((v) => v / nl);
    const wy = w[1] * this.up[1] + w[2] * this.up[2], yaw = Math.sign(wy) * Math.min(Math.abs(wy) * 1.41, Math.hypot(w[1], w[2])), mag = Math.hypot(yaw, w[0]), t = mag < 2.5 ? mag / 2.5 : 1;   // hand tremor below 2.5 deg/s is squeezed, not lagged
    this.yaw += yaw * t * dt; this.pitch += w[0] * t * dt; }
  take() { const r = [this.yaw, this.pitch]; this.yaw = this.pitch = 0; return r; } }

export function createPad(X) {
  let C = { ...DEF }; try { C = { ...DEF, ...JSON.parse(localStorage.getItem('mr_pad') || '{}') }; } catch (e) {} const save = () => { try { localStorage.setItem('mr_pad', JSON.stringify(C)); } catch (e) {} };
  const P = { C, f: 0, r: 0, mag: 0, on: false, name: 'xbox', idx: -1, hid: null, menu: false, connected: false }, prev = new Float32Array(18), S = X.S; let run = false, ramp = 0, gp = null, last = {}, fireOn = false, adsOn = false;
  // ---- vibration: pulses are mixed into one envelope and sent in short overlapping slices, so rapid fire, blasts and landings stack instead of cutting each other off
  const Q = []; let sentAt = 0, live = false, seq = 0; P.log = null;
  P.pulse = (strong, weak, ms, trig = 0) => { if (!P.on || !C.vib) return; Q.push({ s: strong, w: weak, r: trig, t: performance.now(), d: ms }); if (Q.length > 24) Q.shift(); };
  function out(s, w, r) { if (P.log) P.log.push([+performance.now().toFixed(0), +s.toFixed(2), +w.toFixed(2), +r.toFixed(2)]); const h = P.hid; if (h && h.sony) { if (h.bt == null) return; const [id, b] = sonyRumble(h.ds5, h.bt, s, w, seq++); h.dev.sendReport(id, b).catch(() => {}); return; }
    if (!gp) return; const a = gp.vibrationActuator, fx = a && a.effects; try {
      if (a && a.playEffect) { const zero = !s && !w && !r; if (zero && a.reset) { a.reset().catch(() => {}); return; } const o = { startDelay: 0, duration: zero ? 1 : 130, strongMagnitude: s, weakMagnitude: w }; const tr = r > 0 && (fx ? fx.includes('trigger-rumble') : a.canPlayEffectType && a.canPlayEffectType('trigger-rumble'));
        const p = tr ? a.playEffect('trigger-rumble', { ...o, leftTrigger: 0, rightTrigger: r }) : a.playEffect('dual-rumble', o); if (p && p.catch) p.catch(() => {}); }
      else { const H = gp.hapticActuators && gp.hapticActuators[0]; if (H && H.pulse) { const p = H.pulse(Math.max(s, w * 0.6), s || w ? 130 : 1); if (p && p.catch) p.catch(() => {}); } } } catch (e) {} }
  function haptics(now) { let s = 0, w = 0, r = 0; for (let i = Q.length - 1; i >= 0; i--) { const q = Q[i], u = (now - q.t) / q.d; if (u >= 1) { if (q.sent) { Q.splice(i, 1); continue; } } const k = q.sent ? Math.pow(Math.max(0, 1 - u), 0.7) : 1; s = Math.max(s, q.s * k); w = Math.max(w, q.w * k); r = Math.max(r, q.r * k); }
    if (now - sentAt < 45) return; const any = s > 0.02 || w > 0.02 || r > 0.02; if (!any && !live) return; for (const q of Q) q.sent = true; sentAt = now; live = any; const v = C.vib; out(any ? clamp(s * v, 0, 1) : 0, any ? clamp(w * v, 0, 1) : 0, any ? clamp(r * v, 0, 1) : 0); }
  const SHOT = { ar: [0.35, 0.5, 80], carbine: [0.35, 0.45, 80], pulse: [0.32, 0.5, 75], battle: [0.6, 0.6, 110], smg: [0.2, 0.45, 60], lmg: [0.5, 0.55, 90], marksman: [0.75, 0.7, 150], sniper: [1, 0.9, 260], pump: [1, 0.85, 230], hcannon: [0.9, 0.8, 180], sidearm: [0.35, 0.5, 90], launcher: [1, 0.8, 280], fusion: [0.8, 0.9, 260] };
  P.shot = (cls, flame) => { const v = flame ? [0.3, 0.35, 110] : SHOT[cls] || SHOT.ar; P.pulse(v[0], v[1], v[2], Math.min(1, v[0] + 0.2)); };
  P.boom = (k) => P.pulse(clamp(0.25 + 0.75 * k, 0, 1), clamp(0.7 * k, 0, 1), 260 + 380 * clamp(k, 0, 1.3));
  const TICK = { dry: [0, 0.35, 40], magin: [0.3, 0.6, 70], magout: [0.1, 0.4, 50], rack: [0.35, 0.55, 80], pump: [0.35, 0.55, 90], cell: [0.1, 0.4, 45], shell: [0.1, 0.45, 50], ratchet: [0.15, 0.45, 60], drop: [0.8, 0.6, 260] };
  P.tick = (k) => { const v = TICK[k]; if (v) P.pulse(...v); };
  P.land = (fell) => { if (fell > 3) P.pulse(clamp(fell / 13, 0.15, 1), clamp(fell / 20, 0.1, 0.6), 110 + 14 * fell); };

  // ---- raw pads
  const H = { list: [] }; P.hidOK = () => { if (!navigator.hid) return false; const p = document.permissionsPolicy || document.featurePolicy; try { return !p || !p.allowsFeature || !p.features || !p.features().includes('hid') || p.allowsFeature('hid'); } catch (e) { return true; } };
  async function attach(dev) { const sony = dev.vendorId === SONY && (DS4.includes(dev.productId) || DS5.includes(dev.productId)), nin = dev.vendorId === NIN && SWP.includes(dev.productId); if (!sony && !nin || H.list.some((h) => h.dev === dev)) return null;
    if (!(dev.collections || []).some((c) => (c.usage === 5 || c.usage === 4) && c.usagePage === 1) && dev.collections && dev.collections.length) return null; if (!dev.opened) await dev.open();
    const h = { dev, sony, nin, ds5: DS5.includes(dev.productId), bt: null, scale: [1 / 16.4, 1 / 16.4, 1 / 16.4], m: new Motion(), t: 0, st: null, n: 0 }; H.list.push(h);
    dev.addEventListener('inputreport', (e) => { const q = sony ? parseSony(h.ds5, e.reportId, e.data) : parseSwitch(dev.productId, e.reportId, e.data); if (!q) return; const t = e.timeStamp || performance.now(), dt = h.t ? clamp((t - h.t) / 1000, 0, 0.05) : 0; h.t = t; h.n++; h.st = q; if (sony) h.bt = q.bt;
      h.m.add(sony ? q.gyro.map((v, i) => v * h.scale[i]) : q.gyro.map((v) => v * 0.0702), q.acc, dt); });
    try { if (sony) { const id = h.ds5 ? 0x05 : dev.productId === 0x0ba0 ? 0x02 : 0x02, read = async (r) => { const d = await dev.receiveFeatureReport(r); return new DataView(d.buffer, d.byteOffset, d.byteLength); };   // asking for calibration also switches Bluetooth pads to full motion reports
        let usb = true, d = null; if (h.ds5) d = await read(id); else { try { const b = await read(0x05); if (b.byteLength >= 41) { d = b; usb = false; } } catch (e) {} if (!d) d = await read(0x02); } if (d && d.byteLength >= 35) h.scale = sonyCal(h.ds5, usb, d); }
      else { let c = 0; const sub = async (...a) => { await dev.sendReport(0x01, new Uint8Array([c++ & 15, 0, 1, 0x40, 0x40, 0, 1, 0x40, 0x40, ...a, ...new Array(Math.max(0, 48 - 9 - a.length)).fill(0)])); await new Promise((r) => setTimeout(r, 60)); };
        for (const u of [2, 4]) { try { const b = new Uint8Array(63); b[0] = u; await dev.sendReport(0x80, b); await new Promise((r) => setTimeout(r, 60)); } catch (e) {} }      // cable only; Bluetooth pads have no such report
        await sub(0x40, 1); await sub(0x03, 0x30); await sub(0x48, 1); h.redo = () => sub(0x40, 1).then(() => sub(0x03, 0x30)).catch(() => {}); } } catch (e) { console.warn('controller motion setup', e); }
    pick(); X.toast('Gyro ready: ' + (h.ds5 ? 'DualSense' : sony ? 'DualShock 4' : 'Switch controller')); paint(); return h; }
  function pick() { P.hid = H.list.find((h) => h.sony) || H.list.find((h) => h.dev.productId !== 0x2006) || H.list[0] || null; }
  P.attach = attach; P.drop = (d) => { H.list = H.list.filter((h) => h.dev !== d); pick(); paint(); };
  P.connect = async () => { if (!P.hidOK()) { X.toast(navigator.hid ? 'Gyro is blocked inside this page. Open the game in its own tab.' : 'Gyro needs Chrome or Edge on a computer'); return; }
    try { const L = await navigator.hid.requestDevice({ filters: [...DS4, ...DS5].map((p) => ({ vendorId: SONY, productId: p })).concat(SWP.map((p) => ({ vendorId: NIN, productId: p }))) }); if (!L.length) return; let ok = 0; for (const d of L) if (await attach(d) || H.list.some((h) => h.dev === d)) ok++; if (!ok) X.toast('That controller has no gyro the game can read'); } catch (e) { X.toast('Could not open the controller: ' + e.message); } paint(); };
  P.calibrate = () => { const h = P.hid; if (!h) return X.toast('Connect the gyro first'); h.m.force = 1; h.m.win.length = 0; X.toast('Put the controller down and keep it still for a second'); };
  if (P.hidOK()) { navigator.hid.getDevices().then((L) => { for (const d of L) attach(d).catch(() => {}); }).catch(() => {}); navigator.hid.addEventListener('connect', (e) => attach(e.device).catch(() => {})); navigator.hid.addEventListener('disconnect', (e) => P.drop(e.device)); }
  addEventListener('gamepadconnected', (e) => { X.toast('Controller connected'); paint(); }); addEventListener('gamepaddisconnected', (e) => { if (e.gamepad.index === P.idx) { P.idx = -1; release(); } paint(); });
  addEventListener('blur', () => release()); for (const t of ['keydown', 'mousedown']) addEventListener(t, (e) => { if (e.isTrusted && P.on) { P.on = false; release(); X.hud(); } }, true);

  // ---- one snapshot per frame from whichever pad was touched last
  function norm(g) { const b = g.buttons, v = (i) => (b[i] ? b[i].value || +b[i].pressed : 0), a = g.axes; if (g.mapping === 'standard' || kindOf(g.id) !== 'ps') return { ax: [a[0] || 0, a[1] || 0, a[2] || 0, a[3] || 0], b: Array.from({ length: 18 }, (_, i) => v(i)) };
    const h = a.length > 9 ? Math.round((a[9] + 1) * 3.5) : 8, H4 = HAT[h] || [0, 0, 0, 0];      // Sony pads without a browser mapping (Firefox): raw order
    return { ax: [a[0], a[1], a[2], a[5] || 0], b: [v(1), v(2), v(0), v(3), v(4), v(5), v(6), v(7), v(8), v(9), v(10), v(11), ...(a.length > 9 ? H4 : [v(14), v(15), v(16), v(17)]), v(12), v(13)] }; }
  const busy = (q) => q.b.some((v) => v > 0.4) || q.ax.some((v) => Math.abs(v) > 0.45);
  function snap() { let L = []; try { L = [...(navigator.getGamepads ? navigator.getGamepads() : [])].filter((g) => g && g.connected && g.buttons.length >= 6); } catch (e) {}
    const h = P.hid, raw = h && h.st && performance.now() - h.t < 1500 && (h.sony || !L.some((g) => kindOf(g.id) === 'switch')); if (raw && h.sony) L = L.filter((g) => kindOf(g.id) !== 'ps'); P.connected = L.length > 0 || !!raw; let best = null;
    for (const g of L) { const q = norm(g); q.g = g; q.name = kindOf(g.id); q.idx = g.index; if (busy(q) && g.index !== P.idx) { best = q; break; } if (g.index === P.idx) best = q; } if (raw) { const q = { ...h.st, name: h.sony ? 'ps' : 'switch', idx: 99, g: null }; if (!best || busy(q) || P.idx === 99 && !busy(best)) best = q; } if (!best && L[0]) { best = norm(L[0]); best.g = L[0]; best.name = kindOf(L[0].id); best.idx = L[0].index; } return best; }
  function release() { P.f = P.r = P.mag = 0; run = false; ramp = 0; const k = X.keys; if (prev[B.A] > 0.5) k.Space = false; if (prev[B.B] > 0.5) k.KeyC = false; k.ShiftLeft = k.ShiftLeft && !P.sprinting; P.sprinting = false; if (fireOn) S.trigger = false; if (adsOn) X.setAds(false); fireOn = adsOn = false; prev.fill(0); if (P.hid) P.hid.m.take(); }
  P.release = release;

  P.poll = (dt) => { const now = performance.now(), q = document.hasFocus() || P.test ? snap() : null; if (!q) { if (P.f || P.r || fireOn || adsOn) release(); haptics(now); return; }
    gp = q.g; if (busy(q) && (!P.on || P.idx !== q.idx || P.name !== q.name)) { P.on = true; P.idx = q.idx; P.name = q.name; X.audio(); X.hud(); paint(); } if (!P.on) { prev.set(q.b); if (P.hid) P.hid.m.take(); return; }
    const b = q.b.slice(); if (C.swap) { [b[4], b[6]] = [b[6], b[4]]; [b[5], b[7]] = [b[7], b[5]]; } const hit = (i) => b[i] > 0.5 && prev[i] <= 0.5, up = (i) => b[i] <= 0.5 && prev[i] > 0.5, held = (i) => b[i] > 0.5, k = X.keys;
    if (hit(B.START)) { if (X.start && !P.menu) X.start(); else toggle(!P.menu); } if (P.menu) { menuInput(hit, q); if (P.hid) P.hid.m.take(); prev.set(b); haptics(now); return; } if (X.blocked()) { release(); prev.set(b); haptics(now); return; }
    // move: legs use the eight authored directions, travel follows the stick exactly, half tilt walks
    const [mx, my, mm] = stick(q.ax[0], q.ax[1], C.dead), was = P.mag; if (mm > 0) { const a = Math.round(Math.atan2(mx, -my) / (Math.PI / 4)); P.f = [1, 1, 0, -1, -1, -1, 0, 1][(a + 8) % 8]; P.r = [0, 1, 1, 1, 0, -1, -1, -1][(a + 8) % 8]; P.vx = mx / mm; P.vy = -my / mm; P.mag = mm; if (was < 0.3 && mm > 0.6) X.lurch(); if (P.mag <= 0.3) P.mag = Math.max(P.mag, 0.2); } else { P.f = P.r = P.mag = 0; }
    if (hit(B.L3)) run = !run; if (run && (-my < 0.45 || adsOn)) run = false; if (run !== !!P.sprinting) { P.sprinting = run; k.ShiftLeft = run; }
    // buttons
    if (S.dead) { if (hit(B.X) || hit(B.A)) X.die(); prev.set(b); haptics(now); return; }
    if (hit(B.A)) { k.Space = true; X.jump(); } if (up(B.A)) k.Space = false; if (hit(B.B)) { k.KeyC = true; X.crouch(); } if (up(B.B)) k.KeyC = false;
    if (!(X.own && X.own(hit, B))) { if (hit(B.X)) X.reload(); if (hit(B.Y)) X.inspect(); if (hit(B.R3)) X.melee(); if (hit(B.LB)) X.gun(-1); if (hit(B.RB)) X.gun(1); if (hit(B.BACK)) X.hero();
    if (S.ads) { if (hit(B.UP)) X.zoom(1); if (hit(B.DOWN)) X.zoom(-1); } if (hit(B.LEFT)) X.gun(-10); if (hit(B.RIGHT)) X.gun(10); }
    const lt = b[B.LT] > (adsOn ? 0.2 : 0.35), rt = b[B.RT] > (fireOn ? 0.2 : 0.35); if (lt && !adsOn) { run = false; P.sprinting = false; k.ShiftLeft = false; X.unsprint(); } if (lt && !S.ads) X.setAds(true); if (!lt && adsOn) X.setAds(false); adsOn = lt; if (rt && !fireOn) { S.trigger = true; X.fire(); } if (!rt && fireOn) S.trigger = false; fireOn = rt;
    // look: stick (deg/s) + gyro (degrees turned)
    const [lx, ly, lm] = stick(q.ax[2], q.ax[3], C.dead, 1.8); ramp = lm > 0.92 ? Math.min(1, ramp + dt / 0.35) : 0; const zk = X.lookK(), as = S.ads ? C.ads : 1, slow = C.assist && lm > 0 && X.over() ? 0.55 : 1, v = C.look * 42 * as * zk * slow * dt * DEG; let yaw = -lx * v * (1 + (S.ads ? 0.15 : 0.55) * ramp), pit = -ly * v * C.vert * (C.invert ? -1 : 1);
    if (P.hid) { const g = P.hid.m.take(), on = C.gyro === 'always' || C.gyro === 'aim' && S.ads; if (on && !held(B.TOUCH)) { yaw += g[0] * DEG * C.gsens * zk; pit += g[1] * DEG * C.gsens * zk * (C.ginv ? -1 : 1); } if (P.hid.redo && performance.now() - P.hid.t > 2500 && now - (P.hid.rt || 0) > 3000) { P.hid.rt = now; P.hid.redo(); } }
    if (yaw || pit) X.look(yaw, pit); prev.set(b); haptics(now); };

  // ---- settings panel (mouse or controller)
  let el = null, btn = null, sel = 0, rep = 0; const pct = (v) => Math.round(v * 100) + '%', on = (v) => (v ? 'On' : 'Off');
  const ROW = [['look', 'Look speed', 1, 12, 0.5, (v) => v.toFixed(1)], ['vert', 'Up / down speed', 0.3, 1.2, 0.05, pct], ['ads', 'Look speed while aiming', 0.3, 1.5, 0.05, pct], ['invert', 'Invert up / down', on], ['dead', 'Stick dead zone', 0.02, 0.3, 0.01, pct], ['assist', 'Slow down over targets', on], ['swap', 'Swap bumpers and triggers', on], ['vib', 'Vibration', 0, 1.5, 0.1, (v) => (v ? pct(v) : 'Off')],
    ['gyro', 'Gyro aiming', ['off', 'aim', 'always'], { off: 'Off', aim: 'While aiming', always: 'Always' }], ['gsens', 'Gyro speed', 0.5, 10, 0.5, (v) => v.toFixed(1) + 'x'], ['ginv', 'Invert gyro up / down', on]];
  const change = (i, d) => { const r = ROW[i], k = r[0]; if (typeof r[2] === 'function') C[k] = !C[k]; else if (Array.isArray(r[2])) C[k] = r[2][(r[2].indexOf(C[k]) + d + r[2].length) % r[2].length]; else C[k] = +clamp(C[k] + d * r[4], r[2], r[3]).toFixed(3); save(); if (k === 'vib') { Q.length = 0; P.pulse(0.7, 0.7, 220); } paint(); };
  const val = (r) => (typeof r[2] === 'function' ? r[2](C[r[0]]) : Array.isArray(r[2]) ? r[3][C[r[0]]] : r[5](C[r[0]]));
  P.help = () => { const L = LABEL[P.name], s = (i) => L[C.swap ? { 4: 6, 6: 4, 5: 7, 7: 5 }[i] ?? i : i]; return `Left stick move · Right stick look · ${s(7)} fire · ${s(6)} aim · ${L[2]} reload · ${L[0]} jump, again in the air: FLY (hold) · ${L[1]} crouch / slide, while flying: AIR DASH · jump at a wall while running along it: WALL RUN (${L[0]} jump off) · ${L[10]} sprint · ${s(4)} / ${s(5)} weapon · D-pad left / right: 10 weapons · D-pad up / down while aiming: zoom · ${L[3]} first / third person · ${L[11]} inspect · ${L[8]} character · ${L[9]} menu`; };
  function build() { el = document.createElement('div'); el.id = 'pad'; el.style.cssText = 'display:none;position:fixed;left:50%;top:50%;transform:translate(-50%,-50%);width:min(460px,calc(100% - 32px));max-height:calc(100% - 32px);overflow:auto;background:#0b0d10f2;border:1px solid #ffd27a55;border-radius:8px;padding:14px;box-sizing:border-box;z-index:12'; document.body.append(el);
    for (const t of ['mousedown', 'wheel', 'keydown', 'keyup']) el.addEventListener(t, (e) => { if (e.code === 'Escape') toggle(false); e.stopPropagation(); }); el.addEventListener('click', (e) => { const t = e.target.closest('[data-i],[data-a]'); if (!t) return; if (t.dataset.a) return ({ x: () => toggle(false), g: P.connect, c: P.calibrate, r: () => { Object.assign(C, DEF); save(); paint(); } })[t.dataset.a](); sel = +t.dataset.i; change(sel, +t.dataset.d); }); }
  function paint() { if (btn) btn.textContent = P.connected || P.on ? 'CONTROLLER: ' + { xbox: 'XBOX / PC', ps: 'PLAYSTATION', switch: 'SWITCH' }[P.name] : 'CONTROLLER'; if (!el || !P.menu) return; const bs = 'background:#22272e;color:#dfe6ea;border:1px solid #3a414a;border-radius:4px;padding:5px 10px;font:inherit;cursor:pointer', n = ROW.length, act = [['g', P.hid ? 'Gyro connected' : 'Connect gyro'], ['c', 'Calibrate gyro'], ['r', 'Reset settings'], ['x', 'Close']];
    el.innerHTML = `<b style="font-size:16px;color:#ffd27a">Controller</b><div style="opacity:.75;margin:4px 0 10px">${P.connected ? (P.on ? 'In use' : 'Connected, press any button') : 'Plug in or pair a controller, then press any button'}. ${P.hid ? 'Gyro is on.' : P.hidOK() ? 'Gyro works on PlayStation and Switch controllers: click Connect gyro and choose yours. Xbox controllers have no gyro.' : navigator.hid ? 'Gyro is blocked here. Open the game in its own tab.' : 'Gyro needs Chrome or Edge on a computer.'}</div>` +
      ROW.map((r, i) => `<div style="display:flex;align-items:center;gap:6px;padding:3px 6px;border-radius:4px;${sel === i ? 'background:#ffd27a22' : ''}"><span style="flex:1">${r[1]}</span><button style="${bs}" data-i="${i}" data-d="-1" aria-label="${r[1]} down">‹</button><span style="width:104px;text-align:center">${val(r)}</span><button style="${bs}" data-i="${i}" data-d="1" aria-label="${r[1]} up">›</button></div>`).join('') +
      `<div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:10px">${act.map(([a, t], i) => `<button data-a="${a}" style="${bs}${sel === n + i ? ';outline:2px solid #ffd27a' : ''}">${t}</button>`).join('')}</div><div style="opacity:.7;margin-top:10px">${P.help()}</div>`; const s = el.querySelectorAll('[data-i],[data-a]'); if (P.on && s.length) { const t = sel < n ? s[sel * 2] : s[n * 2 + sel - n]; if (t) t.scrollIntoView({ block: 'nearest' }); } }
  function toggle(show) { if (!el) build(); if (show) { release(); if (document.pointerLockElement) document.exitPointerLock(); } P.menu = show; el.style.display = show ? 'block' : 'none'; paint(); } P.toggle = toggle;
  function menuInput(hit, q) { const n = ROW.length + 4, t = performance.now(), y = q.ax[1], x = q.ax[0], st = Math.abs(y) > 0.6 || Math.abs(x) > 0.6; let dy = +hit(B.DOWN) - +hit(B.UP), dx = +hit(B.RIGHT) - +hit(B.LEFT); if (st && t > rep) { rep = t + 170; if (Math.abs(y) > Math.abs(x)) dy = Math.sign(y); else dx = Math.sign(x); } if (!st) rep = 0;
    if (hit(B.B)) return toggle(false); if (dy) { sel = (sel + dy + n) % n; paint(); } if (sel < ROW.length) { if (dx) change(sel, dx); else if (hit(B.A)) change(sel, 1); } else { if (dx) { sel = clamp(sel + dx, ROW.length, n - 1); paint(); } if (hit(B.A)) [() => (P.hid ? 0 : X.toast('Click Connect gyro with the mouse: the browser asks for a real click')), P.calibrate, () => { Object.assign(C, DEF); save(); paint(); }, () => toggle(false)][sel - ROW.length](); } }
  P.button = () => { btn = document.createElement('button'); btn.id = 'padbtn'; btn.style.cssText = 'position:fixed;left:16px;top:90px;background:#0009;color:#ffd27a;border:1px solid #ffd27a55;border-radius:6px;padding:7px 12px;font:inherit;cursor:pointer;z-index:4'; btn.onclick = (e) => { e.stopPropagation(); btn.blur(); toggle(!P.menu); }; document.body.append(btn); document.addEventListener('pointerlockchange', () => { btn.style.display = document.pointerLockElement ? 'none' : ''; }); paint(); };
  return P;
}
