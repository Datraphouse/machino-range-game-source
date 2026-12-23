// Per-gun optics (Armor Wars): which guns carry a real tube scope / reflex box / irons (measured from every GLB's Optic|Scope|Sight
// nodes: [type t|r|i, length, height, width] mm), and a unique scope skin per gun built from its own theme (name keywords + glow colour
// + class): housing + trim colours, lens tint, window shape, reticle family, rim ornament, maker line. Drawn by sights.js:
//  - tube scopes: full-screen scope picture (the 3D tube is hidden, so it can never block the view)
//  - reflex / holo boxes: the whole optic housing is cut out of the viewmodel and this frame + reticle is drawn in its place.
export const OPTK = {"abc":["t",172,91,80],"abd":["r",134,68,56],"ae9":["r",64,34,33],"amr":["t",431,186,136],"ana":["r",142,69,40],"aru":["r",99,62,48],"asg":["t",151,77,62],"asm":["r",104,48,52],"asr":["t",299,97,78],"azz":["r",81,55,24],"b11":["i",497,82,20],"bab":["r",137,67,53],"bcb":["r",88,197,40],"bct":["i",52,19,28],"bdg":["r",127,95,49],"bdl":["r",69,162,32],"bhn":["r",86,39,38],"bjx":["r",108,53,42],"bkc":["i",520,56,40],"bls":["i",22,8,12],"bmx":["r",54,40,28],"bnm":["t",206,92,72],"bok":["r",80,80,73],"bps":["r",87,39,30],"brb":["i",708,48,18],"bzg":["r",139,58,50],"c45":["r",103,55,28],"c6":["t",173,64,46],"cdb":["i",473,52,18],"cga":["r",132,80,54],"cgs":["t",457,84,60],"charge":["r",62,40,28],"cif":["i",308,18,29],"ckm":["r",39,38,20],"clm":["r",111,69,46],"cmp":["i",620,48,18],"cob":["r",616,53,32],"cpk":["i",10,18,7],"crs":["r",149,43,42],"csw":["i",268,10,18],"cyc":["r",135,38,27],"dby":["r",80,49,40],"ddg":["t",282,84,78],"ddo":["r",90,44,28],"dgm":["i",251,7,14],"dgs":["i",494,58,34],"dio":["r",100,68,43],"djd":["r",139,73,36],"dkh":["t",400,97,54],"dlt":["t",150,66,66],"dmf":["r",97,39,39],"dnd":["t",166,68,44],"dog":["r",107,29,36],"dsh":["r",116,59,59],"dyb":["r",108,59,29],"eac":["r",121,61,55],"elk":["r",102,54,54],"ezm":["r",103,83,47],"fac":["r",121,61,55],"fal":["t",229,85,80],"fam":["r",130,54,45],"fen":["r",65,36,22],"fex":["r",110,63,45],"fng":["t",164,73,64],"fou":["r",102,57,27],"ftl":["r",114,81,81],"fwk":["i",107,18,32],"gdn":["r",67,28,26],"gig":["r",91,56,31],"grd":["r",87,42,38],"gry":["r",137,46,40],"gsx":["t",431,130,103],"gti":["r",58,27,26],"hak":["r",111,50,40],"harrow":["r",127,73,55],"hgg":["r",145,85,85],"hgl":["r",77,32,30],"hhr":["r",75,42,34],"icn":["r",45,60,30],"imc":["r",69,50,18],"irb":["t",341,95,94],"jir":["r",64,41,26],"jjr":["r",103,74,68],"jkg":["r",118,53,36],"jsm":["r",169,24,20],"ked":["r",96,58,50],"kgk":["t",192,87,102],"kgp":["r",62,42,22],"knm":["r",86,79,93],"lbs":["r",30,54,14],"lbt":["r",121,38,20],"lcf":["t",470,147,58],"lch":["t",444,148,122],"lhu":["i",187,6,14],"lkc":["r",129,78,27],"lmu":["i",136,73,52],"lnh":["t",201,58,45],"lot":["r",99,38,24],"lsw":["r",96,44,32],"ltl":["r",123,64,71],"ltm":["r",93,59,28],"mag":["r",131,75,52],"mam":["r",100,48,33],"mbz":["r",61,37,36],"mdw":["r",66,53,65],"mgc":["i",216,18,24],"mgj":["i",142,60,21],"mlw":["r",149,46,32],"mmv":["t",218,70,67],"mna":["r",57,31,30],"mse":["r",108,46,32],"mtd":["i",364,64,22],"mxs":["r",120,59,48],"nby":["t",378,139,72],"nhk":["t",228,45,44],"nmg":["i",137,31,20],"nob":["i",271,53,18],"odr":["r",104,140,167],"ofb":["r",37,21,18],"ol2":["r",66,65,46],"omn":["r",52,38,30],"ops":["t",413,93,88],"otb":["r",96,33,24],"ots":["t",177,64,60],"pain":["r",43,39,38],"pcm":["r",58,23,18],"peb":["t",291,211,63],"ped":["r",71,33,27],"pistol":["i",1,13,23],"pkh":["i",10,15,8],"pnk":["t",399,126,74],"prd":["t",230,154,38],"pru":["r",120,62,48],"ptb":["r",127,77,40],"ptl":["r",140,70,34],"rat":["r",125,54,35],"rbz":["r",128,76,53],"reissue":["t",189,97,63],"revolver":["r",58,49,28],"rew":["r",77,35,28],"rifle":["t",226,87,39],"rk3":["t",208,90,47],"rwb":["r",144,76,49],"ryu":["r",87,136,36],"sam":["r",63,31,32],"sgf":["r",42,33,28],"shotgun":["r",277,63,35],"shi":["r",99,43,30],"sht":["r",99,43,30],"six":["r",109,64,54],"skm":["t",183,73,171],"slj":["t",203,69,55],"smx":["t",170,80,60],"sniper":["t",274,69,64],"snp":["t",375,60,46],"spz":["r",59,36,25],"src":["r",130,84,50],"tgm":["r",113,60,24],"thc":["t",157,164,54],"tim":["r",97,53,42],"tkd":["r",90,42,35],"tmk":["r",95,51,32],"tok":["t",264,135,66],"trusted":["r",133,141,63],"trw":["t",177,57,56],"ttr":["t",563,137,56],"ttt":["r",101,73,44],"upc":["r",128,28,44],"vgd":["r",59,32,32],"vld":["r",76,44,36],"vov":["i",34,17,22],"vpr":["r",60,40,34],"vsp":["t",383,89,73],"wdc":["r",105,56,44],"wdm":["t",230,85,64],"wkb":["r",61,34,32],"wke":["r",120,55,34],"wkl":["t",233,72,81],"wmc":["r",46,27,30],"wnf":["r",123,62,57],"xrr":["r",144,43,48],"ykz":["t",241,65,62]};
const THEMES = [   // matched against the gun's label (name + descriptor), whole words, first hit wins
  [/\bsouldrainer\b/i, 'soul'],
  [/\bspeedster\b/i, 'volt'],
  [/\bsungun\b/i, 'dawn'],
  [/\b(arcane|rune|runic|mystic|magic|witch|hex|occult|spell)/i, 'arcane'],
  [/\b(holy|saint|hallelujah|divine|angel|radiant|light)\b/i, 'gold'],
  [/\b(flame|fire|magma|blaz\w*|burn\w*|sun\w*|red hot|inferno|ember|volcanic|lava|solar)/i, 'fire'],
  [/\b(void|dark|death|black|reaper|soul\w*|shadow|night\w*|crow|sleep\w*|grave|vile|doom)/i, 'void'],
  [/\b(cryo|cold|frost|ice|glacier|freez\w*)/i, 'ice'],
  [/\b(arc|electr\w*|thunder\w*|lightning|shock\w*|static|volt|tesla|spark|dyna\w*|trace|railgun|pulse)\b/i, 'arc'],
  [/\b(serpent|dragon\w*|jade|viper|snake|camo|medal)/i, 'serpent'],
  [/\b(gold\w*|gild\w*|king\w*|crown|allmighty|royal|treasure|lion\w*|engraved|liberty|american)/i, 'gold'],
  [/\b(star\w*|astral|celestial|crystal|cosmic|god\w*|galax\w*|planet\w*|wonder\w*|moon)/i, 'star'],
  [/\b(cyber|malware|digital|virus|proto\w*|engine|accelerat\w*|chrono|time|transist\w*|speed\w*|slot|range)/i, 'tech'],
  [/\b(toxic|rad\w*|nuke|acid|plague|boom\w*|graffiti)/i, 'toxic'],
  [/\b(blood\w*|massacre|hunt\w*|kill\w*|slay\w*|bear\w*|rat|hyena|bayonet|reaper)/i, 'blood'],
];
const HUE = (c) => { const r = (c >> 16 & 255) / 255, g = (c >> 8 & 255) / 255, b = (c & 255) / 255, mx = Math.max(r, g, b), mn = Math.min(r, g, b); if (mx - mn < 0.12) return 'mil';
  let h = mx === r ? ((g - b) / (mx - mn)) % 6 : mx === g ? (b - r) / (mx - mn) + 2 : (r - g) / (mx - mn) + 4; h = (h * 60 + 360) % 360;
  return h < 15 || h >= 345 ? 'blood' : h < 40 ? 'fire' : h < 65 ? 'gold' : h < 150 ? 'toxic' : h < 200 ? 'arc' : h < 240 ? 'ice' : h < 290 ? 'star' : 'void'; };
