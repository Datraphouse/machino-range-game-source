// Dynamic per-weapon crosshair (AAA pattern: Destiny / CoD / Apex / Halo).
// - Reticle SHAPE per weapon archetype (every gun in the range resolves to one):
//     auto rifles / pulse / carbines / battle = 4 ticks + dot, SMG = wide 4 ticks, LMG = heavy ticks, marksman = dot + 3 short ticks,
//     sniper (hip) = dot + thin ring, shotgun = spread ring with 4 notches, hand cannon / sidearm = chevron, launcher = arc + drop ladder,
//     fusion / charge / energy beam = corner brackets that squeeze in while charging.
// - The gap is the real accuracy state: opens with move speed, airborne, per-shot bloom (decays), tightens when crouched.
// - Hip reticle fades out while aiming down sights (the gun's own sight / optic / scope is the reticle then); hit markers stay.
// - Target highlight: the reticle turns red while it sits on a target. Hit marker: white body / yellow precision, pops and fades.
// - Reload: thin progress ring around the reticle. Low ammo (<= 25%): the centre dot turns amber.
// - White lines with a dark outline so they read on bright and dark backgrounds. Hidden while sprinting.
const ARCH = {   // weapon id -> archetype (base guns, series 2/3, Uncommon, Rare)
  pistol: 'sidearm', revolver: 'hcannon', rifle: 'ar', shotgun: 'pump', sniper: 'sniper', charge: 'fusion',
  reissue: 'ar', defender: 'pump', trusted: 'launcher', peb: 'fusion', response: 'hcannon', hvr: 'hcannon', vpr: 'carbine', amr: 'sniper',
  cba: 'sidearm', ae9: 'sidearm', utr: 'hcannon', hxr: 'hcannon', cmp: 'pump', bps: 'pump', c6: 'carbine', cga: 'marksman', cgs: 'sniper',
  odr: 'ar', src: 'carbine', omn: 'smg', cgu: 'pulse', cdb: 'fusion', fam: 'fusion', lch: 'launcher', harrow: 'ar',
};
const SHAPE = { ar: 'cross', carbine: 'cross', pulse: 'cross', battle: 'cross', smg: 'cross', lmg: 'cross', marksman: 'marks', sniper: 'dot',
  pump: 'ring', hcannon: 'chevron', sidearm: 'chevron', launcher: 'launcher', fusion: 'bracket' };
// per archetype: base gap (px at 1080p), bloom per shot, max gap, bloom recovery /s, tick length, line width
const TUNE = { ar: [9, 4, 40, 10, 7, 1.6], carbine: [8, 4, 36, 11, 7, 1.6], pulse: [8, 3, 34, 9, 7, 1.6], battle: [10, 6, 42, 8, 8, 1.7],
  smg: [14, 3, 46, 14, 6, 1.5], lmg: [13, 3, 50, 6, 9, 2.0], marksman: [6, 9, 32, 6, 5, 1.5], sniper: [7, 12, 36, 5, 4, 1.4],
  pump: [34, 6, 60, 6, 4, 1.6], hcannon: [10, 9, 40, 7, 7, 1.7], sidearm: [9, 6, 34, 9, 6, 1.6], launcher: [22, 6, 50, 4, 7, 1.6], fusion: [16, 5, 44, 6, 6, 1.6] };
