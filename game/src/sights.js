import { OPTK, scopeSkin, drawTube, drawWindow } from './scopes.js';
// ADS sight reticles (AAA approach): the reticle is drawn as a crisp screen-space overlay at the true aim point (screen centre =
// where the shot ray goes), i.e. "at infinity" / parallax-free like a real reflex sight, clipped to the optic's lens window when the
// gun has a lens mesh. Emissive core + soft bloom halo, slight lens tint and glint. Irons get nothing drawn (the front post is the sight).
// Scopes: full-screen scope picture with a soft tube edge, eye-relief scope shadow that slides with sway / ADS-in, chromatic rim,
// duplex reticle with mil-dots and an illuminated centre.
const STYLE = { rew: 'holo', rat: 'holo', vov: 'holo', stn: 'irons', sgf: 'holo', snp: 'holo', sht: 'holo', tgm: 'holo', pkh: 'own', ofb: 'holo', hpt: 'dot', pcm: 'own', mam: 'holo', thc: 'holo', jsm: 'holo', kbl: 'holo', wke: 'holo', prd: 'dot', pdw: 'own', ptb: 'dot', ptl: 'dot', otb: 'dot', nmg: 'irons', mmv: 'scope', mtd: 'irons', mgj: 'irons', lcf: 'dot', lhu: 'irons', lbs: 'irons', lkc: 'irons', lbt: 'irons', kgp: 'irons', jkg: 'irons', imc: 'holo', hgg: 'scope', gti: 'irons', gdn: 'irons', fou: 'irons', ftl: 'scope', ezm: 'irons', dkh: 'scope', ddo: 'irons', dgm: 'irons', nob: 'irons', fcb: 'irons', cnb: 'irons', brb: 'irons', bdl: 'irons', vgd: 'holo', crs: 'holo', bhn: 'holo', jir: 'holo', bmx: 'skull', hol: 'dot',   // reticle per gun (default 'dot' when the gun has an optic, 'irons' when it has none)
  cga: 'holo', reissue: 'holo', trusted: 'holo', peb: 'holo', pain: 'holo', irbk: 'plate', knm: 'holo', krk: 'holo', mgm: 'holo', sep: 'holo', pbl: 'holo', msd: 'holo', fwk: 'own', csw: 'own', hhr: 'holo', dmf: 'own', djd: 'own', aac: 'own', bct: 'own', xrr: 'holo', ltl: 'own', mgc: 'own', bdx: 'holo', fbe: 'holo', bnm: 'holo', fsk: 'holo', mxs: 'holo', rifle: 'dot', harrow: 'post', lch: 'irons', hmb: 'holo', tkd: 'holo', tim: 'holo', ped: 'dot', cpk: 'own', bps: 'holo', ae9: 'own', src: 'holo', shotgun: 'ring', charge: 'chevron', fam: 'chevron', revolver: 'dot', pistol: 'dot',
};
const SCOPE = { wkl: 'screen', ykz: 'mil', gsx: 'os' };   // scope picture per gun: 'scope' duplex (default), 'screen' digital range-finder, 'mil' heavy tactical tube
// Rocket-launcher screen sights (D2-style side-mounted range-finder units): one skin per launcher. shape: capsule | rect | hex | round |
// shield | oct | eye ; ret: reticle family ; frame/trim/glow colours ; brand = maker text on the housing ; hud = readout layout
export const RLS = {
  lch: { shape: 'rect', frame: '#a08a60', trim: '#2c2a24', glow: '#ffb040', ret: 'stadia', brand: 'TANWORKS M2', hud: 'analog', pod: 'top', extra: 'dial' },
  ryu: { shape: 'oct', frame: '#2e3a30', trim: '#141814', glow: '#60ff80', ret: 'kanji', brand: 'RYUJIN  竜神', hud: 'lcd', pod: 'side', extra: 'tassel' },
  wkl: { shape: 'rect', frame: '#3a4a2c', trim: '#121610', glow: '#50ff60', ret: 'brackets', brand: 'JF-RL60  HEAT', hud: 'lcd', pod: 'twin', extra: 'battery' },
  mse: { shape: 'oct', frame: '#234a99', trim: '#4a5056', glow: '#58e8ff', ret: 'wings', brand: 'AQUILA EAGLE-SEEK', hud: 'lock', pod: 'top', extra: 'antenna' },
  ops: { shape: 'round', frame: '#30343a', trim: '#0e1012', glow: '#40e0ff', ret: 'mil', brand: 'OPP-STOPPA 9X', hud: 'analog', pod: 'long', extra: 'dial' },
  pnk: { shape: 'hex', frame: '#c8b030', trim: '#2a2410', glow: '#a0ff30', ret: 'radiation', brand: 'NUKABOOM CORP', hud: 'geiger', pod: 'side', extra: 'canister' },
  ran: { shape: 'rect', frame: '#7a4a2a', trim: '#2a1a10', glow: '#ff8030', ret: 'scrap', brand: 'R.A.N. SCRAPWORX', hud: 'analog', pod: 'top', extra: 'wire' },
  ttr: { shape: 'capsule', frame: '#8acc30', trim: '#f07018', glow: '#3a90d8', ret: 'toy', brand: 'FIRST TIMER JR-02', hud: 'toy', pod: 'toy', extra: 'knob' },
  tok: { shape: 'eye', frame: '#4a2a8a', trim: '#c8a058', glow: '#b060ff', ret: 'crystal', brand: 'VOIDHAWK ARMORY IV', hud: 'lock', pod: 'crystal', extra: 'fins' },
  skm: { shape: 'capsule', frame: '#3a2a62', trim: '#c8c0e0', glow: '#30f4f0', ret: 'halo', brand: 'AETHERBORN SKYMASTER', hud: 'lock', pod: 'twin', extra: 'fins' },
  rk3: { shape: 'oct', frame: '#6a6890', trim: '#1a1830', glow: '#a050ff', ret: 'star', brand: 'CELESTIAL FORGE III', hud: 'lcd', pod: 'long', extra: 'antenna' },
  pru: { shape: 'shield', frame: '#34343a', trim: '#d9b094', glow: '#b060ff', ret: 'brackets', brand: 'VULCAN IV', hud: 'lock', pod: 'top', extra: 'battery' },
  bdl: { shape: 'eye', frame: '#4a5a2a', trim: '#2a2014', glow: '#ff7a20', ret: 'teeth', brand: 'BOOMDILE', hud: 'analog', pod: 'side', extra: 'teeth' },
  bab: { shape: 'capsule', frame: '#0a2284', trim: '#d8aa50', glow: '#ff9a30', ret: 'chevron', brand: 'BIG AZZ BUSTA!', hud: 'lock', pod: 'top', extra: 'knob' },
  fsk: { shape: 'shield', frame: '#d6d0c2', trim: '#b8934a', glow: '#ffa030', ret: 'halo', brand: 'SKYWARD AERIE MK-VII', hud: 'lock', pod: 'twin', extra: 'fins' },
  fbe: { shape: 'shield', frame: '#9a1a16', trim: '#c4c6ca', glow: '#ff7a20', ret: 'halo', brand: 'FLAMEBURST FB-7', hud: 'lock', pod: 'twin', extra: 'fins' },
  bdx: { shape: 'shield', frame: '#1c1c20', trim: '#5a3c8a', glow: '#9a3cff', ret: 'halo', brand: 'REAPER BD-13', hud: 'lock', pod: 'twin', extra: 'fins' },
  xrr: { shape: 'rect', frame: '#6a6e74', trim: '#ff40d0', glow: '#60ff30', ret: 'brackets', brand: 'XTREME RADROCKET est.1999', hud: 'geiger', pod: 'side', extra: 'wire' },
  msd: { shape: 'shield', frame: '#1c1c1e', trim: '#8a6a30', glow: '#30e8ff', ret: 'halo', brand: 'DRAKE FORGE MD-7', hud: 'lock', pod: 'twin', extra: 'fins' },
  pbl: { shape: 'shield', frame: '#18141e', trim: '#8a6a3a', glow: '#a040ff', ret: 'halo', brand: 'VOIDWORKS PB-1', hud: 'lock', pod: 'twin', extra: 'fins' },
  sep: { shape: 'hex', frame: '#2a2420', trim: '#8a6a3a', glow: '#ff7a18', ret: 'drill', brand: 'TERRA WORKS EP-6', hud: 'depth', pod: 'drill', extra: 'canister' },
  bnm: { shape: 'hex', frame: '#16181d', trim: '#c9a246', glow: '#ff8a24', ret: 'starmap', brand: 'BOOMNIMYTE', hud: 'analog', pod: 'top', extra: 'dial' },
  knm: { shape: 'round', frame: '#3a3830', trim: '#8a9694', glow: '#40d8ff', ret: 'turbine', brand: 'THUNDERHAWK KNIGHTMARE', hud: 'lock', pod: 'turbine', extra: 'antenna' },
  krk: { shape: 'round', frame: '#2a211c', trim: '#a8744a', glow: '#ff7a1c', ret: 'crater', brand: 'VOLCANIC LONGBLAST', hud: 'analog', pod: 'side', extra: 'dial' },
  mgm: { shape: 'eye', frame: '#b08a3a', trim: '#4a2a78', glow: '#b060ff', ret: 'sigil', brand: 'ORMOLU ELISE', hud: 'analog', pod: 'side', extra: 'dial' },
};
export function sightStyle(g, hasOptic, scope) { if (scope && RLS[g]) return 'rls'; if (scope) return SCOPE[g] || 'tube'; if (STYLE[g]) return STYLE[g]; const k = OPTK[g]; return hasOptic && (!k || k[0] !== 'i') ? 'win' : 'irons'; }
export function createSights(THREE) {
  const c = document.createElement('canvas'); c.id = 'sight'; c.style.cssText = 'position:fixed;left:0;top:0;pointer-events:none;z-index:4';
  document.body.appendChild(c); const x = c.getContext('2d'); let w = 0, h = 0, dpr = 1;
  const size = () => { dpr = Math.min(2, devicePixelRatio || 1); w = innerWidth; h = innerHeight; c.width = w * dpr; c.height = h * dpr; c.style.width = w + 'px'; c.style.height = h + 'px'; };
  size(); addEventListener('resize', size);
  const V = (a = 0, b = 0, d = 0) => new THREE.Vector3(a, b, d);
  function hull(p) { p.sort((a, b) => a[0] - b[0] || a[1] - b[1]); const cr = (o, a, b) => (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]); const lo = [], up = [];
    for (const q of p) { while (lo.length > 1 && cr(lo[lo.length - 2], lo[lo.length - 1], q) <= 0) lo.pop(); lo.push(q); }
    for (const q of p.slice().reverse()) { while (up.length > 1 && cr(up[up.length - 2], up[up.length - 1], q) <= 0) up.pop(); up.push(q); } return lo.slice(0, -1).concat(up.slice(0, -1)); }
  function lensPoly(lenses, cam) {   // lens window on screen: hull of the projected lens bounding boxes
    const pts = []; for (const o of lenses) { if (!o.geometry.boundingBox) o.geometry.computeBoundingBox(); const b = o.geometry.boundingBox;
      for (let i = 0; i < 8; i++) { const p = V(i & 1 ? b.max.x : b.min.x, i & 2 ? b.max.y : b.min.y, i & 4 ? b.max.z : b.min.z).applyMatrix4(o.matrixWorld).project(cam);
        if (p.z < 1) pts.push([(p.x + 1) / 2 * w, (1 - p.y) / 2 * h]); } }
    return pts.length >= 3 ? hull(pts) : null; }
  const rgba = (col, a) => `rgba(${(col >> 16) & 255},${(col >> 8) & 255},${col & 255},${a})`;
  function glowStroke(col, a, lw, draw) { x.lineCap = 'round'; x.strokeStyle = rgba(col, 0.28 * a); x.fillStyle = rgba(col, 0.28 * a); x.lineWidth = lw * 3.2; draw(true);
    x.strokeStyle = rgba(col, a); x.fillStyle = rgba(col, a); x.lineWidth = lw; draw(false);
    x.strokeStyle = `rgba(255,240,230,${0.55 * a})`; x.fillStyle = `rgba(255,240,230,${0.55 * a})`; x.lineWidth = lw * 0.4; draw(false); }   // hot core
  const circ = (cx, cy, r) => { x.beginPath(); x.arc(cx, cy, r, 0, Math.PI * 2); };
  function reticle(style, cx, cy, s, col, a) {
    const L = (x0, y0, x1, y1) => { x.beginPath(); x.moveTo(x0, y0); x.lineTo(x1, y1); x.stroke(); };
    glowStroke(col, a, 1.6 * s, (halo) => {
      const dot = (r) => { circ(cx, cy, r * (halo ? 2.2 : 1)); x.fill(); };
      if (style === 'dot') dot(2.4 * s);
      else if (style === 'holo') { circ(cx, cy, 34 * s); x.stroke(); dot(1.8 * s); for (const [dx, dy] of [[0, -1], [-1, 0], [1, 0]]) L(cx + dx * 34 * s, cy + dy * 34 * s, cx + dx * 40 * s, cy + dy * 40 * s); }
      else if (style === 'skull') {   // Bloody Massacre: own skull mark between two bars, aim point between the eyes
        const k = 13 * s, P = (l) => { x.beginPath(); l.forEach(([a, b], i) => (i ? x.lineTo(cx + a * k, cy + b * k) : x.moveTo(cx + a * k, cy + b * k))); x.closePath(); x.stroke(); };
        P([[-.55, -1.05], [0, -1.25], [.55, -1.05], [.9, -.5], [.85, .25], [.5, .5], [.42, .95], [-.42, .95], [-.5, .5], [-.85, .25], [-.9, -.5]]);
        for (const q of [-1, 1]) { circ(cx + q * .4 * k, cy + .05 * k, .2 * k); x.fill(); L(cx + q * 1.5 * k, cy, cx + q * 2.9 * k, cy); }
        L(cx - .15 * k, cy + .62 * k, cx - .15 * k, cy + .92 * k); L(cx + .15 * k, cy + .62 * k, cx + .15 * k, cy + .92 * k); circ(cx, cy, 1.5 * s); x.fill(); }
      else if (style === 'post') { dot(2.2 * s); L(cx, cy + 7 * s, cx, cy + 15 * s); L(cx - 9 * s, cy + 10 * s, cx - 5 * s, cy + 7 * s); L(cx + 9 * s, cy + 10 * s, cx + 5 * s, cy + 7 * s); }
      else if (style === 'ring') { circ(cx, cy, 22 * s); x.stroke(); circ(cx, cy, 44 * s); x.setLineDash([6 * s, 8 * s]); x.stroke(); x.setLineDash([]); dot(1.8 * s); }
      else if (style === 'chevron') { x.beginPath(); x.moveTo(cx - 10 * s, cy + 9 * s); x.lineTo(cx, cy); x.lineTo(cx + 10 * s, cy + 9 * s); x.stroke(); }
      else if (style === 'ladder') { dot(2 * s); L(cx - 26 * s, cy, cx - 9 * s, cy); L(cx + 9 * s, cy, cx + 26 * s, cy); for (let i = 1; i <= 4; i++) L(cx - (14 - i * 2) * s, cy + i * 14 * s, cx + (14 - i * 2) * s, cy + i * 14 * s); }
    }); }
  function scope(off, a) {
    const R = 0.44 * Math.min(w, h), cx = w / 2, cy = h / 2, ox = cx + off[0], oy = cy + off[1];
    // tube + eye-relief shadow: black everywhere except a soft-edged circle that slides with sway
    const g1 = x.createRadialGradient(ox, oy, R * 0.86, ox, oy, R * 1.02); g1.addColorStop(0, 'rgba(0,0,0,0)'); g1.addColorStop(0.7, 'rgba(0,0,0,0.75)'); g1.addColorStop(1, 'rgba(0,0,0,1)');
    x.fillStyle = g1; x.globalAlpha = a; x.fillRect(0, 0, w, h);
    x.fillStyle = '#000'; x.beginPath(); x.rect(0, 0, w, h); x.arc(ox, oy, R * 1.01, 0, Math.PI * 2, true); x.fill();
    x.strokeStyle = 'rgba(90,140,255,0.22)'; x.lineWidth = 3; circ(ox - 1.5, oy, R * 0.93); x.stroke();      // chromatic fringe
    x.strokeStyle = 'rgba(255,150,60,0.16)'; circ(ox + 1.5, oy, R * 0.94); x.stroke();
    const tint = x.createRadialGradient(cx - R * 0.3, cy - R * 0.4, 0, cx, cy, R); tint.addColorStop(0, 'rgba(200,230,255,0.07)'); tint.addColorStop(1, 'rgba(20,40,60,0.12)');
    x.fillStyle = tint; circ(ox, oy, R); x.fill();
    // duplex: thick outer posts, thin centre crosshair, mil-dots every 0.06R, illuminated red centre (reticle stays at the true aim point)
    x.fillStyle = 'rgba(8,8,8,0.95)'; const t = Math.max(3, R * 0.012), inner = R * 0.36;
    x.fillRect(cx - R, cy - t / 2, R - inner, t); x.fillRect(cx + inner, cy - t / 2, R - inner, t); x.fillRect(cx - t / 2, cy + inner, t, R - inner); x.fillRect(cx - t / 2, cy - R, t, R - inner);
    x.fillRect(cx - inner, cy - 0.5, inner * 2, 1.2); x.fillRect(cx - 0.6, cy - inner, 1.2, inner * 2);
    for (let i = 1; i <= 5; i++) for (const sg of [-1, 1]) { circ(cx + sg * i * R * 0.065, cy, 1.9); x.fill(); circ(cx, cy + sg * i * R * 0.065, 1.9); x.fill(); }
    x.fillStyle = 'rgba(255,40,30,0.35)'; circ(cx, cy, 4.5); x.fill(); x.fillStyle = 'rgba(255,70,50,1)'; circ(cx, cy, 1.8); x.fill();
    x.globalAlpha = 1; }
  // digital range-finder screen (green LCD seen through the optic's eyepiece): rounded-rect window, scanlines, corner brackets,
  // stadia ladder, live range + charge readout. The world shows through with a green phosphor tint.
  function screen(off, a, t) {
    const H = 0.62 * Math.min(w, h), W = H * 1.12, cx = w / 2, cy = h / 2, ox = cx + off[0], oy = cy + off[1], r = H * 0.08;
    const rr = (X, Y, ww, hh, rad) => { x.beginPath(); x.moveTo(X + rad, Y); x.arcTo(X + ww, Y, X + ww, Y + hh, rad); x.arcTo(X + ww, Y + hh, X, Y + hh, rad); x.arcTo(X, Y + hh, X, Y, rad); x.arcTo(X, Y, X + ww, Y, rad); x.closePath(); };
    x.globalAlpha = a;
    x.fillStyle = '#060806'; x.fillRect(0, 0, w, h);                                                                        // housing, window cut out
    x.globalCompositeOperation = 'destination-out'; rr(ox - W / 2, oy - H / 2, W, H, r); x.fill(); x.globalCompositeOperation = 'source-over';
    x.save(); rr(ox - W / 2, oy - H / 2, W, H, r); x.clip();
    x.fillStyle = 'rgba(30,255,80,0.16)'; x.fillRect(0, 0, w, h);                                                          // phosphor tint (world shows through)
    x.fillStyle = 'rgba(0,30,0,0.12)'; for (let yy = oy - H / 2 + ((t * 40) % 3); yy < oy + H / 2; yy += 3) x.fillRect(ox - W / 2, yy, W, 1);   // scanlines
    const ed = x.createRadialGradient(ox, oy, H * 0.35, ox, oy, H * 0.8); ed.addColorStop(0, 'rgba(0,0,0,0)'); ed.addColorStop(1, 'rgba(0,20,0,0.45)'); x.fillStyle = ed; x.fillRect(0, 0, w, h);
    const g = 'rgba(110,255,130,0.95)', L = (a0, b0, a1, b1) => { x.beginPath(); x.moveTo(a0, b0); x.lineTo(a1, b1); x.stroke(); };
    x.strokeStyle = g; x.fillStyle = g; x.lineWidth = 2; x.shadowColor = 'rgba(80,255,110,0.9)'; x.shadowBlur = 8;
    const bw = W * 0.38, bh = H * 0.34, k = H * 0.06;     // target brackets around the aim point
    for (const [sx, sy] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { L(cx + sx * bw / 2, cy + sy * bh / 2, cx + sx * (bw / 2 - k), cy + sy * bh / 2); L(cx + sx * bw / 2, cy + sy * bh / 2, cx + sx * bw / 2, cy + sy * (bh / 2 - k)); }
    L(cx - 14, cy, cx - 5, cy); L(cx + 5, cy, cx + 14, cy); L(cx, cy - 14, cx, cy - 5);          // open centre cross
    x.beginPath(); x.arc(cx, cy, 1.8, 0, 7); x.fill();
    x.lineWidth = 1.2; for (let i = 1; i <= 4; i++) { const yy = cy + i * H * 0.07; L(cx - (16 - i * 2), yy, cx + (16 - i * 2), yy); x.font = `${Math.round(H * 0.026)}px monospace`; x.fillText(String(i * 100), cx + 20, yy + 4); }   // drop ladder (m)
    const rng = Math.round(180 + 40 * Math.sin(t * 0.7)), fs = Math.round(H * 0.034); x.font = `bold ${fs}px monospace`;
    x.fillText('RNG ' + String(rng).padStart(4, '0') + 'm', ox - W / 2 + W * 0.06, oy - H / 2 + H * 0.1);
    x.fillText('JF-RL60  HEAT', ox + W / 2 - W * 0.06 - x.measureText('JF-RL60  HEAT').width, oy - H / 2 + H * 0.1);
    x.fillText((Math.floor(t * 2) % 2 ? 'ARMED' : 'ARMED_'), ox - W / 2 + W * 0.06, oy + H / 2 - H * 0.06);
    for (let i = 0; i < 8; i++) x.fillRect(ox + W / 2 - W * 0.06 - (8 - i) * W * 0.022, oy + H / 2 - H * 0.085, W * 0.016, H * 0.03);   // charge bar
    x.shadowBlur = 0; x.restore();
    x.strokeStyle = 'rgba(40,60,40,0.9)'; x.lineWidth = 6; rr(ox - W / 2, oy - H / 2, W, H, r); x.stroke();                 // bezel
    x.globalAlpha = 1; }
  // heavy anti-materiel tube: thick dark tube with a bright knurled eyecup rim, amber-lit chevron + BDC ladder + windage ticks
  function mil(off, a) {
    const R = 0.42 * Math.min(w, h), cx = w / 2, cy = h / 2, ox = cx + off[0], oy = cy + off[1];
    x.globalAlpha = a;
    const g1 = x.createRadialGradient(ox, oy, R * 0.8, ox, oy, R * 1.0); g1.addColorStop(0, 'rgba(0,0,0,0)'); g1.addColorStop(1, 'rgba(0,0,0,1)'); x.fillStyle = g1; x.fillRect(0, 0, w, h);
    x.fillStyle = '#000'; x.beginPath(); x.rect(0, 0, w, h); x.arc(ox, oy, R, 0, Math.PI * 2, true); x.fill();
    x.strokeStyle = 'rgba(70,75,60,0.9)'; x.lineWidth = R * 0.05; circ(ox, oy, R * 1.04); x.stroke();                          // eyecup rim
    x.strokeStyle = 'rgba(25,25,20,1)'; x.lineWidth = 2; for (let i = 0; i < 72; i++) { const an = i / 72 * Math.PI * 2; x.beginPath(); x.moveTo(ox + Math.cos(an) * R * 1.02, oy + Math.sin(an) * R * 1.02); x.lineTo(ox + Math.cos(an) * R * 1.06, oy + Math.sin(an) * R * 1.06); x.stroke(); }
    const tint = x.createRadialGradient(cx, cy, 0, cx, cy, R); tint.addColorStop(0, 'rgba(255,230,180,0.05)'); tint.addColorStop(1, 'rgba(40,30,10,0.22)'); x.fillStyle = tint; circ(ox, oy, R); x.fill();
    x.fillStyle = 'rgba(6,6,6,0.95)'; const tk = Math.max(4, R * 0.02), inner = R * 0.42;
    x.fillRect(cx - R, cy - tk / 2, R - inner, tk); x.fillRect(cx + inner, cy - tk / 2, R - inner, tk); x.fillRect(cx - tk / 2, cy + inner, tk, R - inner);   // three posts, open top
    x.fillRect(cx - inner, cy - 0.6, inner * 2, 1.3);
    for (let i = 1; i <= 6; i++) { const xx = i * R * 0.06, lh = i % 2 ? 5 : 9; x.fillRect(cx + xx - 0.6, cy - lh / 2, 1.3, lh); x.fillRect(cx - xx - 0.6, cy - lh / 2, 1.3, lh); }   // windage ticks
    for (let i = 1; i <= 5; i++) { const yy = cy + i * R * 0.07, hw = R * (0.09 - i * 0.012); x.fillRect(cx - hw, yy, hw * 2, 1.4); x.font = `${Math.round(R * 0.04)}px monospace`; x.fillText(String(i + 2), cx + hw + 4, yy + 4); }   // BDC ladder (x100 m)
    x.fillRect(cx - 0.6, cy, 1.3, R * 0.38);
    x.strokeStyle = 'rgba(255,170,40,1)'; x.shadowColor = 'rgba(255,150,30,0.9)'; x.shadowBlur = 6; x.lineWidth = 2;               // illuminated chevron
    x.beginPath(); x.moveTo(cx - 9, cy + 9); x.lineTo(cx, cy); x.lineTo(cx + 9, cy + 9); x.stroke(); x.shadowBlur = 0;
    x.globalAlpha = 1; }


  // 2000s desktop-OS scope (Godslayer GX): the scope picture is a program window - Luna-blue title bar w/ min/max/close, grey menu bar,
  // clear client area with a cyan pixel crosshair + range ladder, sunken status bar (ammo, arc charge, blinking caret); the eye-box
  // periphery is the desktop itself (wallpaper gradient, icons, taskbar with start button + tray clock). Sways with the scope offset.
  function osScope(off, a, t, st) {
    const H0 = Math.min(h * 0.82, w * 0.7), W0 = H0 * 1.18, ox = w / 2 + off[0], oy = h / 2 + off[1] - H0 * 0.02, F = Math.max(11, H0 * 0.028);
    const L = ox - W0 / 2, T = oy - H0 / 2, TB = F * 2.1, MB = F * 1.6, SB = F * 1.7, cl = T + TB + MB, cb = T + H0 - SB;
    x.globalAlpha = a; x.save();
    x.beginPath(); x.rect(0, 0, w, h); x.rect(L, T, W0, H0); x.clip('evenodd');                            // desktop outside the window
    const bg = x.createLinearGradient(0, 0, 0, h); bg.addColorStop(0, '#3a78d8'); bg.addColorStop(0.6, '#2c5fb8'); bg.addColorStop(1, '#2a8a3a'); x.fillStyle = bg; x.fillRect(0, 0, w, h);
    x.fillStyle = 'rgba(255,255,255,0.12)'; x.beginPath(); x.ellipse(w * 0.5, h * 1.05, w * 0.75, h * 0.3, 0, Math.PI, 0); x.fill();   // rolling hill
    x.font = `${Math.round(F * 0.85)}px Tahoma, Verdana, sans-serif`;
    [['My Targets', '#f0c040'], ['Arc Drive (C:)', '#c0c8d0'], ['Recycle Bin', '#d8e0e8'], ['Star Charts', '#80c0ff']].forEach(([n, c], i) => {
      const ix = F * 1.6, iy = F * 2 + i * F * 5.2; x.fillStyle = c; x.fillRect(ix, iy, F * 2.4, F * 2); x.strokeStyle = 'rgba(0,0,0,0.5)'; x.lineWidth = 1; x.strokeRect(ix, iy, F * 2.4, F * 2);
      x.fillStyle = '#fff'; x.shadowColor = '#000'; x.shadowBlur = 2; x.fillText(n, ix - F * 0.6, iy + F * 3); x.shadowBlur = 0; });
    const tb = x.createLinearGradient(0, h - F * 2.6, 0, h); tb.addColorStop(0, '#3c8cf0'); tb.addColorStop(0.15, '#2466d8'); tb.addColorStop(1, '#1a4cb0'); x.fillStyle = tb; x.fillRect(0, h - F * 2.6, w, F * 2.6);   // taskbar
    const sg = x.createLinearGradient(0, h - F * 2.6, 0, h); sg.addColorStop(0, '#5cc85c'); sg.addColorStop(1, '#2a8a2a'); x.fillStyle = sg; x.beginPath(); x.roundRect(0, h - F * 2.6, F * 7, F * 2.6, [0, F * 1.2, F * 1.2, 0]); x.fill();
    x.fillStyle = '#fff'; x.font = `italic bold ${Math.round(F * 1.2)}px Tahoma, Verdana, sans-serif`; x.fillText('start', F * 1.6, h - F * 0.85);
    x.fillStyle = '#3c9cf8'; x.fillRect(w - F * 8, h - F * 2.6, F * 8, F * 2.6); x.fillStyle = '#fff'; x.font = `${Math.round(F * 0.9)}px Tahoma, Verdana, sans-serif`;
    const d = new Date(); x.fillText(`${d.getHours() % 12 || 12}:${String(d.getMinutes()).padStart(2, '0')} ${d.getHours() < 12 ? 'AM' : 'PM'}`, w - F * 5.4, h - F * 0.95);
    x.fillStyle = '#d8e4f8'; x.beginPath(); x.roundRect(F * 8, h - F * 2.2, F * 13, F * 1.8, 3); x.fill(); x.fillStyle = '#123'; x.fillText('GODSLAYER GX.exe', F * 9, h - F * 0.95);
    x.restore(); x.globalAlpha = a;
    // window chrome
    const tg = x.createLinearGradient(0, T, 0, T + TB); tg.addColorStop(0, '#0a5ae8'); tg.addColorStop(0.1, '#3a8cff'); tg.addColorStop(0.5, '#0858e0'); tg.addColorStop(1, '#0448c8');
    x.fillStyle = tg; x.beginPath(); x.roundRect(L - 3, T, W0 + 6, TB, [F * 0.6, F * 0.6, 0, 0]); x.fill();
    x.fillStyle = '#0848c8'; x.fillRect(L - 3, T + TB, 3, H0 - TB); x.fillRect(L + W0, T + TB, 3, H0 - TB); x.fillRect(L - 3, T + H0, W0 + 6, 3);
    x.fillStyle = '#fff'; x.font = `bold ${Math.round(F * 0.95)}px Tahoma, Verdana, sans-serif`; x.shadowColor = '#0a246a'; x.shadowBlur = 0; x.shadowOffsetX = 1; x.shadowOffsetY = 1;
    x.fillText('GODSLAYER GX.exe - Celestial Arc Targeting 2.0', L + F * 2.2, T + TB * 0.64); x.shadowOffsetX = x.shadowOffsetY = 0;
    x.fillStyle = '#6cf'; x.beginPath(); x.arc(L + F * 1.1, T + TB / 2, F * 0.5, 0, 7); x.fill(); x.fillStyle = '#fff'; x.fillRect(L + F * 0.9, T + TB / 2 - F * 0.2, F * 0.4, F * 0.4);
    [['#3a8cff', '_'], ['#3a8cff', '\u25a1'], ['#e0502a', '\u2715']].forEach(([c, s2], i) => { const bx = L + W0 - (3 - i) * F * 1.75 - F * 0.2, by = T + TB * 0.16, bs = F * 1.5;
      x.fillStyle = c; x.beginPath(); x.roundRect(bx, by, bs, bs, 3); x.fill(); x.strokeStyle = '#fff'; x.lineWidth = 1; x.stroke(); x.fillStyle = '#fff'; x.font = `bold ${Math.round(F)}px Tahoma, sans-serif`; x.fillText(s2, bx + bs * 0.28, by + bs * 0.74); });
    x.fillStyle = '#ece9d8'; x.fillRect(L, T + TB, W0, MB); x.fillStyle = '#000'; x.font = `${Math.round(F * 0.85)}px Tahoma, Verdana, sans-serif`;
    ['File', 'Edit', 'View', 'Target', 'Arc', 'Tools', 'Help'].forEach((m, i) => x.fillText(m, L + F * 0.8 + i * F * 3.6, T + TB + MB * 0.7));
    x.fillStyle = '#ece9d8'; x.fillRect(L, cb, W0, SB);
    const pane = (px, pw, txt) => { x.strokeStyle = '#aca899'; x.strokeRect(px, cb + 3, pw, SB - 6); x.strokeStyle = '#fff'; x.beginPath(); x.moveTo(px + pw, cb + 3); x.lineTo(px + pw, cb + SB - 3); x.lineTo(px, cb + SB - 3); x.stroke(); x.fillStyle = '#000'; x.fillText(txt, px + F * 0.4, cb + SB * 0.68); };
    const rng = Math.round(380 + 60 * Math.sin(t * 0.5));
    pane(L + 3, W0 * 0.22, Math.floor(t * 2) % 2 ? 'Ready' : 'Ready_'); pane(L + W0 * 0.23, W0 * 0.2, `Ammo: ${st.ammo ?? '-'}/${st.mag ?? '-'}`); pane(L + W0 * 0.44, W0 * 0.2, `Range: ${rng} m`);
    const px0 = L + W0 * 0.65, pw0 = W0 * 0.34 - 3; pane(px0, pw0, ''); x.fillStyle = '#2a9a3a'; const nb = Math.floor(((t * 0.6) % 1) * 14) + 1;   // arc-charge progress blocks
    for (let i = 0; i < nb; i++) x.fillRect(px0 + 4 + i * (pw0 - 8) / 14, cb + 6, (pw0 - 8) / 14 - 2, SB - 12);
    // client area: faint CRT scanlines + cyan pixel crosshair, mil ticks, range ladder, corner readouts
    x.save(); x.beginPath(); x.rect(L, cl, W0, cb - cl); x.clip();
    x.fillStyle = 'rgba(40,120,255,0.06)'; for (let yy = cl; yy < cb; yy += 3) x.fillRect(L, yy, W0, 1);
    const cx = Math.round(w / 2) + 0.5, cy = Math.round(h / 2) + 0.5, R = (cb - cl) * 0.5, G = '#5ef0ff'; x.strokeStyle = G; x.fillStyle = G; x.shadowColor = 'rgba(80,220,255,0.9)'; x.shadowBlur = 6; x.lineWidth = 1.5;
    const Ln = (a0, b0, a1, b1) => { x.beginPath(); x.moveTo(a0, b0); x.lineTo(a1, b1); x.stroke(); };
    Ln(cx - R, cy, cx - 10, cy); Ln(cx + 10, cy, cx + R, cy); Ln(cx, cy - R, cx, cy - 10); Ln(cx, cy + 10, cx, cy + R);
    x.fillRect(cx - 1.5, cy - 1.5, 3, 3);
    for (let i = 1; i <= 8; i++) { const k = i * R * 0.09, tl = i % 2 ? 4 : 8; Ln(cx + k, cy - tl, cx + k, cy + tl); Ln(cx - k, cy - tl, cx - k, cy + tl); Ln(cx - tl, cy - k, cx + tl, cy - k); }
    x.lineWidth = 1; x.strokeRect(cx - R * 0.16, cy - R * 0.16, R * 0.32, R * 0.32);
    x.font = `${Math.round(F * 0.8)}px "Lucida Console", monospace`;
    for (let i = 1; i <= 4; i++) { const yy = cy + i * R * 0.18; Ln(cx - (18 - i * 3), yy, cx + (18 - i * 3), yy); x.fillText(String(i * 200), cx + 24, yy + 4); }
    x.fillText(`ZOOM 6.0x  WIND ${(1.6 + Math.sin(t * 0.3)).toFixed(1)} m/s`, L + F * 0.8, cl + F * 1.4); x.fillText('C:\\ARC\\TARGET> scan_', L + F * 0.8, cb - F * 0.7);
    x.fillText(`ARC ${String(90 + Math.round(8 * Math.sin(t))).padStart(3, '0')}%`, L + W0 - F * 6, cl + F * 1.4);
    x.shadowBlur = 0; x.restore(); x.globalAlpha = 1; }
  // ---- rocket-launcher screen sight: an opaque shaped housing (gun colours, shading, screws, maker text) around a clear window,
  // reticle family per gun, live HUD (range, ammo, lock LED, tilt ticks). The rest of the screen and the launcher on the shoulder stay visible.
  function shapePath(sh, cx, cy, W, H) {
    x.beginPath();
    const rr = (X, Y, ww, hh, rad) => { x.moveTo(X + rad, Y); x.arcTo(X + ww, Y, X + ww, Y + hh, rad); x.arcTo(X + ww, Y + hh, X, Y + hh, rad); x.arcTo(X, Y + hh, X, Y, rad); x.arcTo(X, Y, X + ww, Y, rad); x.closePath(); };
    const poly = (pts) => { pts.forEach(([a, b], i) => (i ? x.lineTo(cx + a * W / 2, cy + b * H / 2) : x.moveTo(cx + a * W / 2, cy + b * H / 2))); x.closePath(); };
    if (sh === 'capsule') rr(cx - W / 2, cy - H / 2, W, H, H / 2);
    else if (sh === 'rect') rr(cx - W / 2, cy - H / 2, W, H, H * 0.12);
    else if (sh === 'round') x.ellipse(cx, cy, H / 2, H / 2, 0, 0, 7);
    else if (sh === 'hex') poly([[-1, 0], [-0.55, -1], [0.55, -1], [1, 0], [0.55, 1], [-0.55, 1]]);
    else if (sh === 'oct') poly([[-1, -0.45], [-0.7, -1], [0.7, -1], [1, -0.45], [1, 0.45], [0.7, 1], [-0.7, 1], [-1, 0.45]]);
    else if (sh === 'shield') poly([[-1, -1], [1, -1], [1, 0.25], [0.45, 1], [-0.45, 1], [-1, 0.25]]);
    else if (sh === 'eye') { x.moveTo(cx - W / 2, cy); x.quadraticCurveTo(cx, cy - H * 1.05, cx + W / 2, cy); x.quadraticCurveTo(cx, cy + H * 1.05, cx - W / 2, cy); x.closePath(); }
  }
  const hexA = (hx, a) => { const n = parseInt(hx.slice(1), 16); return `rgba(${n >> 16 & 255},${n >> 8 & 255},${n & 255},${a})`; };
  const shade = (hx, k) => { const n = parseInt(hx.slice(1), 16), f = (v) => Math.max(0, Math.min(255, Math.round(v * k))); return `rgb(${f(n >> 16 & 255)},${f(n >> 8 & 255)},${f(n & 255)})`; };
  function rlsReticle(kind, cx, cy, R, gl, t) {
    const L = (a0, b0, a1, b1) => { x.beginPath(); x.moveTo(a0, b0); x.lineTo(a1, b1); x.stroke(); };
    x.strokeStyle = gl; x.fillStyle = gl; x.lineWidth = Math.max(1.5, R * 0.012); x.shadowColor = gl; x.shadowBlur = 10;
    const dot = (r) => { x.beginPath(); x.arc(cx, cy, r, 0, 7); x.fill(); };
    if (kind === 'brackets' || kind === 'stadia' || kind === 'scrap') { const b = R * 0.32, k = R * 0.09;
      for (const [sx, sy] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { L(cx + sx * b, cy + sy * b * 0.7, cx + sx * (b - k), cy + sy * b * 0.7); L(cx + sx * b, cy + sy * b * 0.7, cx + sx * b, cy + sy * (b * 0.7 - k)); }
      L(cx - R * 0.1, cy, cx - R * 0.03, cy); L(cx + R * 0.03, cy, cx + R * 0.1, cy); dot(2);
      if (kind !== 'brackets') for (let i = 1; i <= 4; i++) { const yy = cy + i * R * 0.09, hw = R * (0.12 - i * 0.02); L(cx - hw, yy, cx + hw, yy); x.font = `${Math.round(R * 0.05)}px monospace`; x.fillText(String(i * 50), cx + hw + 5, yy + 4); }
      if (kind === 'scrap') { x.setLineDash([4, 6]); x.beginPath(); x.arc(cx, cy, R * 0.42, 0, 7); x.stroke(); x.setLineDash([]); } }
    else if (kind === 'chevron' || kind === 'wings') { L(cx - R * 0.08, cy + R * 0.08, cx, cy); L(cx, cy, cx + R * 0.08, cy + R * 0.08);
      if (kind === 'wings') { for (const sg of [-1, 1]) { L(cx + sg * R * 0.14, cy, cx + sg * R * 0.36, cy - R * 0.06); L(cx + sg * R * 0.18, cy + R * 0.05, cx + sg * R * 0.32, cy + R * 0.02); } }
      else { x.beginPath(); x.arc(cx, cy, R * 0.3, Math.PI * 0.15, Math.PI * 0.85); x.stroke(); x.beginPath(); x.arc(cx, cy, R * 0.3, Math.PI * 1.15, Math.PI * 1.85); x.stroke(); } }
    else if (kind === 'mil') { L(cx - R * 0.45, cy, cx - R * 0.05, cy); L(cx + R * 0.05, cy, cx + R * 0.45, cy); L(cx, cy + R * 0.05, cx, cy + R * 0.45);
      for (let i = 1; i <= 6; i++) { L(cx + i * R * 0.06, cy - 3, cx + i * R * 0.06, cy + 3); L(cx - i * R * 0.06, cy - 3, cx - i * R * 0.06, cy + 3); } dot(2.2); }
    else if (kind === 'radiation') { for (let k = 0; k < 3; k++) { const a0 = t * 0.6 + k * 2.094; x.beginPath(); x.arc(cx, cy, R * 0.16, a0, a0 + 0.9); x.arc(cx, cy, R * 0.07, a0 + 0.9, a0, true); x.closePath(); x.globalAlpha *= 0.5; x.fill(); x.globalAlpha *= 2; x.stroke(); } dot(2.5); x.beginPath(); x.arc(cx, cy, R * 0.34, 0, 7); x.stroke(); }
    else if (kind === 'toy') { x.lineWidth *= 1.6; x.beginPath(); x.arc(cx, cy, R * 0.2, 0, 7); x.stroke(); for (let k = 0; k < 4; k++) { const a = k * Math.PI / 2 + Math.PI / 4; L(cx + Math.cos(a) * R * 0.26, cy + Math.sin(a) * R * 0.26, cx + Math.cos(a) * R * 0.36, cy + Math.sin(a) * R * 0.36); } dot(3.5); }
    else if (kind === 'crystal') { x.beginPath(); x.moveTo(cx, cy - R * 0.16); x.lineTo(cx + R * 0.1, cy); x.lineTo(cx, cy + R * 0.16); x.lineTo(cx - R * 0.1, cy); x.closePath(); x.stroke();
      for (let k = 0; k < 6; k++) { const a = k * Math.PI / 3 + t * 0.3; L(cx + Math.cos(a) * R * 0.3, cy + Math.sin(a) * R * 0.3, cx + Math.cos(a) * R * 0.38, cy + Math.sin(a) * R * 0.38); } dot(1.8); }
    else if (kind === 'drill') {   // Simon's EPL: spinning drill-bit spiral boring into a depth ladder
      for (let k = 0; k < 3; k++) { x.beginPath(); for (let i = 0; i <= 40; i++) { const f = i / 40, r = R * 0.3 * (1 - f), a = t * 4 + k * 2.094 + f * 9; const px = cx + Math.cos(a) * r, py = cy + Math.sin(a) * r; i ? x.lineTo(px, py) : x.moveTo(px, py); } x.stroke(); }
      x.beginPath(); x.arc(cx, cy, R * 0.34, 0, 7); x.stroke(); for (let k = 1; k <= 4; k++) L(cx + R * 0.42, cy - R * 0.2 + k * R * 0.08, cx + R * (0.46 + (k % 2) * 0.04), cy - R * 0.2 + k * R * 0.08); dot(1.8); }
    else if (kind === 'halo') { x.beginPath(); x.arc(cx, cy, R * 0.22, 0, 7); x.stroke(); x.beginPath(); x.arc(cx, cy, R * 0.3, -0.6 + t, 0.6 + t); x.stroke(); x.beginPath(); x.arc(cx, cy, R * 0.3, 2.5 + t, 3.7 + t); x.stroke(); dot(2.2); }
    else if (kind === 'starmap') {   // Boomnimyte: crosshair ring + a slowly turning constellation of linked stars
      x.beginPath(); x.arc(cx, cy, R * 0.26, 0, 7); x.stroke(); L(cx - R * 0.34, cy, cx - R * 0.08, cy); L(cx + R * 0.08, cy, cx + R * 0.34, cy); L(cx, cy + R * 0.08, cx, cy + R * 0.3);
      const S = [[0.12, -0.2], [0.2, -0.1], [0.17, 0.06], [-0.14, -0.18], [-0.22, -0.04], [-0.1, 0.16]], c = Math.cos(t * 0.3), s = Math.sin(t * 0.3), P = S.map(([u, v]) => [cx + (u * c - v * s) * R, cy + (u * s + v * c) * R]);
      for (let k = 0; k < P.length - 1; k++) if (k !== 2) L(P[k][0], P[k][1], P[k + 1][0], P[k + 1][1]); for (const [px, py] of P) { x.beginPath(); x.arc(px, py, 2, 0, 7); x.fill(); } dot(2.4); }
    else if (kind === 'star') { for (let k = 0; k < 8; k++) { const a = k * Math.PI / 4, l = k % 2 ? 0.1 : 0.2; L(cx + Math.cos(a) * R * 0.04, cy + Math.sin(a) * R * 0.04, cx + Math.cos(a) * R * l, cy + Math.sin(a) * R * l); } x.beginPath(); x.arc(cx, cy, R * 0.32, 0, 7); x.stroke(); }
    else if (kind === 'teeth') { for (let k = -3; k <= 3; k++) { if (!k) continue; const xx = cx + k * R * 0.06; L(xx - R * 0.025, cy - R * 0.2, xx, cy - R * 0.12); L(xx, cy - R * 0.12, xx + R * 0.025, cy - R * 0.2); L(xx - R * 0.025, cy + R * 0.2, xx, cy + R * 0.12); L(xx, cy + R * 0.12, xx + R * 0.025, cy + R * 0.2); } dot(2.5); }
    else if (kind === 'turbine') { for (let k = 0; k < 6; k++) { const a = k * Math.PI / 3 - t * 1.5; x.beginPath(); x.arc(cx, cy, R * 0.28, a, a + 0.5); x.stroke(); } L(cx - R * 0.12, cy, cx + R * 0.12, cy); L(cx, cy - R * 0.12, cx, cy + R * 0.12); dot(2); }
    else if (kind === 'sigil') {   // Magic Missile: slow-turning seven-point star inside a rune ring, spark on the aim point
      x.beginPath(); x.arc(cx, cy, R * 0.29, 0, 7); x.stroke();
      for (let k = 0; k < 7; k++) { const a = t * 0.25 - Math.PI / 2 + k * Math.PI * 2 / 7, P = (r, d) => [cx + Math.cos(a + d) * R * r, cy + Math.sin(a + d) * R * r]; x.beginPath(); x.moveTo(...P(0.13, -0.3)); x.lineTo(...P(0.25, 0)); x.lineTo(...P(0.13, 0.3)); x.stroke(); }   // star points only, middle stays clear
      for (let k = 0; k < 14; k++) { const a = -t * 0.15 + k * Math.PI / 7, r0 = R * 0.305, r1 = R * (k % 2 ? 0.325 : 0.345); x.beginPath(); x.moveTo(cx + Math.cos(a) * r0, cy + Math.sin(a) * r0); x.lineTo(cx + Math.cos(a + (k % 3 - 1) * 0.05) * r1, cy + Math.sin(a + (k % 3 - 1) * 0.05) * r1); x.stroke(); } dot(2.2); }
    else if (kind === 'crater') {   // Krakatoa: broken crater rim, three lava fissures running to the aim point, embers drifting up
      for (let k = 0; k < 9; k++) { const a = k * 0.698 + 0.1, r = R * (0.27 + 0.012 * Math.sin(k * 2.7)); x.beginPath(); x.arc(cx, cy, r, a, a + 0.48); x.stroke(); }
      for (let k = 0; k < 3; k++) { const a = Math.PI / 2 + k * 2.094; x.beginPath(); for (let i = 0; i <= 6; i++) { const r = R * (0.25 - i * 0.031), q = a + (i % 2 ? 0.1 : -0.1) * (1 - i / 6); i ? x.lineTo(cx + Math.cos(q) * r, cy + Math.sin(q) * r) : x.moveTo(cx + Math.cos(q) * r, cy + Math.sin(q) * r); } x.stroke(); }
      for (let k = 0; k < 7; k++) { const f = (t * 0.35 + k * 0.143) % 1; x.globalAlpha *= 1; x.beginPath(); x.arc(cx + Math.sin(k * 5.1 + f * 4) * R * 0.2, cy + R * (0.2 - f * 0.45), 1.5 * (1 - f) + 0.4, 0, 7); x.fill(); } dot(2.2); }
    else if (kind === 'kanji') { x.beginPath(); x.arc(cx, cy, R * 0.26, 0, 7); x.stroke(); L(cx - R * 0.4, cy, cx - R * 0.3, cy); L(cx + R * 0.3, cy, cx + R * 0.4, cy); L(cx, cy + R * 0.3, cx, cy + R * 0.4); dot(2); }
    else { L(cx - 12, cy, cx + 12, cy); L(cx, cy - 12, cx, cy + 12); }
    x.shadowBlur = 0; }
  function rls(st, a, t) {
    const sk = RLS[st.g]; if (!sk) return; const m = Math.min(w, h);
    const H = m * (sk.shape === 'round' ? 0.5 : 0.42), W = sk.shape === 'round' ? H : H * (sk.shape === 'eye' ? 1.75 : 1.5), F = m * 0.05;
    const lim = H * 0.1, o0 = st.off || [0, 0]; if (!rls.base || rls.g !== st.g) { rls.base = o0.slice(); rls.g = st.g; } rls.base = rls.base.map((b, i) => b + (o0[i] - b) * 0.04);
    const sw = o0.map((v, i) => Math.max(-lim, Math.min(lim, (v - rls.base[i]) * 0.6))), cx = w / 2 + sw[0], cy = h / 2 + sw[1] + (1 - a) * m * 0.5;   // slides up into the eye line as ADS settles
    x.globalAlpha = Math.min(1, a * 1.3);
    // mount stem + handle loop under the unit (into the launcher on the shoulder)
    const by = cy + H / 2 + F * 0.4;   // housing underside
    x.strokeStyle = '#141416'; x.lineWidth = F * 0.4; x.beginPath(); x.moveTo(cx - W * 0.1, by); x.quadraticCurveTo(cx - W * 0.1, by + F * 3.4, cx + W * 0.06, by + F * 2.6); x.stroke();   // handle loop
    const bg = x.createLinearGradient(0, by, 0, h); bg.addColorStop(0, shade(sk.frame, 0.8)); bg.addColorStop(1, shade(sk.frame, 0.3));
    x.fillStyle = bg; x.beginPath(); x.moveTo(cx + W * 0.08, by - F); x.lineTo(cx + W * 0.34, by - F); x.lineTo(cx + W * 0.62, by + F * 3.2); x.lineTo(w, by + F * 4.2); x.lineTo(w, by + F * 6.5); x.lineTo(cx + W * 0.5, by + F * 5); x.lineTo(cx + W * 0.16, by + F * 1.4); x.closePath(); x.fill();   // mount arm down-right into the launcher
    x.strokeStyle = 'rgba(255,255,255,0.18)'; x.lineWidth = 1.5; x.stroke();
    // housing (outer shape minus window) with a top-lit gradient, rim highlight and inner bevel
    const gr = x.createLinearGradient(0, cy - H / 2 - F, 0, cy + H / 2 + F); gr.addColorStop(0, shade(sk.frame, 1.45)); gr.addColorStop(0.45, sk.frame); gr.addColorStop(1, shade(sk.frame, 0.45));
    shapePath(sk.shape, cx, cy, W + F * 2, H + F * 2); x.fillStyle = gr; x.fill();
    x.lineWidth = 2; x.strokeStyle = 'rgba(255,255,255,0.35)'; x.stroke();
    shapePath(sk.shape, cx, cy, W + F * 0.7, H + F * 0.7); x.fillStyle = sk.trim; x.fill();
    x.save(); x.globalCompositeOperation = 'destination-out'; shapePath(sk.shape, cx, cy, W, H); x.fill(); x.restore();
    // window: clear glass with tint, rim shadow, glare band
    x.save(); shapePath(sk.shape, cx, cy, W, H); x.clip();
    x.fillStyle = hexA(sk.glow, 0.07); x.fillRect(0, 0, w, h);
    const ed = x.createRadialGradient(cx, cy, H * 0.3, cx, cy, Math.max(W, H) * 0.62); ed.addColorStop(0, 'rgba(0,0,0,0)'); ed.addColorStop(1, 'rgba(0,0,0,0.55)'); x.fillStyle = ed; x.fillRect(0, 0, w, h);
    const gl = x.createLinearGradient(cx - W / 2, cy - H / 2, cx + W / 2, cy + H / 2); gl.addColorStop(0.2, 'rgba(255,255,255,0)'); gl.addColorStop(0.27, 'rgba(255,255,255,0.07)'); gl.addColorStop(0.34, 'rgba(255,255,255,0)'); x.fillStyle = gl; x.fillRect(0, 0, w, h);
    // lens: thick-glass inner rim (light top-left, dark bottom-right), chromatic fringe hugging the edge, a curved glare arc, fixed dust + smudge
    x.save(); x.lineWidth = F * 0.5; shapePath(sk.shape, cx - 1.5, cy, W, H); x.strokeStyle = 'rgba(255,40,40,0.16)'; x.stroke();
    shapePath(sk.shape, cx + 1.5, cy, W, H); x.strokeStyle = 'rgba(40,200,255,0.16)'; x.stroke(); x.restore();
    const rim = x.createLinearGradient(cx - W / 2, cy - H / 2, cx + W / 2, cy + H / 2); rim.addColorStop(0, 'rgba(255,255,255,0.22)'); rim.addColorStop(0.5, 'rgba(255,255,255,0)'); rim.addColorStop(1, 'rgba(0,0,0,0.35)');
    x.lineWidth = F * 0.35; shapePath(sk.shape, cx, cy, W - F * 0.2, H - F * 0.2); x.strokeStyle = rim; x.stroke();
    x.strokeStyle = 'rgba(255,255,255,0.09)'; x.lineWidth = F * 0.6; x.beginPath(); x.ellipse(cx - W * 0.08, cy + H * 0.05, W * 0.42, H * 0.44, 0, Math.PI * 1.08, Math.PI * 1.42); x.stroke();
    let sd = (st.g || 'x').charCodeAt(0) * 97 + (st.g || 'x').charCodeAt(2); const rnd = () => ((sd = (sd * 16807) % 2147483647) / 2147483647);
    x.fillStyle = 'rgba(255,255,255,0.10)'; for (let i = 0; i < 14; i++) { x.beginPath(); x.arc(cx + (rnd() - 0.5) * W * 0.9, cy + (rnd() - 0.5) * H * 0.9, 0.6 + rnd() * 1.4, 0, 7); x.fill(); }
    const sm = x.createRadialGradient(cx + W * 0.22, cy + H * 0.2, 0, cx + W * 0.22, cy + H * 0.2, H * 0.22); sm.addColorStop(0, 'rgba(255,255,255,0.05)'); sm.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = sm; x.fillRect(0, 0, w, h);
    if (sk.hud === 'lcd' || sk.hud === 'geiger') { x.fillStyle = hexA(sk.glow, 0.05); for (let yy = cy - H / 2 + ((t * 30) % 3); yy < cy + H / 2; yy += 3) x.fillRect(cx - W / 2, yy, W, 1); }
    rlsReticle(sk.ret, w / 2, h / 2, H, sk.glow, t);
    // in-glass HUD
    const fs = Math.round(H * 0.06); x.font = `bold ${fs}px monospace`; x.fillStyle = sk.glow; x.shadowColor = sk.glow; x.shadowBlur = 6;
    const rng = Math.round(st.range != null ? st.range : 40 + 15 * Math.sin(t * 0.5));
    x.fillText(String(rng), cx + W * 0.28, cy - H * 0.3);
    if (sk.hud === 'lock') { const lk = (t % 2.4) / 2.4; x.font = `${Math.round(fs * 0.7)}px monospace`; x.fillText(lk > 0.5 ? 'LOCK' : 'SEEK' + '.'.repeat(Math.floor(lk * 8) % 4), cx - W * 0.4, cy - H * 0.3); }
    if (sk.hud === 'geiger') { x.font = `${Math.round(fs * 0.7)}px monospace`; x.fillText('mSv ' + (2 + Math.abs(Math.sin(t * 7)) * 3).toFixed(2), cx - W * 0.4, cy - H * 0.3); }
    if (sk.hud === 'depth') { x.font = `${Math.round(fs * 0.7)}px monospace`; x.fillText('DEPTH ' + (12 + Math.abs(Math.sin(t * 0.7)) * 40).toFixed(1) + 'm', cx - W * 0.4, cy - H * 0.3); }
    if (sk.hud === 'toy') { x.font = `bold ${Math.round(fs * 0.8)}px sans-serif`; x.fillText('READY!', cx - W * 0.38, cy - H * 0.28); }
    for (let i = -4; i <= 4; i++) { const yy = cy + i * H * 0.07; x.fillRect(cx - W * 0.45, yy, i ? 5 : 10, 1.5); x.fillRect(cx + W * 0.45 - (i ? 5 : 10), yy, i ? 5 : 10, 1.5); }   // elevation ticks
    x.shadowBlur = 0; x.restore();
    // housing details: lock LED, ammo pips, side arrows, screws, maker text
    const led = (Math.floor(t * 2.5) % 2) ? 1 : 0.35; x.fillStyle = `rgba(255,40,30,${led})`; x.shadowColor = '#ff2a20'; x.shadowBlur = 12 * led; x.beginPath(); x.arc(cx - W * 0.06, cy - H / 2 - F * 0.5, F * 0.32, 0, 7); x.fill(); x.shadowBlur = 0;
    const mag = st.mag || 1, am = Math.max(0, st.ammo ?? mag); for (let i = 0; i < Math.min(mag, 12); i++) { x.fillStyle = i < am ? sk.glow : 'rgba(0,0,0,0.5)'; x.fillRect(cx + W * 0.06 + i * F * 0.5, cy - H / 2 - F * 0.7, F * 0.35, F * 0.4); }
    x.fillStyle = 'rgba(240,240,240,0.85)'; for (const sg of [-1, 1]) { x.beginPath(); x.moveTo(cx + sg * (W / 2 + F * 0.15), cy - F * 0.3); x.lineTo(cx + sg * (W / 2 + F * 0.6), cy); x.lineTo(cx + sg * (W / 2 + F * 0.15), cy + F * 0.3); x.fill(); }
    const SCR = sk.shape === 'eye' ? [[-0.28, -0.39], [0.28, -0.39], [-0.28, 0.39], [0.28, 0.39]] : sk.shape === 'round' ? [[-0.36, -0.36], [0.36, -0.36], [-0.36, 0.36], [0.36, 0.36]] : sk.shape === 'capsule' || sk.shape === 'hex' || sk.shape === 'oct' ? [[-0.25, -0.5], [0.25, -0.5], [-0.25, 0.5], [0.25, 0.5]] : sk.shape === 'shield' ? [[-0.42, -0.5], [0.42, -0.5], [-0.3, 0.42], [0.3, 0.42]] : [[-0.42, -0.5], [0.42, -0.5], [-0.42, 0.5], [0.42, 0.5]];
    for (const [sx, sy] of SCR) { const px = cx + sx * W, py = cy + sy * H + Math.sign(sy) * F * 0.5; x.fillStyle = shade(sk.trim.length === 7 ? sk.trim : '#333333', 1.6); x.beginPath(); x.arc(px, py, F * 0.2, 0, 7); x.fill(); x.strokeStyle = 'rgba(0,0,0,0.6)'; x.lineWidth = 1; x.beginPath(); x.moveTo(px - F * 0.14, py); x.lineTo(px + F * 0.14, py); x.stroke(); }
    x.font = `bold ${Math.round(F * 0.5)}px sans-serif`; x.fillStyle = 'rgba(245,245,245,0.9)'; const bw = x.measureText(sk.brand).width; x.fillText(sk.brand, cx - bw / 2, cy + H / 2 + F * 0.78);
    x.globalAlpha = 1; }
  // st: { style, ads, col, lenses, cam, off:[px,py] (sight's screen offset from centre = sway), scoped }
  function update(st) {
    x.setTransform(dpr, 0, 0, dpr, 0, 0); x.clearRect(0, 0, w, h); if (!st || st.ads < 0.02) return;
    const s = Math.max(0.8, h / 1080);
    if (st.style === 'rls') { if (st.ads > 0.35) rls(st, Math.min(1, (st.ads - 0.35) / 0.55), performance.now() / 1000); return; }
    if (st.style === 'tube') { if (st.scoped) drawTube(x, w, h, [st.off[0] * 1.8, st.off[1] * 1.8], Math.min(1, (st.ads - 0.85) / 0.1), scopeSkin(st.g, st.label, st.cls, st.gcol), st, performance.now() / 1000); return; }
    if (st.style === 'scope' || st.style === 'screen' || st.style === 'mil' || st.style === 'os') { if (st.scoped) { const o = [st.off[0] * 1.8, st.off[1] * 1.8], al = Math.min(1, (st.ads - 0.85) / 0.1);
      if (st.style === 'os') osScope(o, al, performance.now() / 1000, st); else if (st.style === 'screen') screen(o, al, performance.now() / 1000); else if (st.style === 'mil') mil(o, al); else scope(o, al); } return; }
    // ADS vignette (all sights, irons included): edges darken a little to focus the eye
    const vg = x.createRadialGradient(w / 2, h / 2, Math.min(w, h) * 0.3, w / 2, h / 2, Math.max(w, h) * 0.75); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, `rgba(0,0,0,${0.42 * st.ads})`);
    x.fillStyle = vg; x.fillRect(0, 0, w, h);
    if (st.style === 'win') { if (st.tun > 6) drawWindow(x, w, h, st.tc, st.tun, scopeSkin(st.g, st.label, st.cls, st.gcol), Math.min(1, (st.ads - 0.6) / 0.3));
      else if (!st.eye) reticle('holo', Math.round(w / 2) + 0.5, Math.round(h / 2) + 0.5, s, st.gcol || st.col, Math.max(0, Math.min(1, (st.ads - 0.45) / 0.4)));   // clean open frame: ring + dot in the gun's own light colour
      return; }
    if (st.tun > 6) {   // sight window: thin optic rim where the viewmodel is cut away, then a reticle (the modelled post / dot is inside the cut)
      const [tx, ty] = st.tc, R = st.tun; x.lineWidth = 3 * s; x.strokeStyle = 'rgba(12,14,16,0.85)'; x.beginPath(); x.arc(tx, ty, R, 0, 7); x.stroke();
      x.lineWidth = 1 * s; x.strokeStyle = 'rgba(190,200,210,0.35)'; x.beginPath(); x.arc(tx, ty, R - 2 * s, 0, 7); x.stroke();
      if (st.style === 'irons' || st.style === 'own') { reticle(st.style === 'irons' ? 'post' : 'dot', Math.round(w / 2) + 0.5, Math.round(h / 2) + 0.5, s, st.col || 0xff3a28, Math.min(1, R / 20)); return; } }
    if (st.style === 'irons' || st.style === 'own') return;   // irons: the front post is the sight; 'own': the optic's modelled reticle is already centred
    const a = Math.max(0, Math.min(1, (st.ads - 0.45) / 0.4)); if (a <= 0) return;
    const poly = st.lenses && st.lenses.length ? lensPoly(st.lenses, st.cam) : null;
    if (st.style === 'plate') { if (!poly) return;   // slim clear glass plate (pill): lit edge, faint tint, small aiming mark that lives on the glass
      const xs = poly.map((p) => p[0]), ys = poly.map((p) => p[1]), x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys), W = x1 - x0, col = st.gcol || 0x8cf4ff; if (W < 4) return;
      x.save(); x.globalAlpha = a; x.beginPath(); x.roundRect(x0, y0, W, y1 - y0, W / 2); x.fillStyle = 'rgba(190,232,255,0.10)'; x.fill(); x.lineWidth = 3.2 * s; x.strokeStyle = 'rgba(20,28,34,0.55)'; x.stroke(); x.lineWidth = 1.5 * s; x.strokeStyle = 'rgba(232,248,255,0.95)'; x.stroke(); x.clip();
      const cx = Math.round(w / 2) + 0.5, cy = Math.round(h / 2) + 0.5, r = W * 0.3; glowStroke(col, 1, 1.4 * s, (halo) => { circ(cx, cy, r); x.stroke(); circ(cx, cy, (halo ? 3.4 : 1.7) * s); x.fill(); for (const d of [-1, 1]) { x.beginPath(); x.moveTo(cx, cy + d * r); x.lineTo(cx, cy + d * r * 1.5); x.stroke(); } }); x.restore(); return; }
    x.save();
    if (poly) { x.beginPath(); poly.forEach(([px, py], i) => (i ? x.lineTo(px, py) : x.moveTo(px, py))); x.closePath(); x.clip();
      const gl = x.createLinearGradient(0, h * 0.3, w, h * 0.7); gl.addColorStop(0, 'rgba(160,210,255,0.06)'); gl.addColorStop(0.45, 'rgba(255,255,255,0.0)'); gl.addColorStop(0.5, 'rgba(255,255,255,0.05)'); gl.addColorStop(0.55, 'rgba(255,255,255,0.0)');
      x.fillStyle = gl; x.globalAlpha = a; x.fillRect(0, 0, w, h); x.globalAlpha = 1; }   // lens tint + soft glint band
    reticle(st.style, Math.round(w / 2) + 0.5, Math.round(h / 2) + 0.5, s, st.col, a);
    x.restore(); }
  return { update, canvas: c };
}