const TH = {   // housing
  arcane: { rim: '#130f1c', trim: '#9a7ae0', glow: '#c090ff', tint: [150, 110, 255, 0.10], ret: ['eye', 'diamond', 'star', 'circle'], orn: 'runes', shp: ['round', 'oct', 'eye'] },   // housing, trim, glow (reticle), lens tint, reticle families, ornament, window shapes
  dawn: { rim: '#17171a', trim: '#b08a48', glow: '#ffa030', tint: [255, 170, 60, 0.07], ret: ['sun'], orn: 'runes', shp: ['oct'] },
  volt: { rim: '#1a1d22', trim: '#8a9098', glow: '#30e8ff', tint: [40, 210, 235, 0.12], ret: ['star'], orn: 'zigzag', shp: ['oct'] },
  soul: { rim: '#17132a', trim: '#b08a48', glow: '#18e080', tint: [30, 220, 130, 0.09], ret: ['eye'], orn: 'smoke', shp: ['round'] },
  fire: { rim: '#2a1610', trim: '#c86a20', glow: '#ff8a2a', tint: [255, 120, 40, 0.10], ret: ['flame', 'chevron', 'sun', 'horseshoe'], orn: 'flames', shp: ['round', 'shield', 'oct'] },
  void: { rim: '#0c0a12', trim: '#5a3c8a', glow: '#b070ff', tint: [90, 40, 160, 0.12], ret: ['eye', 'fang', 'diamond', 'gapcross'], orn: 'smoke', shp: ['round', 'eye', 'hex'] },
  arc: { rim: '#10161e', trim: '#3aa0d8', glow: '#5ee8ff', tint: [60, 180, 255, 0.10], ret: ['bolt', 'bracket', 'circle', 'tri'], orn: 'zigzag', shp: ['hex', 'round', 'rrect'] },
  ice: { rim: '#1a2630', trim: '#a8d8f0', glow: '#9ef0ff', tint: [150, 220, 255, 0.13], ret: ['diamond', 'star', 'circle', 'tri'], orn: 'shards', shp: ['hex', 'round', 'oct'] },
  serpent: { rim: '#18201a', trim: '#c8a24a', glow: '#40ff80', tint: [60, 200, 100, 0.09], ret: ['fang', 'horseshoe', 'chevron', 'diamond'], orn: 'scales', shp: ['round', 'eye', 'shield'] },
  gold: { rim: '#2a2016', trim: '#e0b860', glow: '#ffd070', tint: [255, 220, 140, 0.08], ret: ['crown', 'vine', 'circle', 'duplex'], orn: 'scroll', shp: ['round', 'shield', 'oct'] },
  star: { rim: '#121426', trim: '#a8a0e0', glow: '#c0b0ff', tint: [150, 130, 255, 0.10], ret: ['star', 'circle', 'diamond', 'sun'], orn: 'stars', shp: ['round', 'hex', 'oct'] },
  tech: { rim: '#101414', trim: '#40d0a0', glow: '#50ffb0', tint: [40, 255, 160, 0.08], ret: ['bracket', 'gapcross', 'tri', 'mildot'], orn: 'hud', shp: ['rrect', 'hex', 'oct'] },
  toxic: { rim: '#16180c', trim: '#a0c030', glow: '#b0ff30', tint: [160, 255, 40, 0.11], ret: ['circle', 'tri', 'bracket', 'horseshoe'], orn: 'drips', shp: ['round', 'hex', 'rrect'] },
  blood: { rim: '#1a0c0c', trim: '#a02424', glow: '#ff3a30', tint: [255, 60, 50, 0.08], ret: ['fang', 'chevron', 'duplex', 'gapcross'], orn: 'teeth', shp: ['round', 'shield', 'oct'] },
  mil: { rim: '#1a1c18', trim: '#6a6c58', glow: '#ff4a30', tint: [200, 230, 255, 0.06], ret: ['duplex', 'mildot', 'chevron', 'horseshoe'], orn: 'turret', shp: ['round', 'rrect', 'oct'] },
};
const hash = (s) => { let h = 2166136261; for (const c of s) h = Math.imul(h ^ c.charCodeAt(0), 16777619); return h >>> 0; };
const hex = (n) => '#' + (n >>> 0).toString(16).padStart(6, '0').slice(-6);
const SK = {}, BOXY = { c6: 'round', cgs: 'round', omn: 'rrect', vpr: 'rrect', fam: 'rrect', aru: 'rrect', hak: 'round', ol2: 'rrect', dio: 'rrect', grd: 'rrect', fen: 'rrect', clm: 'rrect', dnd: 'round', twl: 'rrect', jjr: 'rrect' }, PLAIN = { c6: 'mildot', cgs: 'mildot', omn: 'mildot', vpr: 'mildot', fam: 'chevron', aru: 'mildot', hak: 'duplex', ol2: 'chevron', dio: 'mildot', grd: 'chevron', fen: 'duplex', clm: 'duplex', dnd: 'mildot', twl: 'chevron', jjr: 'chevron' };   // rebuilt guns with a real square window
export function scopeSkin(g, label = '', cls = '', gcol) {
  if (SK[g]) return SK[g];
  let th = null; for (const [re, t] of THEMES) if (re.test(label)) { th = t; break; }
  if (PLAIN[g]) th = 'mil'; if (!th) th = gcol != null ? HUE(gcol) : 'mil';
  const T = TH[th], h = hash(g), pick = (a, k) => a[(h >>> k) % a.length];
  const glow = gcol != null ? hex(gcol) : T.glow;
  const name = (label.split(/\s+[—-]\s+/)[0] || g).toUpperCase();
  const zoomTxt = ['3x', '4x', '6x', '2.5x', '5x'][(h >>> 3) % 5];
  return (SK[g] = { g, th, rim: T.rim, trim: T.trim, glow, tint: T.tint, ret: PLAIN[g] || pick(T.ret, 5), ret2: pick(T.ret, 9), orn: T.orn, shape: BOXY[g] || pick(T.shp, 13),
    brand: name, code: name.replace(/[^A-Z0-9]/g, '').slice(0, 3) + '-' + ((h >>> 7) % 90 + 10) + ' ' + zoomTxt, seed: h, ticks: 24 + (h >>> 11) % 4 * 12 });
}
const rgba = (c, a) => { const n = parseInt(c.slice(1), 16); return `rgba(${n >> 16 & 255},${n >> 8 & 255},${n & 255},${a})`; };
function shapePath(x, sh, cx, cy, R, keep) {   // lens window outline (keep = add as a sub-path to the current path)
  if (!keep) x.beginPath();
  if (sh === 'round') { x.moveTo(cx + R, cy); x.arc(cx, cy, R, 0, Math.PI * 2); }
  else if (sh === 'hex' || sh === 'oct') { const n = sh === 'hex' ? 6 : 8, a0 = sh === 'hex' ? 0 : Math.PI / 8; for (let i = 0; i <= n; i++) { const a = a0 + i * Math.PI * 2 / n; x[i ? 'lineTo' : 'moveTo'](cx + R * Math.cos(a), cy + R * Math.sin(a)); } }
  else if (sh === 'rrect') x.roundRect(cx - R * 1.1, cy - R * 0.78, R * 2.2, R * 1.56, R * 0.18);
  else if (sh === 'shield') { x.moveTo(cx - R, cy - R * 0.8); x.lineTo(cx + R, cy - R * 0.8); x.lineTo(cx + R * 0.92, cy + R * 0.2); x.quadraticCurveTo(cx + R * 0.6, cy + R * 0.85, cx, cy + R); x.quadraticCurveTo(cx - R * 0.6, cy + R * 0.85, cx - R * 0.92, cy + R * 0.2); x.closePath(); }
  else if (sh === 'eye') { x.moveTo(cx - R * 1.15, cy); x.quadraticCurveTo(cx, cy - R * 1.35, cx + R * 1.15, cy); x.quadraticCurveTo(cx, cy + R * 1.35, cx - R * 1.15, cy); x.closePath(); }
}
// reticle families (centre = true aim point). col = illuminated colour, ink = etched dark lines
export function reticle(x, kind, cx, cy, R, col, ink = 'rgba(6,6,8,0.95)') {
  const L = (a, b, c, d) => { x.beginPath(); x.moveTo(a, b); x.lineTo(c, d); x.stroke(); }, C = (r) => { x.beginPath(); x.arc(cx, cy, r, 0, 7); };
  const glowOn = () => { x.strokeStyle = col; x.fillStyle = col; x.shadowColor = col; x.shadowBlur = Math.max(4, R * 0.03); }, glowOff = () => { x.shadowBlur = 0; };
  x.lineCap = 'round'; x.strokeStyle = ink; x.fillStyle = ink; const t = Math.max(1.2, R * 0.006), T = Math.max(3, R * 0.022);
  switch (kind) {
    case 'duplex': x.lineWidth = T; L(cx - R, cy, cx - R * 0.35, cy); L(cx + R * 0.35, cy, cx + R, cy); L(cx, cy + R * 0.35, cx, cy + R); L(cx, cy - R, cx, cy - R * 0.35); x.lineWidth = t; L(cx - R * 0.35, cy, cx + R * 0.35, cy); L(cx, cy - R * 0.35, cx, cy + R * 0.35); glowOn(); C(R * 0.012 + 1.5); x.fill(); break;
    case 'mildot': x.lineWidth = t; L(cx - R, cy, cx + R, cy); L(cx, cy - R, cx, cy + R); for (let i = 1; i <= 6; i++) for (const s of [-1, 1]) { x.beginPath(); x.arc(cx + s * i * R * 0.1, cy, R * 0.008 + 1, 0, 7); x.fill(); x.beginPath(); x.arc(cx, cy + s * i * R * 0.1, R * 0.008 + 1, 0, 7); x.fill(); } glowOn(); C(2); x.fill(); break;
    case 'chevron': x.lineWidth = T * 0.8; L(cx - R, cy, cx - R * 0.3, cy); L(cx + R * 0.3, cy, cx + R, cy); L(cx, cy + R * 0.3, cx, cy + R); glowOn(); x.lineWidth = Math.max(2, R * 0.01); x.beginPath(); x.moveTo(cx - R * 0.05, cy + R * 0.05); x.lineTo(cx, cy); x.lineTo(cx + R * 0.05, cy + R * 0.05); x.stroke(); for (let i = 1; i <= 4; i++) L(cx - R * (0.06 - i * 0.01), cy + R * (0.08 + i * 0.05), cx + R * (0.06 - i * 0.01), cy + R * (0.08 + i * 0.05)); break;
    case 'horseshoe': glowOn(); x.lineWidth = Math.max(2, R * 0.009); x.beginPath(); x.arc(cx, cy, R * 0.16, -Math.PI * 0.25, Math.PI * 1.25, true); x.stroke(); C(R * 0.012 + 1.5); x.fill(); x.strokeStyle = ink; x.shadowBlur = 0; x.lineWidth = t; L(cx - R, cy, cx - R * 0.5, cy); L(cx + R * 0.5, cy, cx + R, cy); L(cx, cy + R * 0.5, cx, cy + R); break;
    case 'circle': x.lineWidth = t; L(cx - R, cy, cx - R * 0.42, cy); L(cx + R * 0.42, cy, cx + R, cy); L(cx, cy - R, cx, cy - R * 0.42); L(cx, cy + R * 0.42, cx, cy + R); glowOn(); x.lineWidth = Math.max(1.6, R * 0.007); C(R * 0.3); x.stroke(); C(R * 0.1); x.stroke(); C(R * 0.01 + 1.4); x.fill(); break;
    case 'tri': x.lineWidth = t; L(cx - R, cy, cx - R * 0.25, cy); L(cx + R * 0.25, cy, cx + R, cy); glowOn(); x.lineWidth = Math.max(1.8, R * 0.008); x.beginPath(); for (let i = 0; i <= 3; i++) { const a = -Math.PI / 2 + i * Math.PI * 2 / 3; x[i ? 'lineTo' : 'moveTo'](cx + R * 0.09 * Math.cos(a), cy + R * 0.09 * Math.sin(a) + R * 0.03); } x.stroke(); C(1.6); x.fill(); break;
    case 'gapcross': glowOn(); x.lineWidth = Math.max(1.6, R * 0.008); for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) L(cx + a * R * 0.05, cy + b * R * 0.05, cx + a * R * 0.22, cy + b * R * 0.22); x.strokeStyle = ink; x.shadowBlur = 0; x.lineWidth = T * 0.7; for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) L(cx + a * R * 0.45, cy + b * R * 0.45, cx + a * R, cy + b * R); break;
    case 'bracket': glowOn(); x.lineWidth = Math.max(1.8, R * 0.008); const k = R * 0.2, m = R * 0.07; for (const [a, b] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { L(cx + a * k, cy + b * k, cx + a * (k - m), cy + b * k); L(cx + a * k, cy + b * k, cx + a * k, cy + b * (k - m)); } C(1.8); x.fill(); L(cx - R * 0.06, cy, cx - R * 0.02, cy); L(cx + R * 0.02, cy, cx + R * 0.06, cy); break;
    case 'diamond': x.lineWidth = t; L(cx - R, cy, cx - R * 0.3, cy); L(cx + R * 0.3, cy, cx + R, cy); L(cx, cy + R * 0.3, cx, cy + R); L(cx, cy - R, cx, cy - R * 0.3); glowOn(); x.lineWidth = Math.max(1.6, R * 0.007); x.beginPath(); x.moveTo(cx, cy - R * 0.1); x.lineTo(cx + R * 0.07, cy); x.lineTo(cx, cy + R * 0.1); x.lineTo(cx - R * 0.07, cy); x.closePath(); x.stroke(); C(1.5); x.fill(); break;
    case 'flame': x.lineWidth = t; L(cx - R, cy, cx - R * 0.35, cy); L(cx + R * 0.35, cy, cx + R, cy); L(cx, cy + R * 0.35, cx, cy + R); glowOn(); x.lineWidth = Math.max(1.6, R * 0.007); x.beginPath(); for (let i = 0; i <= 48; i++) { const a = i / 48 * Math.PI * 2, rr = R * (0.13 + 0.035 * Math.max(0, Math.sin(a * 6 - Math.PI / 2))); x[i ? 'lineTo' : 'moveTo'](cx + rr * Math.cos(a), cy + rr * Math.sin(a)); } x.stroke(); C(R * 0.01 + 1.5); x.fill(); break;
    case 'sun': glowOn(); x.lineWidth = Math.max(1.5, R * 0.006); C(R * 0.07); x.stroke(); for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; L(cx + R * 0.1 * Math.cos(a), cy + R * 0.1 * Math.sin(a), cx + R * (i % 3 ? 0.15 : 0.22) * Math.cos(a), cy + R * (i % 3 ? 0.15 : 0.22) * Math.sin(a)); } C(1.6); x.fill(); x.strokeStyle = ink; x.shadowBlur = 0; x.lineWidth = t; L(cx - R, cy, cx - R * 0.4, cy); L(cx + R * 0.4, cy, cx + R, cy); break;
    case 'star': glowOn(); x.lineWidth = Math.max(1.4, R * 0.006); x.beginPath(); for (let i = 0; i <= 8; i++) { const a = -Math.PI / 2 + i * Math.PI / 4, rr = i % 2 ? R * 0.04 : R * 0.16; x[i ? 'lineTo' : 'moveTo'](cx + rr * Math.cos(a), cy + rr * Math.sin(a)); } x.stroke(); C(R * 0.24); x.globalAlpha *= 0.6; x.stroke(); x.globalAlpha /= 0.6; C(1.5); x.fill(); break;
    case 'eye': glowOn(); x.lineWidth = Math.max(1.6, R * 0.007); x.beginPath(); x.moveTo(cx - R * 0.2, cy); x.quadraticCurveTo(cx, cy - R * 0.16, cx + R * 0.2, cy); x.quadraticCurveTo(cx, cy + R * 0.16, cx - R * 0.2, cy); x.stroke(); C(R * 0.05); x.stroke(); C(1.6); x.fill(); x.strokeStyle = ink; x.shadowBlur = 0; x.lineWidth = t; L(cx - R, cy, cx - R * 0.3, cy); L(cx + R * 0.3, cy, cx + R, cy); L(cx, cy + R * 0.25, cx, cy + R); break;
    case 'fang': x.lineWidth = T * 0.8; L(cx - R, cy, cx - R * 0.3, cy); L(cx + R * 0.3, cy, cx + R, cy); glowOn(); x.lineWidth = Math.max(1.6, R * 0.008); for (const s of [-1, 1]) { x.beginPath(); x.moveTo(cx + s * R * 0.12, cy - R * 0.06); x.quadraticCurveTo(cx + s * R * 0.05, cy - R * 0.02, cx + s * R * 0.02, cy + R * 0.08); x.stroke(); } C(1.6); x.fill(); break;
    case 'crown': x.lineWidth = t; L(cx - R, cy, cx - R * 0.32, cy); L(cx + R * 0.32, cy, cx + R, cy); L(cx, cy + R * 0.3, cx, cy + R); glowOn(); x.lineWidth = Math.max(1.6, R * 0.007); x.beginPath(); x.moveTo(cx - R * 0.12, cy + R * 0.06); x.lineTo(cx - R * 0.12, cy - R * 0.06); x.lineTo(cx - R * 0.06, cy - R * 0.01); x.lineTo(cx, cy - R * 0.1); x.lineTo(cx + R * 0.06, cy - R * 0.01); x.lineTo(cx + R * 0.12, cy - R * 0.06); x.lineTo(cx + R * 0.12, cy + R * 0.06); x.closePath(); x.stroke(); C(1.6); x.fill(); break;
    case 'vine': x.lineWidth = t; L(cx - R, cy, cx - R * 0.3, cy); L(cx + R * 0.3, cy, cx + R, cy); L(cx, cy + R * 0.3, cx, cy + R); glowOn(); x.lineWidth = Math.max(1.4, R * 0.006); for (const s of [-1, 1]) { x.beginPath(); for (let i = 0; i <= 20; i++) { const a = i / 20 * Math.PI * 1.6, rr = R * (0.04 + i * 0.006); x[i ? 'lineTo' : 'moveTo'](cx + s * (R * 0.06 + rr * Math.cos(a)), cy - rr * Math.sin(a) * 0.8); } x.stroke(); } C(1.6); x.fill(); break;
    case 'bolt': x.lineWidth = t; L(cx - R, cy, cx - R * 0.3, cy); L(cx + R * 0.3, cy, cx + R, cy); glowOn(); x.lineWidth = Math.max(1.6, R * 0.008); x.beginPath(); x.moveTo(cx + R * 0.03, cy - R * 0.16); x.lineTo(cx - R * 0.04, cy - R * 0.01); x.lineTo(cx + R * 0.03, cy + R * 0.01); x.lineTo(cx - R * 0.03, cy + R * 0.16); x.stroke(); C(R * 0.2); x.globalAlpha *= 0.5; x.stroke(); x.globalAlpha /= 0.5; break;
    default: glowOn(); C(2.2); x.fill();
  }
  glowOff();
}
function ornament(x, sk, cx, cy, R, w) {   // decoration on the housing ring around the lens (R = lens radius, w = ring width)
  const n = sk.ticks, tr = sk.trim, gl = sk.glow; x.save(); x.lineCap = 'round';
  const at = (a, r) => [cx + r * Math.cos(a), cy + r * Math.sin(a)];
  if (sk.orn === 'turret' || sk.orn === 'hud') { x.strokeStyle = rgba(tr, 0.7); x.lineWidth = 2; for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2, [x0, y0] = at(a, R + w * 0.15), [x1, y1] = at(a, R + w * (i % 3 ? 0.3 : 0.5)); x.beginPath(); x.moveTo(x0, y0); x.lineTo(x1, y1); x.stroke(); }
    if (sk.orn === 'hud') { x.strokeStyle = rgba(gl, 0.6); x.lineWidth = 3; for (let i = 0; i < 4; i++) { x.beginPath(); x.arc(cx, cy, R + w * 0.7, i * Math.PI / 2 + 0.25, i * Math.PI / 2 + 1.1); x.stroke(); } } }
  else if (sk.orn === 'scroll' || sk.orn === 'scales') { x.strokeStyle = rgba(tr, 0.75); x.lineWidth = 2; for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2, [px, py] = at(a, R + w * 0.42); x.beginPath(); if (sk.orn === 'scroll') x.arc(px, py, w * 0.12, a, a + Math.PI * 1.5); else x.arc(px, py, w * 0.16, a + Math.PI * 0.2, a + Math.PI * 0.8); x.stroke(); }
    x.lineWidth = 3; x.beginPath(); x.arc(cx, cy, R + w * 0.1, 0, 7); x.stroke(); x.beginPath(); x.arc(cx, cy, R + w * 0.78, 0, 7); x.stroke(); }
  else if (sk.orn === 'flames' || sk.orn === 'teeth' || sk.orn === 'shards' || sk.orn === 'drips') {   // tongues / teeth / ice shards point into the lens, drips hang outward
    x.fillStyle = sk.orn === 'flames' ? rgba(gl, 0.5) : rgba(tr, 0.8);
    for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2, hw = Math.PI / n * 0.7, len = w * (sk.orn === 'flames' ? 0.35 + 0.2 * Math.sin(i * 2.3 + sk.seed) : sk.orn === 'drips' ? 0.5 : 0.25);
      const tip = sk.orn === 'drips' ? at(a, R + len) : at(a, R - len * 0.55);
      x.beginPath(); x.moveTo(...at(a - hw, R + w * 0.04)); x.lineTo(...tip); x.lineTo(...at(a + hw, R + w * 0.04)); x.closePath(); x.fill(); } }
  else if (sk.orn === 'runes') { x.strokeStyle = rgba(gl, 0.7); x.shadowColor = gl; x.shadowBlur = 5; x.lineWidth = 1.6; let q = sk.seed;
    for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2, [px, py] = at(a, R + w * 0.42), s2 = w * 0.16; x.beginPath();
      for (let k = 0; k < 3; k++) { q = (q * 1103515245 + 12345) >>> 0; const ang = (q % 8) * Math.PI / 4; x.moveTo(px, py); x.lineTo(px + s2 * Math.cos(ang), py + s2 * Math.sin(ang)); } x.stroke(); } }
  else if (sk.orn === 'zigzag') { x.strokeStyle = rgba(gl, 0.65); x.lineWidth = 2; x.shadowColor = gl; x.shadowBlur = 6; x.beginPath(); for (let i = 0; i <= n * 2; i++) { const a = i / (n * 2) * Math.PI * 2, [px, py] = at(a, R + w * (i % 2 ? 0.25 : 0.55)); x[i ? 'lineTo' : 'moveTo'](px, py); } x.stroke(); }
  else if (sk.orn === 'stars') { x.fillStyle = rgba(gl, 0.8); for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2 + (sk.seed % 7), [px, py] = at(a, R + w * (0.3 + 0.35 * ((i * 7 + sk.seed) % 5) / 5)); x.beginPath(); x.arc(px, py, 1 + (i % 3), 0, 7); x.fill(); } }
  else if (sk.orn === 'smoke') { for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2, [px, py] = at(a, R + w * 0.3); const g = x.createRadialGradient(px, py, 0, px, py, w * 0.4); g.addColorStop(0, rgba(sk.trim, 0.35)); g.addColorStop(1, rgba(sk.trim, 0)); x.fillStyle = g; x.fillRect(px - w * 0.4, py - w * 0.4, w * 0.8, w * 0.8); } }
  x.restore();
}
// full-screen tube scope: housing everywhere except the lens circle (slides with sway off[]), ring ornament, maker line, tint, reticle
export function drawTube(x, w, h, off, a, sk, st, t) {
  const R = 0.42 * Math.min(w, h), cx = w / 2, cy = h / 2, ox = cx + off[0], oy = cy + off[1], rw = R * 0.16;
  x.save(); x.globalAlpha = a;
  x.fillStyle = '#000'; x.beginPath(); x.rect(0, 0, w, h); x.arc(ox, oy, R + rw * 1.2, 0, Math.PI * 2, true); x.fill('evenodd');
  const rg = x.createRadialGradient(ox, oy, R, ox, oy, R + rw * 1.2); rg.addColorStop(0, sk.rim); rg.addColorStop(0.5, sk.rim); rg.addColorStop(0.85, rgba(sk.trim, 0.55)); rg.addColorStop(1, '#000');
  x.fillStyle = rg; x.beginPath(); x.arc(ox, oy, R + rw * 1.2, 0, 7); x.arc(ox, oy, R, 0, -7, true); x.fill('evenodd');
  ornament(x, sk, ox, oy, R, rw);
  x.save(); x.beginPath(); x.arc(ox, oy, R, 0, 7); x.clip();
  const [tr, tg, tb, ta] = sk.tint, tn = x.createRadialGradient(ox - R * 0.3, oy - R * 0.35, 0, ox, oy, R); tn.addColorStop(0, `rgba(${tr},${tg},${tb},${ta * 0.5})`); tn.addColorStop(0.8, `rgba(${tr},${tg},${tb},${ta})`); tn.addColorStop(1, 'rgba(0,0,0,0.75)');
  x.fillStyle = tn; x.fillRect(0, 0, w, h);
  x.strokeStyle = 'rgba(90,140,255,0.2)'; x.lineWidth = 3; x.beginPath(); x.arc(ox - 1.5, oy, R * 0.97, 0, 7); x.stroke(); x.strokeStyle = 'rgba(255,150,60,0.14)'; x.beginPath(); x.arc(ox + 1.5, oy, R * 0.98, 0, 7); x.stroke();
  reticle(x, sk.ret, Math.round(cx) + 0.5, Math.round(cy) + 0.5, R, sk.glow);
  x.restore();
  const F = Math.max(11, R * 0.04); x.font = `bold ${Math.round(F)}px sans-serif`; x.fillStyle = rgba(sk.trim, 0.9); x.textAlign = 'center';
  x.fillText(sk.brand + '  ·  ' + sk.code.split(' ')[0] + '  ' + (st && st.zoom ? (+st.zoom).toFixed(1).replace(/\.0$/, '') + 'x' : ''), ox, oy + R + rw * 0.72);
  if (st && st.mag) { const n = Math.min(st.mag, 30), am = Math.max(0, st.ammo ?? st.mag); for (let i = 0; i < n; i++) { const an = Math.PI * 0.78 - i / Math.max(1, n - 1) * Math.PI * 0.56, [px, py] = [ox + (R + rw * 0.35) * Math.cos(-an), oy - (R + rw * 0.35) * Math.sin(-an)];
    x.fillStyle = i < am * n / st.mag ? rgba(sk.glow, 0.9) : 'rgba(40,40,40,0.8)'; x.beginPath(); x.arc(px, py, Math.max(2, rw * 0.07), 0, 7); x.fill(); } }
  x.textAlign = 'start'; x.restore(); }