export function archOf(g, cfg = {}) {
  if (cfg.cls && TUNE[cfg.cls]) return cfg.cls;                    // Rare series: explicit class on the GUNS entry
  if (cfg.ucClass && TUNE[cfg.ucClass]) return cfg.ucClass;          // Uncommon series: class from fp.js UC_CLASS
  if (ARCH[g]) return ARCH[g];
  if (cfg.beam || cfg.base === 'charge') return 'fusion';
  if (cfg.pistolClass || cfg.base === 'pistol' || cfg.base === 'revolver') return 'hcannon';
  if (cfg.base === 'shotgun') return 'pump';
  return 'ar';
}
export function classOf(g, cfg) { return SHAPE[archOf(g, cfg)]; }
export function createCrosshair(el) {
  const c = el, x = c.getContext('2d'); let w = 0, h = 0, dpr = 1, bloom = 0, gap = 0, lastShot = -99, lastHit = -99, hitCrit = false, alpha = 1, adsA = 1, red = 0,
    arch = 'ar', cls = 'cross', lastG = null, swap = 1;
  function size() { dpr = Math.min(2, window.devicePixelRatio || 1); w = innerWidth; h = innerHeight; c.width = w * dpr; c.height = h * dpr; c.style.width = w + 'px'; c.style.height = h + 'px'; }
  size(); addEventListener('resize', size);
  const line = (x0, y0, x1, y1) => { x.beginPath(); x.moveTo(x0, y0); x.lineTo(x1, y1); x.stroke(); };
  function stroke(draw, col, lw) { x.lineCap = 'round'; x.lineJoin = 'round'; x.strokeStyle = 'rgba(0,0,0,0.55)'; x.fillStyle = 'rgba(0,0,0,0.55)'; x.lineWidth = lw + 2; draw(true); x.strokeStyle = col; x.fillStyle = col; x.lineWidth = lw; draw(false); }
  // extra: { ads: 0..1 smoothed ADS amount, over: crosshair on a target, ammo, mag, reload: 0..1 or -1 }
  function update(dt, S, GUNS, hidden, extra = {}) {
    const g = S.gun, cfg = (GUNS && GUNS[g]) || {}; if (g !== lastG) { arch = archOf(g, cfg); cls = SHAPE[arch]; lastG = g; swap = 0; bloom = 0; } swap = Math.min(1, swap + dt * 6);
    const [base, kick, max, rec, tick, lwB] = TUNE[arch], s = Math.max(0.7, h / 1080);
    if (S.shotAt !== lastShot) { if (S.shotAt > lastShot && S.time - S.shotAt < 0.1) bloom = Math.min(max, bloom + kick); lastShot = S.shotAt; }
    bloom = Math.max(0, bloom - dt * rec * (1 + bloom / 10));
    const spd = S.vel ? Math.hypot(S.vel.x, S.vel.z) : 0, ads = extra.ads !== undefined ? extra.ads : (S.ads ? 1 : 0);
    let want = base + Math.min(14, spd * 3) + (S.airborne ? 16 : 0) + bloom; if (S.crouch) want *= 0.72;
    if (extra.conePx !== undefined && extra.conePx > 0.5) want = Math.max(3, extra.conePx * 1080 / Math.max(1, h));   // gap = the real bullet cone
    if (cls === 'bracket' && S.charge) want *= 1 - 0.5 * Math.min(1, S.charge);          // fusion: brackets squeeze while charging
    gap += (want - gap) * Math.min(1, dt * 18);
    if (S.hitT !== undefined && S.hitT !== lastHit) { lastHit = S.hitT; hitCrit = !!S.hitCrit; }
    alpha += ((hidden || !g ? 0 : 1) - alpha) * Math.min(1, dt * 16);
    adsA += ((ads > 0.55 && S.gun !== 'fbe' ? 0 : 1) - adsA) * Math.min(1, dt * 20);                        // the sight takes over in ADS
    red += ((extra.over ? 1 : 0) - red) * Math.min(1, dt * 20);
    x.setTransform(dpr, 0, 0, dpr, 0, 0); x.clearRect(0, 0, w, h);
    const cx = Math.round(w / 2) + 0.5, cy = Math.round(h / 2) + 0.5, G = gap * s * (0.6 + 0.4 * swap), L = tick * s, A = alpha * adsA;
    const R = Math.round(255), GG = Math.round(255 - 190 * red), B = Math.round(255 - 200 * red), col = `rgba(${R},${GG},${B},${0.92 * A})`;
    const low = extra.mag > 1 && extra.ammo !== undefined && extra.ammo <= Math.ceil(extra.mag * 0.25), dotCol = low ? `rgba(255,190,60,${0.95 * A})` : col;
    if (A > 0.02) {
      stroke((o) => {
        const dot = (r) => { x.save(); if (!o) x.fillStyle = dotCol; x.beginPath(); x.arc(cx, cy, r + (o ? 1 : 0), 0, 7); x.fill(); x.restore(); };
        if (cls === 'cross') { line(cx - G - L, cy, cx - G, cy); line(cx + G, cy, cx + G + L, cy); line(cx, cy - G - L, cx, cy - G); line(cx, cy + G, cx, cy + G + L); dot(1.2 * s); }
        else if (cls === 'ring') { x.beginPath(); x.arc(cx, cy, G, 0, 7); x.stroke(); for (const a of [0, 1, 2, 3]) { const an = a * Math.PI / 2 + Math.PI / 4; line(cx + Math.cos(an) * (G - 3 * s), cy + Math.sin(an) * (G - 3 * s), cx + Math.cos(an) * (G + L), cy + Math.sin(an) * (G + L)); } dot(1.4 * s); }
        else if (cls === 'dot') { dot(1.8 * s); x.beginPath(); x.arc(cx, cy, G + 6 * s, 0, 7); x.stroke(); }
        else if (cls === 'marks') { dot(1.5 * s); line(cx - G - L, cy, cx - G, cy); line(cx + G, cy, cx + G + L, cy); line(cx, cy + G, cx, cy + G + L); }
        else if (cls === 'chevron') { const d = G * 0.9, L = tick * s * 1.5; line(cx - d - L, cy + d * 0.6 + L * 0.5, cx - d, cy + d * 0.6); line(cx + d + L, cy + d * 0.6 + L * 0.5, cx + d, cy + d * 0.6); line(cx, cy + G, cx, cy + G + L); dot(1.2 * s); }
        else if (cls === 'launcher') { x.beginPath(); x.arc(cx, cy, G, Math.PI * 1.1, Math.PI * 1.9); x.stroke(); x.beginPath(); x.arc(cx, cy, G, Math.PI * 0.1, Math.PI * 0.9); x.stroke();
          for (let i = 1; i <= 3; i++) line(cx - (8 - i * 1.5) * s, cy + G + i * 7 * s, cx + (8 - i * 1.5) * s, cy + G + i * 7 * s); dot(1.4 * s); }
        else { const b = G, k = L; for (const [sx, sy] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { x.beginPath(); x.moveTo(cx + sx * b, cy + sy * (b - k)); x.lineTo(cx + sx * b, cy + sy * b); x.lineTo(cx + sx * (b - k), cy + sy * b); x.stroke(); } dot(1.2 * s); }
      }, col, lwB * s);
      if (extra.reload >= 0 && extra.reload < 1) {                                       // reload progress ring
        const rr = Math.max(G + L + 8 * s, 22 * s);
        stroke(() => { x.beginPath(); x.arc(cx, cy, rr, -Math.PI / 2, -Math.PI / 2 + extra.reload * Math.PI * 2); x.stroke(); }, `rgba(255,255,255,${0.8 * A})`, 2 * s);
      }
    }
    const ht = S.time - lastHit;
    if (alpha > 0.02 && ht >= 0 && ht < 0.22) { const k = (1 - ht / 0.22) * alpha, pop = 1 + 0.35 * Math.max(0, 1 - ht / 0.06), r0 = 5 * s * pop, r1 = (hitCrit ? 13 : 11) * s * pop, hc = hitCrit ? `rgba(255,214,64,${k})` : `rgba(255,255,255,${k})`;
      stroke(() => { for (const [sx, sy] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) line(cx + sx * r0, cy + sy * r0, cx + sx * r1, cy + sy * r1); }, hc, (hitCrit ? 2.4 : 2) * s); }
  }
  return { update, archOf };
}