// square red-dot body (rebuilt guns with a real box optic): housing, clear window, hood lip, corner screws and the mount under it
function drawBox(x, w, h, tx, ty, R, sk) {
  const box = (a, b, r, k) => { if (!k) x.beginPath(); x.roundRect(tx - R * a, ty - R * b, R * a * 2, R * b * 2, R * r); };
  x.fillStyle = sk.rim; x.beginPath(); x.moveTo(tx - R * 0.5, ty + R * 0.7); x.lineTo(tx + R * 0.5, ty + R * 0.7); x.lineTo(tx + R * 0.62, ty + R * 1.04); x.lineTo(tx - R * 0.62, ty + R * 1.04); x.closePath(); x.fill();
  const g = x.createLinearGradient(0, ty - R * 0.8, 0, ty + R * 0.8); g.addColorStop(0, sk.trim); g.addColorStop(0.16, sk.rim); g.addColorStop(1, '#0c0d0c');
  x.fillStyle = g; box(0.98, 0.79, 0.16); box(0.83, 0.61, 0.09, 1); x.fill('evenodd');
  x.strokeStyle = rgba(sk.trim, 0.9); x.lineWidth = Math.max(1.5, R * 0.014); box(0.98, 0.79, 0.16); x.stroke(); x.strokeStyle = 'rgba(0,0,0,0.85)'; x.lineWidth = Math.max(2, R * 0.03); box(0.84, 0.62, 0.09); x.stroke();
  x.fillStyle = rgba(sk.trim, 0.8); for (const a of [-1, 1]) for (const b of [-1, 1]) { x.beginPath(); x.arc(tx + a * R * 0.905, ty + b * R * 0.7, R * 0.026, 0, 7); x.fill(); }
  x.save(); box(0.83, 0.61, 0.09); x.clip(); const [r, gg, b, ta] = sk.tint; x.fillStyle = `rgba(${r},${gg},${b},${ta})`; x.fillRect(0, 0, w, h);
  const sh = x.createLinearGradient(tx - R, ty - R, tx + R, ty + R); sh.addColorStop(0.42, 'rgba(255,255,255,0)'); sh.addColorStop(0.5, 'rgba(255,255,255,0.07)'); sh.addColorStop(0.58, 'rgba(255,255,255,0)'); x.fillStyle = sh; x.fillRect(0, 0, w, h);
  reticle(x, sk.ret, Math.round(w / 2) + 0.5, Math.round(h / 2) + 0.5, Math.max(R * 1.4, 120), sk.glow, 'rgba(0,0,0,0)'); x.restore();
  x.font = `bold ${Math.round(Math.max(9, R * 0.065))}px sans-serif`; x.fillStyle = rgba(sk.trim, 0.9); x.textAlign = 'center'; x.fillText(sk.code.split(' ')[0], tx, ty + R * 0.725); x.textAlign = 'start'; x.restore();
}
// reflex / holo window: the viewmodel is cut in a circle of radius R at (tx,ty); the housing ring is drawn between the circle and the
// lens shape, the reticle sits at the true aim point (screen centre) clipped to the lens
export function drawWindow(x, w, h, tc, R, sk, a) {
  const [tx, ty] = tc, lr = R * 0.86; x.save(); x.globalAlpha = a;
  if (BOXY[sk.g] === 'rrect') return drawBox(x, w, h, tx, ty, R, sk);
  x.fillStyle = sk.rim; x.beginPath(); x.arc(tx, ty, R, 0, 7); shapePath(x, sk.shape, tx, ty, lr, 1); x.fill('evenodd');   // housing between cut circle and lens
  x.beginPath(); x.arc(tx, ty, R, 0, 7); x.moveTo(tx + R * 0.93, ty); x.arc(tx, ty, R * 0.93, 0, -7, true); const eg = x.createLinearGradient(tx - R, ty - R, tx + R, ty + R); eg.addColorStop(0, rgba(sk.trim, 0.9)); eg.addColorStop(1, rgba(sk.trim, 0.35)); x.fillStyle = eg; x.fill('evenodd');
  ornament(x, { ...sk, ticks: Math.max(12, sk.ticks / 2) }, tx, ty, lr * 1.0, R - lr);
  x.strokeStyle = rgba(sk.trim, 0.95); x.lineWidth = Math.max(2, R * 0.025); shapePath(x, sk.shape, tx, ty, lr); x.stroke();
  x.save(); shapePath(x, sk.shape, tx, ty, lr); x.clip();
  const [tr, tg, tb, ta] = sk.tint; x.fillStyle = `rgba(${tr},${tg},${tb},${ta})`; x.fillRect(0, 0, w, h);
  const gl = x.createLinearGradient(tx - lr, ty - lr, tx + lr, ty + lr); gl.addColorStop(0.42, 'rgba(255,255,255,0)'); gl.addColorStop(0.5, 'rgba(255,255,255,0.07)'); gl.addColorStop(0.58, 'rgba(255,255,255,0)'); x.fillStyle = gl; x.fillRect(0, 0, w, h);
  reticle(x, sk.ret2, Math.round(w / 2) + 0.5, Math.round(h / 2) + 0.5, Math.max(lr * 1.6, 120), sk.glow, 'rgba(0,0,0,0)');
  x.restore();
  const F = Math.max(9, R * 0.075); x.font = `bold ${Math.round(F)}px sans-serif`; x.fillStyle = rgba(sk.trim, 0.85); x.textAlign = 'center'; x.fillText(sk.code.split(' ')[0], tx, ty + R - F * 0.4); x.textAlign = 'start';
  x.restore(); }
