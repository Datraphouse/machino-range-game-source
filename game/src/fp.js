// First-person viewmodel for the Machino range.
// Built the way FPS studios do it: a separate arms+gun model drawn in its own pass with its own FOV (never clips into walls),
// weapon-driven (the gun transform is decided first, both hands are IK'd onto it), and every gun gets its own layered
// procedural set: hip/ADS offsets with the real sight on the view axis, sprint pose, sway/inertia, bob, breathing,
// spring recoil (gun + camera), draw/put-away, reloads (tactical vs empty), and an inspect.
import FIT from './adsfit.json';
import * as THREE from 'three';
import { hand, handClip, leg } from './mxacts.js';
import { clone as skClone } from 'three/examples/jsm/utils/SkeletonUtils.js';
import HOLDJ from './hold.json'; import { pgOf } from './pistolgrip.js';
import HANDJ from './handpose.json';
import { createSights, sightStyle } from './sights.js';
import { OPTK } from './scopes.js';
import { buildRlsUnit, useBakedRls } from './rls_parts.js';
import { archOf } from './crosshair.js';

const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
const sm = (t, a, b) => { const x = THREE.MathUtils.clamp((t - a) / (b - a), 0, 1); return x * x * (3 - 2 * x); };
const bump = (t, a, m, b) => (t < m ? sm(t, a, m) : 1 - sm(t, m, b));
const lerp = THREE.MathUtils.lerp;

// Per-gun first-person tuning. hip = [screen x, screen y (NDC) of the gun's sight, depth of the grip in m]; solved to a camera-space
// position each frame so every gun's sight sits at the same spot on screen whatever its size. Camera space: +x right, +y up, -z forward.
// Rotations [pitch (muzzle up), yaw (muzzle left), roll (top to the left)].
// rec: spring recoil per shot [push back m, muzzle up rad, roll rad, random yaw rad, up m, stiffness, damping, camera kick rad]
const FPG = {
  rifle: { hip: [0.3, -0.34, -0.33], adsZ: 0.3, mass: 1.0, bob: 1.0, fov: 50, vfov: 56, zoom: 1.6, avf: 30,
    // D2 auto-rifle hip fire (measured off the reference footage): the gun pushes back/right 2.5-5% of screen width with +-1-2%
    // per-shot jitter and sinks slightly - it does not climb. Less muzzle lift, a bit more push-back.
    rec: [0.036, 0.016, 0.025, 0.012, 0.001, 260, 24, 0.008], sprint: [[-0.03, 0.03, 0.03], [-0.3, 0.95, 0.55]],
    lower: [[0.08, -0.4, 0.06], [-1.0, 0.3, 0.7]], tilt: [0.18, 0.2, 0.6], handle: [0.045, 0.06, 0.02], draw: 'bolt',
    inspect: [[0, 0, 0, 0, 0, 0, 0], [0.45, -0.1, 0.07, 0.04, 0.15, 0.95, 0.55], [1.5, -0.1, 0.07, 0.04, 0.12, 0.9, 0.6], [2.0, -0.06, 0.1, 0.03, 0.7, 0.25, -0.5], [2.7, -0.06, 0.1, 0.03, 0.65, 0.2, -0.45], [3.2, 0, 0, 0, 0, 0, 0]] },
  shotgun: { hip: [0.32, -0.36, -0.31], adsZ: 0.3, mass: 1.25, bob: 1.1, fov: 58, vfov: 58, zoom: 1.3, avf: 34,
    rec: [0.075, 0.11, 0.05, 0.03, 0.01, 150, 15, 0.03], sprint: [[-0.04, 0.03, 0.03], [-0.2, 1.05, 0.8]],
    lower: [[0.05, -0.42, 0.08], [-0.9, 0.5, 0.9]], tilt: [0.25, 0.12, -0.95], draw: 'pump',
    inspect: [[0, 0, 0, 0, 0, 0, 0], [0.5, -0.09, 0.06, 0.05, 0.2, 0.5, -1.3], [1.4, -0.09, 0.06, 0.05, 0.2, 0.5, -1.3], [1.9, -0.04, 0.05, 0.03, 0.35, 0.8, 0.5], [2.6, -0.04, 0.05, 0.03, 0.3, 0.75, 0.45], [3.1, 0, 0, 0, 0, 0, 0]] },
  sniper: { hip: [0.3, -0.36, -0.32], adsZ: 0.27, mass: 1.5, bob: 0.9, fov: 18, vfov: 40, zoom: 5.5, avf: 30, scope: true,
    rec: [0.06, 0.09, 0.03, 0.02, 0.008, 120, 13, 0.035], sprint: [[-0.03, 0.02, 0.04], [-0.35, 0.85, 0.5]],
    lower: [[0.05, -0.45, 0.1], [-1.1, 0.3, 0.6]], tilt: [0.12, 0.15, 0.45], draw: 'boltcheck',
    inspect: [[0, 0, 0, 0, 0, 0, 0], [0.6, -0.07, 0.08, 0.1, 0.25, 0.7, 0.35], [1.6, -0.07, 0.08, 0.1, 0.25, 0.7, 0.35], [2.2, -0.03, 0.04, 0.0, -0.1, 0.35, -0.6], [2.9, -0.03, 0.04, 0.0, -0.1, 0.3, -0.55], [3.4, 0, 0, 0, 0, 0, 0]] },
  charge: { hip: [0.32, -0.38, -0.33], adsZ: 0.31, mass: 1.6, bob: 0.95, fov: 48, vfov: 56, zoom: 1.5, avf: 32,
    rec: [0.05, 0.13, 0.06, 0.02, 0.012, 110, 11, 0.04], sprint: [[-0.04, 0.02, 0.04], [-0.25, 0.8, 0.6]],
    lower: [[0.06, -0.45, 0.08], [-0.8, 0.4, 0.8]], tilt: [0.2, 0.25, -0.55], handle: [0, 0.03, 0.06], draw: 'heavy',
    inspect: [[0, 0, 0, 0, 0, 0, 0], [0.7, -0.08, 0.05, 0.06, 0.1, 1.05, 0.2], [1.8, -0.08, 0.05, 0.06, 0.1, 1.0, 0.25], [2.4, -0.05, 0.07, 0.04, 0.45, -0.3, -0.7], [3.1, -0.05, 0.07, 0.04, 0.4, -0.25, -0.65], [3.6, 0, 0, 0, 0, 0, 0]] },
  pistol: { hip: [0.24, -0.36, -0.46], adsZ: 0.24, sy: 0.017, mass: 0.6, bob: 1.15, fov: 58, vfov: 60, zoom: 1.3, avf: 26,
    rec: [0.03, 0.13, 0.035, 0.012, 0.01, 300, 22, 0.012], sprint: [[-0.02, -0.03, 0.08], [0.8, 0.15, 0.25]],
    lower: [[0.12, -0.35, 0.1], [-0.8, -0.2, 1.1]], tilt: [0.35, 0.25, 0.35], handle: [0, 0.035, 0.03], draw: 'flip',
    inspect: [[0, 0, 0, 0, 0, 0, 0], [0.4, -0.06, 0.06, 0.08, 0.1, 0.4, 0.3], [1.0, -0.06, 0.06, 0.08, 0.1, 0.4, 0.3], [1.5, -0.06, 0.06, 0.08, 0.1, 0.4, 3.4], [2.3, -0.06, 0.06, 0.08, 0.1, 0.4, 3.45], [2.8, 0, 0, 0, 0, 0, 0]] },
  revolver: { hip: [0.25, -0.38, -0.45], adsZ: 0.33, mass: 0.85, bob: 1.1, fov: 55, vfov: 60, zoom: 1.4, avf: 26,
    rec: [0.05, 0.24, 0.07, 0.025, 0.018, 130, 13, 0.03], sprint: [[0.0, -0.09, 0.05], [0.6, 0.2, 0.45]],
    lower: [[0.12, -0.35, 0.1], [-0.8, -0.2, 1.1]], tilt: [0.0, 0.0, 0.5], draw: 'twirl',
    inspect: [[0, 0, 0, 0, 0, 0, 0], [0.4, -0.08, 0.05, 0.07, 0.15, 0.3, 0.7], [2.3, -0.08, 0.05, 0.07, 0.15, 0.3, 0.7], [2.8, 0, 0, 0, 0, 0, 0]] },
};
// second series: start from the base gun's feel, then per-gun differences
const fx = (b, o) => Object.assign({}, FPG[b], o);
FPG.reissue = fx('rifle', { hip: [0.3, -0.35, -0.34], adsZ: 0.31, mass: 1.25, zoom: 1.7, avf: 30, rec: [0.045, 0.06, 0.03, 0.015, 0.006, 190, 18, 0.018], draw: 'bolt', handle: [0.045, 0.06, 0.02] });
FPG.defender = fx('shotgun', { hip: [0.32, -0.36, -0.36], adsZ: 0.36, near: 0.04, zoom: 1.3, avf: 34, rec: [0.08, 0.12, 0.05, 0.03, 0.012, 150, 15, 0.032] });
FPG.trusted = fx('rifle', { hip: [0.32, -0.4, -0.33], adsZ: 0.3, mass: 1.5, bob: 0.95, zoom: 1.4, avf: 32, rec: [0.07, 0.1, 0.04, 0.02, 0.012, 120, 12, 0.03], draw: 'heavy', tilt: [0.2, 0.2, -0.6], handle: null });
FPG.peb = fx('charge', { hip: [0.32, -0.38, -0.33], adsZ: 0.31, zoom: 1.6, avf: 30, rec: [0.05, 0.12, 0.06, 0.02, 0.012, 110, 11, 0.04], handle: null });
FPG.response = fx('revolver', { hip: [0.25, -0.38, -0.45], adsZ: 0.33, zoom: 1.4, avf: 26, rec: [0.05, 0.26, 0.06, 0.025, 0.018, 130, 13, 0.03], draw: 'flip' });
FPG.hvr = fx('revolver', { adsZ: 0.36, zoom: 1.5, avf: 26, rec: [0.07, 0.32, 0.08, 0.03, 0.022, 120, 12, 0.035], draw: 'flip' });
FPG.vpr = fx('rifle', { adsZ: 0.3, mass: 0.9, zoom: 1.6, avf: 32, rec: [0.016, 0.02, 0.02, 0.01, 0.004, 210, 20, 0.012] });
FPG.amr = fx('rifle', { adsZ: 0.34, mass: 1.8, bob: 0.9, scope: true, fov: 18, vfov: 40, zoom: 5.5, avf: 30, rec: [0.09, 0.16, 0.05, 0.03, 0.016, 100, 10, 0.045], draw: 'heavy', handle: null });
// rest of series 3: base feel, scoped sniper, D2 hip spot from the base gun
const S3B = { cba: 'pistol', ae9: 'pistol', utr: 'revolver', hxr: 'revolver', cmp: 'shotgun', bps: 'shotgun', c6: 'rifle', cga: 'rifle', cgs: 'rifle', odr: 'rifle', src: 'rifle', omn: 'rifle', cgu: 'rifle', cdb: 'rifle', fam: 'charge', lch: 'rifle', harrow: 'rifle', b11: 'rifle', ol2: 'rifle', grd: 'rifle', clm: 'rifle', lmu: 'rifle', hts: 'shotgun', ran: 'rifle', hpp: 'shotgun', tkd: 'pistol', six: 'shotgun', aru: 'rifle', c45: 'rifle', dby: 'rifle', dnd: 'rifle', ddn: 'pistol', bfb: 'shotgun', dgs: 'rifle', dio: 'rifle', fen: 'rifle', gig: 'rifle', hak: 'rifle', irb: 'rifle', ked: 'shotgun', mag: 'rifle', nby: 'rifle', ots: 'rifle', ped: 'pistol', ryu: 'rifle', smx: 'rifle', bal: 'pistol', hmb: 'pistol', tim: 'rifle', trw: 'rifle', ttt: 'rifle', wmc: 'rifle', wkb: 'pistol', wkl: 'rifle', wdc: 'rifle', ykz: 'rifle', dsh: 'rifle', anr: 'rifle', atm: 'rifle', bby: 'rifle', bdg: 'rifle', cob: 'shotgun', cyc: 'pistol', dog: 'rifle', dom: 'rifle', fal: 'rifle', fng: 'rifle', hgl: 'pistol', hns: 'shotgun', hyl: 'rifle', jir: 'pistol', kbl: 'rifle', lot: 'rifle', ltm: 'rifle', lzb: 'rifle', mam: 'rifle', mna: 'pistol', mse: 'rifle', ops: 'rifle', pat: 'rifle', pnk: 'rifle', rbz: 'shotgun', rwb: 'shotgun', shi: 'rifle', spz: 'pistol', thc: 'rifle', tmk: 'rifle', vgd: 'pistol', vsp: 'rifle', wdm: 'rifle', wke: 'rifle' };
// Legendary Grade: one line per gun -> [fp base, class, scoped]
export const LEG = { sgn: ['pistol', 'hcannon', 0], spd: ['rifle', 'smg', 0], sdr: ['pistol', 'hcannon', 0], smw: ['pistol', 'sidearm', 0], sep: ['rifle', 'launcher', 0], smr: ['pistol', 'hcannon', 0], rhg: ['rifle', 'ar', 0], rmp: ['rifle', 'sniper', 1], pbl: ['rifle', 'launcher', 0], plt: ['rifle', 'smg', 0], msd: ['rifle', 'launcher', 0], mgd: ['rifle', 'ar', 0], mdw: ['rifle', 'ar', 1], mgc: ['shotgun', 'pump', 0], lsw: ['rifle', 'ar', 1], lnh: ['rifle', 'marksman', 0], ltl: ['rifle', 'pump', 0], kgk: ['rifle', 'sniper', 0], jjr: ['rifle', 'ar', 1], hlj: ['pistol', 'hcannon', 0], gsx: ['rifle', 'sniper', 0], gry: ['rifle', 'smg', 1], fac: ['rifle', 'smg', 1], fwk: ['rifle', 'pump', 0], fex: ['rifle', 'launcher', 0], elk: ['rifle', 'smg', 1], eac: ['rifle', 'smg', 1], xrr: ['rifle', 'launcher', 0], dyb: ['rifle', 'ar', 1], djd: ['rifle', 'pump', 0], dch: ['rifle', 'ar', 1], ddg: ['rifle', 'sniper', 0], dmf: ['rifle', 'ar', 1], cpk: ['pistol', 'hcannon', 0], bdx: ['rifle', 'launcher', 0], bct: ['pistol', 'hcannon', 0], asg: ['rifle', 'ar', 1], aac: ['rifle', 'pump', 0], fbe: ['rifle', 'ar', 1], rgl: ['shotgun', 'pump', 0], old: ['rifle', 'marksman', 0], twl: ['rifle', 'pump', 0], pbx: ['rifle', 'ar', 1], ppc: ['rifle', 'launcher', 0], lsk: ['pistol', 'hcannon', 0], fsk: ['rifle', 'launcher', 0], obr: ['pistol', 'hcannon', 0], tmu: ['pistol', 'hcannon', 0], mbz: ['rifle', 'pump', 0], vld: ['rifle', 'lmg', 0], nhk: ['pistol', 'hcannon', 0], slj: ['rifle', 'sniper', 0], kgc: ['pistol', 'hcannon', 0], hhr: ['rifle', 'marksman', 0], ems: ['rifle', 'marksman', 0], dlt: ['rifle', 'ar', 0], bhn: ['rifle', 'ar', 0], cif: ['pistol', 'hcannon', 0], csw: ['pistol', 'hcannon', 0], ckm: ['rifle', 'lmg', 0], mlw: ['rifle', 'smg', 0], gbl: ['pistol', 'hcannon', 0], cqc: ['shotgun', 'hcannon', 0], bjx: ['rifle', 'ar', 0], bnm: ['rifle', 'launcher', 0], bmx: ['pistol', 'hcannon', 0], bzg: ['rifle', 'lmg', 0], srk: ['rifle', 'marksman', 0], bok: ['rifle', 'pulse', 0], abc: ['rifle', 'sniper', 0], wnf: ['rifle', 'smg', 0], vk3: ['pistol', 'hcannon', 0], upc: ['rifle', 'launcher', 0], ttr: ['rifle', 'launcher', 0], tok: ['rifle', 'launcher', 0], tgm: ['rifle', 'ar', 0], sam: ['pistol', 'hcannon', 0], skm: ['rifle', 'launcher', 0], sho: ['rifle', 'ar', 0], rfd: ['pistol', 'hcannon', 0], rk3: ['rifle', 'launcher', 0], rew: ['pistol', 'hcannon', 0], rat: ['pistol', 'hcannon', 0], rsh: ['shotgun', 'pump', 0], pru: ['rifle', 'launcher', 0], phm: ['pistol', 'hcannon', 0], prd: ['rifle', 'marksman', 0], pdw: ['pistol', 'hcannon', 0], ptb: ['shotgun', 'pump', 0], ptl: ['rifle', 'ar', 0], pkp: ['pistol', 'hcannon', 0], otb: ['shotgun', 'pump', 0], nmg: ['rifle', 'smg', 0], nob: ['rifle', 'ar', 0], mmv: ['rifle', 'marksman', 0], mtd: ['rifle', 'smg', 0], mgj: ['rifle', 'pump', 0], mgm: ['rifle', 'launcher', 0], lkc: ['rifle', 'ar', 0], lbt: ['rifle', 'ar', 0], kgp: ['pistol', 'hcannon', 0], jsm: ['rifle', 'smg', 0], jkg: ['rifle', 'ar', 0], imc: ['rifle', 'smg', 0], hgg: ['rifle', 'marksman', 0], gti: ['pistol', 'hcannon', 0], gdn: ['pistol', 'hcannon', 0], fou: ['rifle', 'ar', 0], ftl: ['rifle', 'smg', 0], fcb: ['shotgun', 'pump', 0], dkh: ['rifle', 'sniper', 1], ddo: ['rifle', 'ar', 0], dgm: ['pistol', 'hcannon', 0], cnb: ['shotgun', 'pump', 0], brb: ['shotgun', 'pump', 0], bdl: ['rifle', 'launcher', 0], bkc: ['shotgun', 'pump', 0], bab: ['rifle', 'launcher', 0], bcb: ['rifle', 'launcher', 0], ana: ['shotgun', 'pump', 0], asr: ['rifle', 'sniper', 1], art: ['pistol', 'hcannon', 0], vov: ['pistol', 'hcannon', 0], sgf: ['pistol', 'launcher', 0], snp: ['rifle', 'sniper', 1], sht: ['shotgun', 'pump', 0], stn: ['pistol', 'hcannon', 0], r3v: ['pistol', 'hcannon', 0], pcm: ['rifle', 'ar', 0], pkh: ['pistol', 'carbine', 0], hol: ['pistol', 'hcannon', 0], icn: ['pistol', 'hcannon', 0], irbk: ['rifle', 'ar', 0], knm: ['rifle', 'launcher', 0], krk: ['rifle', 'launcher', 0], lbs: ['rifle', 'lmg', 0], lhu: ['pistol', 'carbine', 0], lcf: ['rifle', 'ar', 0], mxs: ['rifle', 'launcher', 0], ofb: ['shotgun', 'pump', 0], abd: ['rifle', 'sniper', 1], asm: ['rifle', 'sniper', 1], azz: ['rifle', 'launcher', 0], bel: ['shotgun', 'pump', 0], bls: ['rifle', 'carbine', 0], cel: ['rifle', 'ar', 0], crs: ['rifle', 'ar', 0], ezm: ['rifle', 'smg', 0], hpt: ['rifle', 'fusion', 0], pain: ['rifle', 'ar', 0] };
for (const g in LEG) S3B[g] = LEG[g][0];
for (const g in S3B) FPG[g] = fx(S3B[g], S3B[g] === 'revolver' ? { draw: 'flip' } : { handle: null });
for (const g of ['c6', 'odr', 'src', 'omn', 'cgu', 'cdb', 'lch', 'harrow']) FPG[g].draw = 'heavy';
if (FPG.fam.draw === 'bolt' || FPG.fam.draw === 'boltcheck') FPG.fam.draw = 'heavy';
FPG.cba.sy = FPG.ae9.sy = 0;   // explicit sight bones: no iron-sight drop from the base pistol
// Uncommon series feel by class (ADS speed = 13 / mass, zoom, viewmodel ADS fov, recoil scale): each class handles differently
// instead of every gun inheriting the base rifle/shotgun. [mass, zoom, avf, recoil x]
const UC_FEEL = { smg: [0.72, 1.25, 32, 0.62], carbine: [0.85, 1.4, 31, 0.85], ar: [0.95, 1.5, 30, 1.0], pulse: [0.92, 1.55, 30, 0.9], marksman: [1.05, 1.95, 28, 1.4],
  battle: [1.12, 1.65, 29, 1.5], lmg: [1.4, 1.4, 31, 1.15], fusion: [1.0, 1.4, 30, 0.95], sniper: [1.5, 3.2, 28, 2.2], launcher: [1.6, 1.5, 32, 2.0],
  pump: [1.0, 1.15, 34, 1.0], hcannon: [0.85, 1.45, 26, 1.1], sidearm: [0.6, 1.3, 26, 0.85] };
const UC_CLASS = { b11: 'ar', ol2: 'ar', grd: 'pulse', clm: 'fusion', lmu: 'lmg', hts: 'pump', hpp: 'pump', tkd: 'sidearm', six: 'pump', aru: 'ar', c45: 'launcher',
  dby: 'smg', dnd: 'marksman', ddn: 'hcannon', bfb: 'pump', dio: 'smg', fen: 'carbine', gig: 'pulse', hak: 'ar', irb: 'sniper', ked: 'pump', mag: 'carbine',
  nby: 'marksman', ots: 'ar', ped: 'sidearm', ryu: 'launcher', smx: 'pulse', bal: 'hcannon', hmb: 'hcannon', tim: 'smg', trw: 'marksman', ttt: 'carbine',
  wmc: 'carbine', wkb: 'hcannon', wkl: 'launcher', wdc: 'battle', ykz: 'sniper', dsh: 'ar', ran: 'launcher', anr: 'fusion', atm: 'pulse', bby: 'launcher', bdg: 'battle', cob: 'pump', cyc: 'hcannon', dog: 'smg', dom: 'carbine', fal: 'sniper', fng: 'lmg', hgl: 'hcannon', hns: 'pump', hyl: 'ar', jir: 'hcannon', kbl: 'launcher', lot: 'smg', ltm: 'smg', lzb: 'pulse', mam: 'fusion', mna: 'hcannon', mse: 'launcher', ops: 'launcher', pat: 'fusion', pnk: 'launcher', rbz: 'pump', rwb: 'pump', shi: 'marksman', spz: 'hcannon', thc: 'launcher', tmk: 'battle', vgd: 'hcannon', vsp: 'sniper', wdm: 'sniper', wke: 'carbine' };
for (const g in LEG) UC_CLASS[g] = LEG[g][1];
for (const g in UC_CLASS) { const P = FPG[g]; if (!P) continue; const [mass, zoom, avf, rk] = UC_FEEL[UC_CLASS[g]];
  P.mass = mass; if (!P.scope) { P.zoom = zoom; P.avf = avf; }
  P.rec = P.rec.map((v, i) => (i === 5 || i === 6 ? v : v * rk)); P.ucClass = UC_CLASS[g];
  if (UC_CLASS[g] === 'launcher' || UC_CLASS[g] === 'lmg' || UC_CLASS[g] === 'sniper') P.draw = 'heavy'; }
for (const g of ['fal', 'vsp', 'wdm', 'abd', ...Object.keys(LEG).filter((k) => LEG[k][1] === 'sniper' && (!OPTK[k] || OPTK[k][0] === 't'))]) Object.assign(FPG[g], { scope: true, fov: 18, vfov: 40, zoom: 5.5, avf: 30, adsZ: 0.32, mass: 1.6 });   // Rare snipers: scoped ADS
Object.assign(FPG.wkl, { rcant: [-0.06, -0.12, -0.04], rpos: [0.11, -0.05, 0.06], scope: true, fov: 34, vfov: 50, zoom: 2, avf: 30, mass: 1.7, draw: 'heavy' });   // range-finder launcher: digital screen sight (the green screen sits in the sight line)
Object.assign(FPG.ykz, { scope: true, fov: 18, vfov: 40, zoom: 5.5, avf: 30, adsZ: 0.34, mass: 1.8, bob: 0.9, draw: 'heavy' });   // anti-materiel: closed scope tube, same scoped ADS as amr
Object.assign(FPG.cgs, { scope: true, pip: { r: 0.0152, zoom: 5.5, col: 0xff3a28 }, fov: 18, vfov: 40, zoom: 5.5, avf: 30, adsZ: 0.3, mass: 1.6 }); Object.assign(FPG.cga, { zoom: 2.2, avf: 26 }); Object.assign(FPG.src, { zoom: 1.6 }); Object.assign(FPG.odr, { zoom: 1.6 }); Object.assign(FPG.c6, { scope: true, pip: { r: 0.0144, zoom: 3, col: 0xffa030 }, fov: 30, vfov: 46, zoom: 3, avf: 30 }); Object.assign(FPG.lch, { mass: 1.6, draw: 'heavy' });
// Destiny 2 hip layout (re-measured 2026-11-27 from D2 footage): rear sight at NDC ~0.45 right (23% of the screen WIDTH) and just below the crosshair, gun large with
// the grip running off the bottom-right corner, barrel yawed a little in toward the crosshair. hipRot = [pitch, yaw (muzzle left), roll].
const D2HIP = { rifle: [0.45, -0.06, -0.37], shotgun: [0.45, -0.07, -0.36], sniper: [0.45, -0.06, -0.37], charge: [0.45, -0.07, -0.38],
  reissue: [0.45, -0.06, -0.38], defender: [0.45, -0.07, -0.39], trusted: [0.45, -0.08, -0.47], peb: [0.45, -0.07, -0.45],
  // sidearms / hand cannons (D2 ref): upright, small, sight ~20% right and a little below the crosshair, only the gun hand in view
  pistol: [0.21, -0.2, -0.45], revolver: [0.28, -0.15, -0.47], response: [0.28, -0.15, -0.47], hvr: [0.28, -0.15, -0.47], utr: [0.28, -0.15, -0.47], hxr: [0.28, -0.15, -0.47],   // hand cannons re-measured 2026-11-29 from the user's D2 shot: rear sight NDC (0.28, -0.15)
  vpr: [0.45, -0.06, -0.38], amr: [0.45, -0.07, -0.46] };
for (const g in S3B) if (!D2HIP[g]) D2HIP[g] = D2HIP[S3B[g]];
for (const g in D2HIP) if (FPG[g]) { FPG[g].hip = D2HIP[g]; }
if (FPG.slj) FPG.slj.hip = [0.45, -0.08, -0.39];   // SLEEPING JOE: long low stock - carry it lower and further out so the stock clears the view
// shoulder-fired launchers (user's D2 photo): the tube rides ON the right shoulder - big, close, sight block above-right of the crosshair,
// rear of the tube running off the right edge, no hip sway pose
const SHOULDER = ['thc', 'lch', 'wkl', 'ran', 'mse', 'ops', 'pnk', 'ryu'], SHOULDER_HIP = [0.4, 0.16, -0.27];
for (const g of SHOULDER) if (FPG[g]) Object.assign(FPG[g], { hip: SHOULDER_HIP.slice(), shoulder: 1, draw: 'heavy' });
if (FPG.pbl) Object.assign(FPG.pbl, { hip: SHOULDER_HIP.slice(), shoulder: 1, draw: 'heavy' });   // black hole launcher: tail cone over the shoulder, aims through its own hologram scope
// every shoulder-fired ROCKET launcher (D2 style, user's photos 2026-12-10): tube on the right shoulder at hip; ADS keeps the tube on the
// shoulder (pushed to the right edge) and brings its own side-mounted screen sight in front of the eye - a unique skinned sight per gun
export const RLS_GUNS = ['sep', 'msd', 'xrr', 'bdx', 'fsk', 'lch', 'ryu', 'wkl', 'mse', 'ops', 'pnk', 'ran', 'ttr', 'tok', 'skm', 'rk3', 'pru', 'bab', 'knm', 'krk', 'mgm', 'bnm'];
if (FPG.asm) FPG.asm.pip = { r: 0.0132, zoom: 5.5, col: 0x7cff7a };   // Asmodeus: 28 mm round eyepiece
if (FPG.abd) FPG.abd.pip = { r: 0.0112, zoom: 5.5, col: 0xcf6cff };   // Abbadon: square sight window, 22 mm tall
if (FPG.gsx) Object.assign(FPG.gsx, { scope: true, fov: 18, vfov: 40, zoom: 5.5, avf: 30, adsZ: 0.32, mass: 1.6, pip: { r: 0.0138, zoom: 6, col: 0x5ef0ff } });   // Godslayer GX: OS scope + PiP lens
for (const g of RLS_GUNS) if (FPG[g]) Object.assign(FPG[g], { hip: SHOULDER_HIP.slice(), shoulder: 1, draw: 'heavy', scope: true, rsight: 1, rads: [0.7, 0.02, -0.2], zoom: 2.2, avf: 54, fov: 34 });
// real tube scopes (measured from every GLB's optic) on non-sniper guns: full-screen scope at a class-fit magnification, so the 3D tube
// never fills the view at ADS. Guns with hand-made sights (STYLE in sights.js) and launcher screen-sights keep theirs.
{ const KEEP = new Set(['nhk', 'fbe', 'rifle', 'reissue', 'vpr', 'peb', 'thc', 'prd', 'lcf', 'ttr']), Z = { marksman: 4, sniper: 5.5, ar: 2.5, smg: 2.2, lmg: 2.5, pulse: 2.5, scout: 4, hcannon: 2.5, sidearm: 2.2, pump: 2.2, shotgun: 2.2, fusion: 3 };
  for (const g in FPG) { const P = FPG[g], k = OPTK[g]; if (!k || k[0] !== 't' || P.scope || P.rsight || KEEP.has(g)) continue;
    const cls = (LEG[g] && LEG[g][1]) || UC_CLASS[g] || ''; const z = Z[cls] || (/pistol|revolver/.test(S3B[g] || '') ? 2.5 : 3);
    Object.assign(P, { scope: true, fov: 30, vfov: 48, zoom: z, avf: 30, adsZ: Math.max(P.adsZ || 0.3, 0.3) }); } }
if (FPG.ryu) FPG.ryu.rlAds = [0.25, -0.15, -0.16];   // short tube: pull it forward so it still shows beside the screen sight
// small pistols: both hands wrapped at hip and ADS (v645, was one-handed at hip)
for (const g of ['pistol', 'revolver', 'response', 'hvr', 'cba', 'ae9', 'utr', 'hxr']) if (FPG[g]) Object.assign(FPG[g], { oneHand: 1, draw: 'flip' });
if (FPG.bel) Object.assign(FPG.bel, { near: 0.042 });   // Belial: low stock, closer clip so the cut never shows
if (FPG.bps) Object.assign(FPG.bps, { adsZ: 0.17, zoom: 1.45 });   // Blue Steel: holo sits far forward on the receiver - bring the gun in so the window reads
if (FPG.ftl) Object.assign(FPG.ftl, { near: 0.03, adsZ: 0.2, pipAds: 1, pip: { r: 0.0172, zoom: 3, gain: 1.7, col: 0x40f0e8 } });   // closed scope tube: the live magnified picture stays in the modelled eyepiece at ADS
if (FPG.fou) Object.assign(FPG.fou, { near: 0.03, adsZ: 0.24 });
if (FPG.gdn) Object.assign(FPG.gdn, { near: 0.03, zoom: 1.35 });
if (FPG.gti) Object.assign(FPG.gti, { near: 0.03, zoom: 1.35 });
if (FPG.hgg) Object.assign(FPG.hgg, { near: 0.03, adsZ: 0.12, pipAds: 1, pip: { r: 0.0096, zoom: 4, gain: 1.7, col: 0x40f0e8 } });
if (FPG.imc) Object.assign(FPG.imc, { near: 0.03 });
if (FPG.jkg) Object.assign(FPG.jkg, { near: 0.03 });
if (FPG.jsm) Object.assign(FPG.jsm, { near: 0.03 });
if (FPG.lbs) Object.assign(FPG.lbs, { near: 0.03 });
if (FPG.lhu) Object.assign(FPG.lhu, { near: 0.02 });
if (FPG.lcf) Object.assign(FPG.lcf, { near: 0.03 });
if (FPG.mgj) Object.assign(FPG.mgj, { near: 0.03 });
if (FPG.mtd) Object.assign(FPG.mtd, { near: 0.03 });
if (FPG.nmg) Object.assign(FPG.nmg, { near: 0.03 });
if (FPG.irbk) Object.assign(FPG.irbk, { near: 0.03 });
if (FPG.otb) Object.assign(FPG.otb, { near: 0.03 });
if (FPG.pkp) Object.assign(FPG.pkp, { near: 0.03 });
if (FPG.ptl) Object.assign(FPG.ptl, { near: 0.03 });
if (FPG.ptb) Object.assign(FPG.ptb, { near: 0.03 });
if (FPG.pdw) Object.assign(FPG.pdw, { near: 0.03 });
if (FPG.prd) Object.assign(FPG.prd, { near: 0.03, scope: 0 });
if (FPG.phm) Object.assign(FPG.phm, { near: 0.03 });
if (FPG.mmv) Object.assign(FPG.mmv, { near: 0.03, adsZ: 0.12, pipAds: 1, pip: { r: 0.0096, zoom: 4, gain: 1.7, col: 0xa060ff } });
if (FPG.lkc) Object.assign(FPG.lkc, { near: 0.03 });
if (FPG.lbt) Object.assign(FPG.lbt, { near: 0.03 });
if (FPG.krk) Object.assign(FPG.krk, { near: 0.03 });
if (FPG.pkh) Object.assign(FPG.pkh, { near: 0.03, clean: 1 });   // Packin Heat: open reflex, nothing behind the glass but the canister
if (FPG.pcm) Object.assign(FPG.pcm, { near: 0.03, adsZ: 0.19, zoom: 1.5, avf: 22, clean: 1, curl: 0.35 });   // Peacemaker: cheek forward of the folding butt cap, own open glass
if (FPG.pru) Object.assign(FPG.pru, { near: 0.03, rlHip: [0.21, -0.13, 0.26], rlAds: [0.32, -0.19, 0.34] });   // long tube: further back on the shoulder so the left hand reaches the real foregrip
if (FPG.ttr) Object.assign(FPG.ttr, { near: 0.03, rlHip: [0.21, -0.13, 0.24], rlAds: [0.33, -0.2, 0.33] });   // long toy stock: the left hand reaches the orange front handle
if (FPG.tok) Object.assign(FPG.tok, { near: 0.03, rlHip: [0.21, -0.13, 0.28], rlAds: [0.33, -0.2, 0.37] });   // long tail: rests further back so the left hand reaches the braided foregrip
if (FPG.xrr) Object.assign(FPG.xrr, { near: 0.03, rlHip: [0.25, -0.14, 0.45], rlAds: [0.32, -0.2, 0.56] });   // Extreme Radrocket: same shoulder carry, left hand round the taped front grip
if (FPG.fsk) Object.assign(FPG.fsk, { near: 0.03, rlHip: [0.25, -0.14, 0.45], rlAds: [0.32, -0.2, 0.56] });   // Flying Skies: carried far enough back for the left hand to hold the braided front handle
if (FPG.elk) Object.assign(FPG.elk, { near: 0.03, adsZ: 0.12, clean: 1 });   // Enigmatic Luck: open holographic hood
if (FPG.dlt) Object.assign(FPG.dlt, { near: 0.03, adsZ: 0.1, clean: 1, pipAds: 1, pip: { r: 0.0158, zoom: 3, gain: 1.7, col: 0x40f0e8 } });   // Delta: closed tube scope, live picture in the eyepiece
if (FPG.cqc) Object.assign(FPG.cqc, { curl: 0.45 });   // Close Quarters: fingers wrapped right round the pump
for (const g of ['eac', 'fac', 'bjx']) if (FPG[g]) Object.assign(FPG[g], { near: 0.03, adsZ: 0.12, clean: 1 });   // Accelerators, Burning Justice: open holographic hood
if (FPG.nhk) Object.assign(FPG.nhk, { near: 0.03, adsZ: 0.1, clean: 1, pipAds: 1, pip: { r: 0.0113, zoom: 4, gain: 1.7, col: 0x40f0e8 } });   // Nighthawk: real rifle scope, live picture in the eyepiece
if (FPG.wnf) Object.assign(FPG.wnf, { near: 0.03, adsZ: 0.1, clean: 1, pipAds: 1, pip: { r: 0.0112, zoom: 3, gain: 1.7, col: 0xffa040 } });   // Wonderfoul: closed tube sight, live picture in the eyepiece
if (FPG.upc) Object.assign(FPG.upc, { near: 0.03, adsZ: 0.27, hip: [0.4, -0.08, -0.27] });   // Upper Class bullpup: seated further back so the left hand reaches the front grip; cheek ahead of the butt pad
if (FPG.knm) Object.assign(FPG.knm, { near: 0.03 });
if (FPG.kgp) Object.assign(FPG.kgp, { near: 0.03 });
if (FPG.ezm) Object.assign(FPG.ezm, { near: 0.03, adsZ: 0.2, zoom: 1.3 });
if (FPG.dkh) Object.assign(FPG.dkh, { near: 0.03 });
if (FPG.ddo) Object.assign(FPG.ddo, { near: 0.03, adsZ: 0.2, zoom: 1.4 });
if (FPG.dgm) Object.assign(FPG.dgm, { near: 0.03, zoom: 1.35 });
if (FPG.nob) Object.assign(FPG.nob, { adsZ: 0.2, near: 0.03, zoom: 1.4 });
if (FPG.fcb) Object.assign(FPG.fcb, { adsZ: 0.19, near: 0.03, zoom: 1.4, curl: 0.4 });
if (FPG.cnb) Object.assign(FPG.cnb, { adsZ: 0.2, near: 0.03, zoom: 1.4 });
if (FPG.brb) Object.assign(FPG.brb, { adsZ: 0.18, near: 0.03, zoom: 1.4 });   // Breacher Blaster: cheek forward on the comb so the ring sight reads, stock stays behind the eye
if (FPG.bzg) Object.assign(FPG.bzg, { hip: [0.39, -0.52, -0.54], adsZ: 0.38, mass: 1.7, draw: 'heavy' });   // Blazing Gatler: fat drum, sits lower and further out
// D2 hand-cannon recoil: big muzzle flip + roll that snaps back with one small overshoot
for (const g of ['revolver', 'hvr', 'utr', 'hxr', 'response']) if (FPG[g]) FPG[g].rec = [0.055, 0.36, 0.11, 0.03, 0.022, 170, 15, 0.035];   // D2 sidearm draw: comes up from below, muzzle rolling up
for (const g in FIT) if (FPG[g]) Object.assign(FPG[g], FIT[g]);   // measured aim view per gun (adsqa: __fitAll): real sights kept, aim point clear, sight filling the view
for (const g in FPG) if (!FPG[g].scope) FPG[g].zoom = Math.max(FPG[g].zoom || 1, 1.6);   // even the shortest irons pull the view in
const HGRID = new Set(['tgm', 'mam', 'dom', 'atm', 'anr', 'bby', 'thc', 'jkg', 'jsm', 'kbl', 'lot', 'hgl', 'pat', 'wke', 'mse', 'shi', 'rgl', 'dch', 'imc', 'pbx']);
export const ZLV = [1, 1.4, 2];   // aim zoom levels
export const FP_TUNING = FPG; window.__FPT = FPG;

// ---- reload choreography per weapon class, measured frame by frame off the user's D2 reference video (2026-12-01,
// see refs/reloadvid/RELOAD_SPRINT_BREAKDOWN.md). Times are seconds of the nominal reload (scaled if the gameplay time differs).
// pose = gun rotation [pitch (muzzle up), yaw (muzzle left), roll (top left)] while the mag is swapped, hpose = while the action
// is worked, off = camera-space offset, aim = where (NDC) the magwell is steered to on screen. Event names: snap (gun thrown into
// the pose), grab (hand on the mag, release), pull (mag ripped out), drop (let go, falls), pouch (hand off-screen at the belt),
// under (new mag lined up under the well), ins (pushed in), seat (slap), h0..h2 (charging handle / bolt / slap / pump).
export const RSTY = {
  ar:       { D: [1.75, 2.15], snap: 0.13, grab: 0.2, pull: 0.36, drop: 0.38, pouch: 0.68, under: 0.9, ins: 0.9, seat: 1.02, hand: 'side', h0: 1.3, h1: 1.44, h2: 1.52, pose: [1.15, -0.12, -1.2], hpose: [0.62, 0.06, -0.3], aim: [0.4, -0.15] },
  carbine:  { D: [1.6, 2.0], snap: 0.12, grab: 0.18, pull: 0.33, drop: 0.35, pouch: 0.63, under: 0.84, ins: 0.84, seat: 0.95, hand: 'side', h0: 1.22, h1: 1.35, h2: 1.43, pose: [1.1, -0.1, -1.15], hpose: [0.6, 0.06, -0.3], aim: [0.4, -0.15] },
  battle:   { D: [1.95, 2.4], snap: 0.15, grab: 0.23, pull: 0.41, drop: 0.43, pouch: 0.76, under: 1.0, ins: 1.0, seat: 1.13, hand: 'side', h0: 1.44, h1: 1.6, h2: 1.68, pose: [1.02, -0.1, -1.1], hpose: [0.55, 0.06, -0.3], aim: [0.38, -0.17] },
  marksman: { D: [1.9, 2.35], snap: 0.14, grab: 0.22, pull: 0.4, drop: 0.42, pouch: 0.74, under: 0.98, ins: 0.98, seat: 1.1, hand: 'side', h0: 1.4, h1: 1.55, h2: 1.63, pose: [0.98, -0.1, -1.05], hpose: [0.55, 0.06, -0.3], aim: [0.38, -0.17] },
  smg:      { D: [1.5, 1.75], snap: 0.1, grab: 0.16, pull: 0.29, drop: 0.31, pouch: 0.57, under: 0.77, ins: 0.77, seat: 0.87, hand: 'slap', h0: 1.08, h1: 1.17, h2: 1.2, pose: [1.32, -0.08, -1.05], hpose: [0.85, 0, -0.5], aim: [0.38, -0.12] },
  pulse:    { D: [1.9, 2.75], snap: 0.13, grab: 0.2, pull: 0.37, drop: 0.39, pouch: 0.7, under: 0.92, ins: 0.92, seat: 1.05, hand: 'top', h0: 1.45, h1: 1.82, h2: 1.96, pose: [1.3, -0.05, -1.3], off: [-0.03, 0.04, 0], hpose: [0.12, 1.0, 0.35], hoff: [-0.02, -0.05, -0.08], aim: [0.42, -0.18] },
  sljr:     { fin: [0.25, 0.6, 0.15], foff: [-0.01, -0.03, -0.04], D: [2.7, 2.7], snap: 0.14, grab: 0.22, pull: 0.38, drop: 0.4, pouch: 0.7, under: 0.9, ins: 0.9, seat: 1.02, pose: [0.36, 0.28, -0.4], off: [-0.01, 0.01, -0.03], aim: [0.2, -0.2] },   // SLEEPING JOE: level-ish mag swap, then coil flick + full bolt cycle
  sniper:   { D: [2.15, 2.7], snap: 0.15, grab: 0.24, pull: 0.42, drop: 0.44, pouch: 0.78, under: 1.0, ins: 1.0, seat: 1.14, hand: 'bolt', h0: 1.52, h1: 1.9, h2: 2.12, pose: [0.72, 0.42, -0.8], off: [-0.01, 0, -0.04], hpose: [0.68, 0.8, 0.12], hoff: [-0.01, -0.01, -0.05], aim: [0.2, -0.2] },
  fusion:   { D: [2.2, 2.3], snap: 0.15, grab: 0.24, pull: 0.4, drop: 0.42, pouch: 0.78, under: 1.02, ins: 1.3, seat: 1.4, hand: 'fist', always: 1, h0: 1.48, h1: 1.62, h2: 1.66, pose: [0.62, 0.15, -0.7], aim: [0.25, -0.25] },
  pumpmag:  { D: [1.65, 2.2], snap: 0.14, grab: 0.22, pull: 0.39, drop: 0.41, pouch: 0.72, under: 0.95, ins: 0.95, seat: 1.07, hand: 'pump', h0: 1.3, h1: 1.62, h2: 1.66, pose: [1.05, -0.1, -1.15], off: [-0.04, 0.0, -0.06], hpose: [0.45, -0.05, -0.35], aim: [0.35, -0.15] },
  sidearm:  { D: [1.5, 1.75], snap: 0.12, drop: 0.14, pouch: 0.42, under: 0.66, seat: 0.8, slap: 0.92, pose: [0.62, -0.05, 0.75], fpose: [1.35, 0, 0.15], off: [-0.06, 0.035, 0.03], aim: [0.35, -0.12] },
  lmg:      { D: [3.4, 3.8], snap: 0.22, open: 0.48, grab: 0.78, pull: 0.93, drop: 0.96, pouch: 1.55, under: 1.85, ins: 1.85, seat: 2.0, belt: 2.3, slam: 2.86, h0: 3.12, h1: 3.28, h2: 3.36,
    poseA: [0.28, 0.5, 0.18], offA: [-0.05, 0.02, -0.02], poseB: [0.62, 0.25, -0.6], offB: [-0.03, 0.05, 0], aim: [0.22, -0.3] },
  launcher: { D: [2.3, 2.3], snap: 0.22, eject: 0.3, pouch: 0.6, above: 0.92, ins: 1.04, seat: 1.2, slapT: 1.4, pose: [-0.1, 0.8, -0.3], off: [-0.06, -0.06, -0.04], aim: [0.0, -0.25] },
};
export const RL_SHELL = { T0: 0.4, per: 0.52, tail: 0.62 };   // pump: roll in, then one shell per 0.52 s from the caddy, rack
// CANT STOP WINNING: slot-machine reload - three reels flicked one by one, each spins down and clunks onto a symbol; two or more
// matching symbols on the payline = thumbs up, otherwise a middle finger at the gun. Strip order mirrors blender/build_csw.py STRIP.
export const RL_SLOT = { D: 4.8, spin: [[0.62, 1.38], [1.5, 2.26], [2.38, 3.14]], ges: [3.3, 4.45] };
export const CSW_STRIP = [['7', '7', 'di', 'bar', 'ch', '7', 'bar', 'ch'], ['ch', 'ch', '7', 'bar', 'di', '7', 'bar', 'tk'], ['bar', 'di', '7', 'ch', 'bar', '7', 'ch', 'bar']];
export const RL_HC = 1.95;                                    // hand cannon: eject vertical, speedloader from below, close pointing left
// a part only counts if real geometry hangs under its bone (an empty placeholder bone is NOT a magazine / cylinder)
export const meshIn = (b) => { let f = false; if (b) b.traverse((m) => { if (m.isMesh) f = true; }); return f; };
export function reloadStyle(g, cls, cfg = {}, has = () => true) {
  if (g === 'csw' || cfg.rk === 'slots') return 'slots';
  if (cfg.rk === 'drum') return 'drum';
  if (cfg.rk === 'rear') return 'ar';   // magazine behind the grip and no top cover: plain rifle reload, whatever the class
  if (g === 'shotgun' || cfg.rk === 'shells' || (cls === 'pump' && !has('mag'))) return 'shells';
  if (g === 'revolver' || cfg.rk === 'cells' || cfg.rk === 'swing' || (cls === 'hcannon' && has('cylinder'))) return 'hcyl';
  if (!has('mag') && (cls === 'launcher' || !RSTY[cls])) return 'launcher';   // fixed-mag rifles keep their own class choreography (hand works the magwell)
  if (cls === 'sidearm' || cls === 'hcannon') return 'sidearm';
  if (cls === 'launcher' || cls === 'lmg') return cls;
  if (cls === 'pump') return 'pumpmag';
  return RSTY[cls] ? cls : 'ar';
}
const handOf = (g, sp, empty) => (sp.hand && (empty || sp.always) && g !== 'sniper' ? sp.hand : null);   // base sniper works its bolt after the reload
// gameplay side of the same choreography: duration and the sound events (seconds)
export function reloadSpec(g, cls, empty, cfg = {}, has = () => true) {
  const st = reloadStyle(g, cls, cfg, has), sp = RSTY[st];
  if (st === 'slots') return { st, D: RL_SLOT.D, ev: [] };
  if (st === 'hcyl') return { st, D: RL_HC, ev: [[0, 'cloth'], [0.1, 'click'], [0.28, 'drop'], [0.95, 'magin'], [1.45, 'rack']] };
  if (!sp) return { st, D: 0, ev: [] };
  if (st === 'sidearm') return { st, D: sp.D[empty ? 1 : 0], ev: [[0, 'cloth'], [sp.drop, 'magout'], [sp.seat - 0.04, 'magin'], ...(empty ? [[sp.slap, 'rack']] : [])] };
  if (st === 'lmg') return { st, D: sp.D[empty ? 1 : 0], ev: [[0, 'cloth'], [sp.open, 'click'], [sp.grab, 'magout'], [sp.seat - 0.05, 'magin'], [sp.belt + 0.2, 'click'], [sp.slam, 'rack'], ...(empty ? [[sp.h1, 'rack']] : [])] };
  if (st === 'launcher') return { st, D: sp.D[0], ev: [[0, 'cloth'], [sp.eject, 'click'], [sp.seat - 0.04, 'magin'], [sp.slapT, 'rack']] };
  const hand = handOf(g, sp, empty), ev = [[0, 'cloth'], [sp.grab, 'magout'], [sp.seat - 0.05, 'magin']];
  if (hand === 'pump') ev.push([sp.h0 + 0.12, 'pump']); else if (hand === 'fist') ev.push([sp.h0 + 0.07, 'magin'], [sp.h0 + 0.12, 'servo']);
  else if (hand === 'slap') ev.push([sp.h0 + 0.05, 'rack']); else if (hand === 'bolt') ev.push([sp.h0 + 0.1, 'rack'], [sp.h2 - 0.1, 'rack']); else if (hand) ev.push([sp.h1, 'rack']);
  return { st, D: sp.D[empty ? 1 : 0], ev, hand };
}
// sprint carry per class (D2 / reference video: the long gun is swung muzzle-left across the body and dropped to the bottom edge;
// sidearms ride up and in with the arm pumping; shoulder launchers tip muzzle-up off the shoulder)
const SPRINT = {
  rifle: [[-0.02, -0.05, -0.06], [-0.14, 1.1, 0.3]], pump: [[-0.02, -0.05, -0.06], [-0.12, 1.06, 0.36]],
  heavy: [[-0.01, -0.06, -0.06], [-0.2, 1.0, 0.26]], side: [[-0.03, -0.05, 0.06], [0.72, 0.38, 0.5]], shoulder: [[0.02, -0.1, 0.06], [0.35, 0.45, 0.15]],
};

// Studio-style reflection environment for the viewmodel: dark surroundings with bright softbox strips and a warm floor bounce,
// so metal shows crisp light/dark reflection bands instead of mirroring a flat grey room.
export function studioEnv(renderer, lux = false) {   // lux = showroom for the Legendary tier: brighter walls and light panels all the way round, so every flat face catches a gleam
  const sc = new THREE.Scene(), box = new THREE.BoxGeometry(1, 1, 1);
  const room = new THREE.Mesh(new THREE.SphereGeometry(20, 32, 16), new THREE.ShaderMaterial({ side: THREE.BackSide, uniforms: {},
    vertexShader: 'varying vec3 p; void main(){ p = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }',
    fragmentShader: 'varying vec3 p; void main(){ float h = normalize(p).y; vec3 c = mix(vec3(0.16,0.13,0.10), vec3(0.05,0.055,0.06), smoothstep(-0.2,0.1,h)); c = mix(c, vec3(0.28,0.33,0.40), smoothstep(0.3,1.0,h)); gl_FragColor = vec4(c,1.0); }' }));
  sc.add(room);
  const strip = (x, y, z, sx, sy, sz, I, col = 0xffffff) => { const m = new THREE.Mesh(box, new THREE.MeshBasicMaterial({ color: new THREE.Color(col).multiplyScalar(I) })); m.position.set(x, y, z); m.scale.set(sx, sy, sz); m.lookAt(0, 0, 0); sc.add(m); };
  strip(0, 9, -2, 14, 0.6, 2.2, 7);            // long overhead softbox along the barrel
  strip(-7, 4, -4, 0.5, 7, 3, 4.5, 0xfff0dc);  // warm key side panel
  strip(7, 3, 2, 0.5, 5, 2, 3, 0xdce8ff);      // cool fill panel
  strip(0, 2, 9, 6, 2, 0.5, 2.2);              // behind-camera panel: highlights on the receiver top
  strip(0, -6, 0, 20, 0.5, 20, 0.7, 0x6a5a48); // floor bounce
  if (lux) { room.material.fragmentShader = 'varying vec3 p; void main(){ float h = normalize(p).y; vec3 c = mix(vec3(0.10,0.08,0.06), vec3(0.24,0.23,0.22), smoothstep(-0.35,0.02,h)); c = mix(c, vec3(0.07,0.08,0.10), smoothstep(0.02,0.3,h)); c = mix(c, vec3(0.34,0.38,0.46), smoothstep(0.45,1.0,h)); gl_FragColor = vec4(c,1.0); }'; room.material.needsUpdate = true;
    for (let i = 0; i < 10; i++) { const a = (i + 0.5) / 10 * Math.PI * 2; strip(9 * Math.cos(a), 1.6, 9 * Math.sin(a), i % 2 ? 0.7 : 1.5, 7.5, 0.3, i % 2 ? 4.2 : 2.4, i % 2 ? 0xfff4e2 : 0xe8f0ff); }
    strip(3.4, 8.6, 0, 0.4, 0.4, 16, 5); strip(-3.4, 8.6, 0, 0.4, 0.4, 16, 5, 0xfff2dc); }
  const t = new THREE.PMREMGenerator(renderer).fromScene(sc, lux ? 0.008 : 0.02).texture; return t;
}

export function createFP(C) {
  const { man, mainBones, GRIP, S, renderer, scene, sun, clips, ORDER, K, sfx, GUNS } = C;
  for (const g in GUNS) if (GUNS[g].sight && FPG[g]) FPG[g].sy = 0;   // explicit sight bone = the real optic centre: no iron-sight drop from a base pistol
  const GRX = ORDER.join('|');
  // ---- viewmodel: a clone of Machino (same meshes/materials), head and legs collapsed, drawn in its own scene
  const vm = skClone(man), vb = {};
  vm.traverse((o) => { if (o.isBone) vb[o.name] = o; if (o.isMesh) { o.castShadow = false; o.receiveShadow = false; o.frustumCulled = false; } });
  const COLLAPSE = ['mixamorigHead', 'mixamorigLeftUpLeg', 'mixamorigRightUpLeg'];
  // arms-only viewmodel: every skinned mesh is classified by the bone most of its vertices follow. Arm/hand meshes stay, gun bodies
  // (skinned to <gun>_root etc., NOT under the SOCKET groups) join that gun's visibility set, torso/belt/legs/head never draw.
  const GUNSK = {};
  vm.traverse((o) => { if (!o.isSkinnedMesh) return; let p = o, inSock = false; while (p) { if (/^SOCKET_/.test(p.name)) inSock = true; p = p.parent; } if (inSock) return;
    const si = o.geometry.attributes.skinIndex, sw = o.geometry.attributes.skinWeight, bones = o.skeleton.bones, votes = {};
    for (let i = 0; i < si.count; i++) { let best = 0, bw = -1; for (let k = 0; k < 4; k++) { const w = sw.getComponent(i, k); if (w > bw) { bw = w; best = si.getComponent(i, k); } }
      const n = bones[best].name, m = n.match(new RegExp('^(' + GRX + ')_')), key = m ? m[1] : /(Arm|ForeArm|Hand)/.test(n) ? 'arm' : 'body'; votes[key] = (votes[key] || 0) + 1; }
    const top = Object.keys(votes).sort((a, b) => votes[b] - votes[a])[0];
    if (top === 'body') o.visible = false; else if (top !== 'arm') (GUNSK[top] = GUNSK[top] || []).push(o);
    if (/Pauldron/i.test(o.name)) o.visible = false; });   // shoulder armour sits at the frame edge on long guns (8/30 showed a pauldron at hip): FP arms start at the upper arm
  const vmScene = new THREE.Scene(); vmScene.add(vm); vmScene.environment = C.studio; vmScene.environmentIntensity = 1.0;
  const key = new THREE.DirectionalLight(0xfff1dd, 2.2), hemi = new THREE.HemisphereLight(0x9fb4c8, 0x2a241c, 0.7); vmScene.add(key, key.target, hemi);
  const rim = new THREE.DirectionalLight(0xb8d0ff, 1.4); rim.position.set(-2, 1.2, -3); vmScene.add(rim, rim.target);   // cool back-rim so edges separate from the range
  const vmCam = new THREE.PerspectiveCamera(54, 1, 0.05, 20);   // near 5 cm: the stock butt passes through the near plane at ADS like a real cheek weld
  const mixer = new THREE.AnimationMixer(vm), base = {};
  for (const k of ['rifle', 'pistol']) { const a = mixer.clipAction(clips['mx_' + k + '_aim']); a.play(); a.timeScale = 0; a.setEffectiveWeight(0); base[k] = a; }
  // arm chain start pose, re-applied every frame before the IK (the paused mixer does not rewrite these bones, so without it the IK
  // warm-started from last frame's answer and the forearm roll drifted). Taken from the aim clips' first key.
  const ARMB = ['Arm', 'ForeArm', 'Hand'].flatMap((k) => ['Left', 'Right'].map((sd) => 'mixamorig' + sd + k)), ARMQ = {};
  for (const k of ['rifle', 'pistol']) ARMQ[k] = ARMB.map((n) => { const t = clips['mx_' + k + '_aim'].tracks.find((tr) => tr.name === n + '.quaternion'); return t ? new THREE.Quaternion().fromArray(t.values, 0) : vb[n].quaternion.clone(); });
  // per-gun hold (solved offline by the QA optimiser, see hold.json): b = torso blade about the right shoulder (rad),
  // z = shoulder slide (m, - = forward), r = support hand roll round the bore axis (rad)
  const HOLD = HOLDJ; const MUZ = {};
  // solved finger grips (contact-solved on each gun's mesh, see dist/anim/hands.js): R/L = fingers+thumb, Ion/Ioff = right index on the
  // trigger / straight along the frame. Stored as local quaternions; converted once.
  const HP = {}; for (const g in HANDJ) { HP[g] = {}; for (const k in HANDJ[g]) { HP[g][k] = {}; for (const n in HANDJ[g][k]) HP[g][k][n] = new THREE.Quaternion().fromArray(HANDJ[g][k][n]); } }
  for (const g in GUNS) if (GUNS[g].wrap && HP[g]) HP[g].L = null;   // two-handed handgun hold: one closed support hand for all of them
  const _qf2 = new THREE.Quaternion(), _qf = new THREE.Quaternion(), _X = V(1, 0, 0);
  const flex = (n, a) => { if (a) vb[n].quaternion.multiply(_qf.setFromAxisAngle(_X, a)); };   // + = curl (Mixamo finger bones bend about local X)
  // gun sockets in the clone
  // mirror pairs: every object under a SOCKET_ in the main model and its twin in the clone (skClone keeps the tree order).
  // The game toggles gun model groups / shell / mag sockets on the main model; the viewmodel copies that state every frame.
  const MIRROR = []; { const a = [], b = []; man.traverse((o) => a.push(o)); vm.traverse((o) => b.push(o));
    const under = (o) => { for (let p = o; p; p = p.parent) if (/^SOCKET_/.test(p.name)) return true; return false; };
    for (let i = 0; i < a.length; i++) if (under(a[i]) && a[i].name === b[i].name) MIRROR.push([a[i], b[i]]); }
  const ownerOf = (o) => { for (let p = o; p; p = p.parent) { const m = /^SOCKET_([a-z0-9]+)/.exec(p.name); if (m && FPG[m[1]]) return m[1]; } return ''; };
  const MIRG = {}; for (const pr of MIRROR) (MIRG[ownerOf(pr[0])] ||= []).push(pr);   // grouped per gun: the per-frame copy only touches the held gun (+ shared props)
  const sock = {}; for (const g of ORDER) { sock[g] = [vm.getObjectByName('SOCKET_' + g), ...(GUNSK[g] || [])]; vm.traverse((o) => { if (o.name.startsWith('SOCKET_' + g + '_')) sock[g].push(o); }); }
  const PARTS = Object.keys(mainBones).filter((n) => new RegExp('^(' + GRX + ')_(bolt|slide|pump|hammer|cylinder|crane|mag|aux|aux2|trigger)$').test(n));
  const REST = {}; for (const n of PARTS) REST[n] = [vb[n].position.clone(), vb[n].quaternion.clone()];
  // cylinder bones sit on the cylinder axis but anywhere along it (some near the muzzle): hands aim at the mesh centre instead
  const CYLC = {}; vm.updateMatrixWorld(true);
  for (const n of PARTS) if (n.endsWith('_cylinder')) { const b = new THREE.Box3().setFromObject(vb[n]); if (!b.isEmpty()) CYLC[n] = vb[n].worldToLocal(b.getCenter(V())); }
  const cylPt = (g) => vb[g + '_cylinder'].localToWorld(CYLC[g + '_cylinder'] ? CYLC[g + '_cylinder'].clone() : V());
  // ---- sight point of every gun in gun-root space (red dot / scope rear lens / iron-sight line), measured on the real meshes
  const SIGHT = {};
  man.updateMatrixWorld(true);
  for (const g of ORDER) {
    const r = GRIP[g].root, inv = r.matrixWorld.clone().invert(), s = man.getObjectByName('SOCKET_' + g); let pt = null;
    const ctr = (o) => { if (!o.geometry) return o.getWorldPosition(V()).applyMatrix4(inv); o.geometry.computeBoundingBox(); return o.geometry.boundingBox.getCenter(V()).applyMatrix4(o.matrixWorld).applyMatrix4(inv); };
    const lenses = []; s.traverse((o) => { if (o.name.startsWith('OpticDot')) pt = ctr(o); if (/^OpticLens/.test(o.name)) lenses.push(ctr(o)); });
    { const sb = man.getObjectByName(g + '_sight'); if (sb) pt = ctr(sb); }   // explicit sight point (third series)
    if (g === 'sniper' && lenses.length) { lenses.sort((a, b) => b.y - a.y); pt = lenses[0]; }      // scope: rear lens on the view axis
    if (!pt) { const box = new THREE.Box3(); s.traverse((o) => { if (o.isMesh && o.visible) { o.geometry.computeBoundingBox(); box.union(o.geometry.boundingBox.clone().applyMatrix4(inv.clone().multiply(o.matrixWorld))); } });
      pt = V(0, box.max.y - 0.01, box.max.z + 0.002); }                          // irons: top of the slide, rear sight
    SIGHT[g] = pt;
  }
  // gun basis in camera space: barrel (-Y gun) forward (-Z cam), top (+Z gun) up (+Y cam)
  const QB = new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(V(-1, 0, 0), V(0, 0, 1), V(0, 1, 0)));
  // rocket launchers: fit by the gun's own bounding box - the tube's rear end sits just behind/right of the eye on the shoulder,
  // so every launcher (0.6-1.3 m long) frames the same way regardless of where its sight point is
  const RLB = {};
  const rlBox = (g) => RLB[g] || (RLB[g] = (() => { const root = vb[g + '_root']; root.updateMatrixWorld(true); const inv = root.matrixWorld.clone().invert(), b = new THREE.Box3(), m4 = new THREE.Matrix4();
    sock[g].forEach((s) => s && s.traverse((o) => { if (!o.isMesh || !o.geometry) return; if (!o.geometry.boundingBox) o.geometry.computeBoundingBox(); b.union(o.geometry.boundingBox.clone().applyMatrix4(m4.multiplyMatrices(inv, o.matrixWorld))); }));
    return b; })());
  const rlPos = (g, T) => { const b = rlBox(g); if (b.isEmpty()) return V(...T); const c = b.getCenter(V()), rear = V(c.x, b.max.y, c.z).applyQuaternion(QB); return V(T[0] - rear.x, T[1] - rear.y, T[2] - rear.z); };
  const RLU = {};   // physical sight unit per rocket launcher, built once from the gun's own box (before it is added, so it does not grow the box)
  const rlUnit = (g) => { if (g in RLU) return RLU[g]; const b = rlBox(g).clone(); const u = buildRlsUnit(THREE, g, b); if (u) { vb[g + '_root'].add(u); useBakedRls(THREE, u, g); } return (RLU[g] = u); };
  // third person: the same sight unit on the body-held gun (same root-local frame as the viewmodel clone)
  const TPU = {};
  const tpsVis = () => { for (const k in TPU) { const u = TPU[k]; if (!u) continue; const so = u.parent && u.parent.getObjectByName('SOCKET_' + k); let v = !!so; for (let p = so; p && v; p = p.parent) if (!p.visible) v = false; if (v) { let m = false; so.traverse((o) => { if (o.isMesh && o.visible) m = true; }); v = m; } u.visible = v; } };
  const tpsSight = (g) => { tpsVis(); if (!g || g in TPU || !FPG[g] || !FPG[g].rsight) return; const tr = man.getObjectByName(g + '_root'); if (!tr) return;
    const u = buildRlsUnit(THREE, g, rlBox(g).clone()); TPU[g] = u; if (!u) return; u.name = 'RlsTPS_' + g; tr.add(u); useBakedRls(THREE, u, g);
    u.traverse((o) => { if (o.isMesh) o.castShadow = true; }); };
  const RL_HIP = [0.21, -0.13, 0.14], RL_ADS = [0.33, -0.2, 0.12];
  const hipPos = (g) => { if (FPG[g].rsight) return rlPos(g, window.__rlHip?.[g] || FPG[g].rlHip || RL_HIP); const [nx, ny, z] = FPG[g].hip, o = SIGHT[g].clone().applyQuaternion(QB), zs = -(z + o.z), t = Math.tan(THREE.MathUtils.degToRad(27));
    return V(nx * t * Math.min(vmCam.aspect || 1.6, 1.78) * zs - o.x, ny * t * zs - o.y, z); };
  // ADS: sight on the view axis with the grip at a real shoulder-stock distance (adsZ) - never a fixed eye relief, which put the
  // gauntlet 9 cm from the eye and hid the gun
  const adsPos = (g) => { const o = SIGHT[g].clone().applyQuaternion(QB);
    if (FPG[g].rsight) return rlPos(g, window.__rlAds?.[g] || FPG[g].rlAds || RL_ADS);   // rocket ADS: tube stays on the shoulder, pushed to the right edge; the screen sight overlay takes the eye line
    return V(-o.x, -o.y - (FPG[g].sy || 0), -FPG[g].adsZ); };

  // ---- IK helpers (same analytic two-bone solver as the third-person rig)
  const _a = V(), _b = V(), _c = V(), _t = V(), _qa = new THREE.Quaternion(), _qb = new THREE.Quaternion();
  function rotWorld(b, dq) { b.getWorldQuaternion(_qa); _qa.premultiply(dq); b.parent.getWorldQuaternion(_qb).invert(); b.quaternion.copy(_qb.multiply(_qa)); b.updateMatrixWorld(true); }
  function ik(up, lo, hand, t, w = 1) {
    up.getWorldPosition(_a); lo.getWorldPosition(_b); hand.getWorldPosition(_c);
    const lab = _b.distanceTo(_a), lbc = _c.distanceTo(_b), lat = THREE.MathUtils.clamp(_t.copy(t).sub(_a).length(), 0.01, (lab + lbc) * 0.999);
    const axis = V().subVectors(_b, _a).cross(V().subVectors(_c, _b)); if (axis.lengthSq() < 1e-8) axis.set(0, 0, 1); axis.normalize();
    const curB = V().subVectors(_a, _b).angleTo(V().subVectors(_c, _b));
    const wantB = Math.acos(THREE.MathUtils.clamp((lab * lab + lbc * lbc - lat * lat) / (2 * lab * lbc), -1, 1));
    rotWorld(lo, new THREE.Quaternion().setFromAxisAngle(axis, (curB - wantB) * w)); hand.getWorldPosition(_c);
    // aim the upper arm: shortest arc via a point biased downward, so targets far behind the start pose (pouch, mag) never flip the arc
    const cd = _c.sub(_a).normalize(), td = _t.copy(t).sub(_a).normalize(), mid = V().addVectors(cd, td).add(V(0, -0.45, 0)).normalize();
    rotWorld(up, new THREE.Quaternion().slerp(new THREE.Quaternion().setFromUnitVectors(mid, td).multiply(new THREE.Quaternion().setFromUnitVectors(cd, mid)), w));
  }
  // swing the elbow around the shoulder->hand line toward a pole direction (D2 arms: elbows hang down, forearms rise from below)
  function pole(up, lo, t, dir, w = 1) {
    up.getWorldPosition(_a); lo.getWorldPosition(_b); const ax = V().subVectors(t, _a).normalize();
    const e = V().subVectors(_b, _a), v1 = e.addScaledVector(ax, -e.dot(ax)), v2 = dir.clone().addScaledVector(ax, -dir.dot(ax));
    if (v1.lengthSq() < 1e-8 || v2.lengthSq() < 1e-8) return; v1.normalize(); v2.normalize();
    const ang = Math.atan2(V().crossVectors(v1, v2).dot(ax), v1.dot(v2)) * w; rotWorld(up, new THREE.Quaternion().setFromAxisAngle(ax, ang));
  }
  // bind-pose finger rotations (straight fingers), read once from the skeleton's inverse bind matrices
  let FQ0 = null;
  function bindFingers() { FQ0 = {}; let sk = null; vm.traverse((o) => { if (!sk && o.isSkinnedMesh && o.skeleton.bones.some((b) => b.name === 'mixamorigLeftHandIndex1')) sk = o.skeleton; });
    if (!sk) return; const W = {}; sk.bones.forEach((b, i) => { W[b.name] = sk.boneInverses[i].clone().invert(); });
    for (const b of sk.bones) if (/LeftHand(Thumb|Index|Middle|Ring|Pinky)[123]$/.test(b.name) && b.parent && W[b.parent.name]) {
      const m = W[b.parent.name].clone().invert().multiply(W[b.name]), q = new THREE.Quaternion(); m.decompose(V(), q, V()); FQ0[b.name] = q; } }
  // left-hand gestures: 'point' (index out), 'thumb' (thumbs up), 'middle' (middle finger); curled fingers bend about local X
  const GEST = { point: { Index: 0, Middle: 1.5, Ring: 1.55, Pinky: 1.6, Thumb: 0.7 }, thumb: { Index: 1.55, Middle: 1.6, Ring: 1.6, Pinky: 1.6, Thumb: window.__thb ?? -0.5 },
    fist: { Index: 1.6, Middle: 1.62, Ring: 1.62, Pinky: 1.62, Thumb: 0.95 }, cup: { Index: 0.72, Middle: 0.78, Ring: 0.82, Pinky: 0.86, Thumb: 0.35 }, flat: { Index: 0.12, Middle: 0.1, Ring: 0.12, Pinky: 0.18, Thumb: 0.1 },
    middle: { Index: 1.55, Middle: 0, Ring: 1.6, Pinky: 1.6, Thumb: 0.8 } };
  function gesture(kind, w, handQ) { if (!FQ0) bindFingers(); if (!w || !GEST[kind]) return;
    if (handQ) setWorldRot(vb.mixamorigLeftHand, handQ(), w);
    for (const f in GEST[kind]) for (let j = 1; j <= 3; j++) { const n = 'mixamorigLeftHand' + f + j, b = vb[n]; if (!b || !FQ0[n]) continue;
      const c = GEST[kind][f] * (f === 'Thumb' ? (j === 1 ? 0.3 : 0.8) : j === 1 ? 0.95 : j === 2 ? 1.1 : 0.8);
      const tq = FQ0[n].clone().multiply(new THREE.Quaternion().setFromAxisAngle(f === 'Thumb' ? (window.__thax ? V(...window.__thax) : V(0, 0, -1)) : V(1, 0, 0), c));
      b.quaternion.slerp(tq, w); }
    if (kind === 'thumb' || kind === 'middle') {   // aim the raised digit straight up the screen (measured, so it holds whatever the rig's bind axes are)
      const h = vb.mixamorigLeftHand, f = kind === 'thumb' ? 'Thumb' : 'Middle'; h.updateMatrixWorld(true);
      const a = vb['mixamorigLeftHand' + f + '1'].getWorldPosition(V()), b = vb['mixamorigLeftHand' + f + '3'].getWorldPosition(V()), td = b.sub(a).normalize();
      const cq = vmCam.getWorldQuaternion(new THREE.Quaternion()), want = V(0, 1, 0).applyQuaternion(cq).addScaledVector(V(0, 0, 1).applyQuaternion(cq), kind === 'middle' ? -0.25 : 0).normalize();
      const nq = new THREE.Quaternion().setFromUnitVectors(td, want).multiply(h.getWorldQuaternion(new THREE.Quaternion())); setWorldRot(h, nq, w); } }
  function setWorldRot(b, q, w = 1) { b.getWorldQuaternion(_qa).slerp(q, w); b.parent.getWorldQuaternion(_qb).invert(); b.quaternion.copy(_qb.multiply(_qa)); b.updateMatrixWorld(true); }
  // forearm pronation: a real wrist barely twists, the radius rolls round the ulna along the whole forearm. Mixamo has no twist
  // bones, so after the hand is set, roll the forearm about its own axis by part of the hand's twist and re-seat the hand exactly.
  const _tq = new THREE.Quaternion(), _Y = V(0, 1, 0);
  function spreadTwist(fore, hand, f) { const q = hand.quaternion, tw = 2 * Math.atan2(q.y, q.w), a = Math.atan2(Math.sin(tw), Math.cos(tw)) * f; if (Math.abs(a) < 1e-3) return;
    hand.getWorldQuaternion(_tq); fore.quaternion.multiply(new THREE.Quaternion().setFromAxisAngle(_Y, a)); fore.updateMatrixWorld(true); setWorldRot(hand, _tq.clone()); }

  // ---- state
  vm.updateMatrixWorld(true); const ARM = vb.mixamorigLeftArm.getWorldPosition(V()).distanceTo(vb.mixamorigLeftForeArm.getWorldPosition(V())) + vb.mixamorigLeftForeArm.getWorldPosition(V()).distanceTo(vb.mixamorigLeftHand.getWorldPosition(V()));
  const F = { ads: 0, sprint: 0, lowW: 1, crouch: 0, slide: 0, air: 0, bob: 0, t: 0, lastShot: 0, lastYaw: S.yaw, lastPitch: S.pitch,
    sway: V(), swayV: V(), inert: V(), rec: new Float32Array(6), recV: new Float32Array(6), kick: { p: 0, y: 0, pv: 0, yv: 0 }, inspectT: -99, lastGun: null };
  const out = { kick: F.kick, FPG, SIGHT, cam: { y: 0, roll: 0 } };
  let DT = 1 / 60; const GRAV = V(0, -9.8, 0), _icq = new THREE.Quaternion();   // frame step + world gravity in camera space (falling mags)
  const flash = new THREE.Sprite(new THREE.SpriteMaterial({ map: C.flashTex, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, toneMapped: false })); flash.visible = false; vmScene.add(flash);
  let flashT = 0;
  const scopeEl = document.createElement('div'); scopeEl.id = 'scope';
  scopeEl.style.cssText = 'position:fixed;inset:0;pointer-events:none;display:none;background:radial-gradient(circle at 50% 50%,transparent 0,transparent 31vmin,#000 31.5vmin);';
  scopeEl.innerHTML = '<div style="position:absolute;left:50%;top:19vmin;bottom:19vmin;width:1px;background:#000"></div><div style="position:absolute;top:50%;left:calc(50% - 31vmin);right:calc(50% - 31vmin);height:1px;background:#000"></div><div style="position:absolute;left:calc(50% - 2px);top:calc(50% - 2px);width:4px;height:4px;border-radius:50%;background:#e22"></div>';
  document.body.appendChild(scopeEl);
  // ADS reticles: per gun lens meshes (clip window), dot meshes (hidden while the overlay reticle is up), style + colour
  const NOTUN = new Set(['prd', 'pdw', 'ptb', 'ptl', 'pkp', 'otb', 'irbk', 'nmg', 'mmv', 'mtd', 'mgj', 'mgm', 'lcf', 'lhu', 'lbs', 'lkc', 'lbt', 'krk', 'knm', 'kgp', 'jsm', 'jkg', 'imc', 'hgg', 'gti', 'gdn', 'fou', 'ftl', 'ezm', 'dkh', 'ddo', 'dgm', 'nob', 'fcb', 'cnb', 'brb', 'bdl', 'bls', 'bkc', 'bab', 'bel', 'bcb', 'azz', 'asm', 'art', 'ana', 'abd', 'asr', 'wdm', 'wke', 'vsp', 'thc', 'tmk', 'shi', 'rbz', 'rwb', 'pnk', 'ops', 'mna', 'mse', 'mam', 'lzb', 'kbl', 'hyl', 'hgl', 'hns', 'fng', 'fal', 'dom', 'dog', 'cyc', 'cob', 'bdg', 'bby', 'atm', 'anr', 'lot', 'ltm', 'icn', 'dyb', 'pat', 'pain', 'vgd', 'crs', 'bhn', 'jir', 'bmx', 'hol', 'spz', 'wkb', 'bfb', 'ddn', 'tkd', 'tim', 'wdc', 'mag', 'six', 'cpk', 'cga', 'bps', 'src', 'odr', 'cdb', 'hmb', 'bal', 'ped']);   // open modelled sights: nothing is cut out of the view, the reticle floats in the real window
  const SIGHTS = createSights(THREE), OPT = {};
  const TUN = { uTunR: { value: 0 }, uTunC: { value: new THREE.Vector2() } }, TUN_R = 0.11;   // sight window radius (fraction of screen height)
  let TUNG = null; const tunPatch = (mt) => { if (!mt || mt.userData.tun) return; mt.userData.tun = 1; const prev = mt.onBeforeCompile;
    mt.onBeforeCompile = (sh, r) => { if (prev) prev.call(mt, sh, r); sh.uniforms.uTunR = TUN.uTunR; sh.uniforms.uTunC = TUN.uTunC;
      sh.fragmentShader = 'uniform float uTunR; uniform vec2 uTunC;\n' + sh.fragmentShader.replace('void main() {', 'void main() {\n  if (uTunR > 0.0 && distance(gl_FragCoord.xy, uTunC) < uTunR) discard;'); };
    const k = mt.customProgramCacheKey ? mt.customProgramCacheKey.bind(mt) : () => ''; mt.customProgramCacheKey = () => k() + '|tun'; mt.needsUpdate = true; };
  for (const g of ORDER) { const lenses = [], dots = [], om = [], holo = [], eye = []; let opt = false;
    sock[g].forEach((s) => s && s.traverse((o) => { if (!o.isMesh) return; if (/^(Optic|Scope|Sight)(?!s)/.test(o.name) && !/Dot/.test(o.name)) om.push(o); if (/^OpticLens/.test(o.name) || ((g === 'irbk' || g === 'otb' || g === 'ptl' || g === 'ptb' || g === 'pcm' || g === 'pkh' || g === 'prd') && o.name === 'OpticGlass')) lenses.push(o); if ((g === 'otb' || g === 'ptl') && /^(Glow2|GlowAlt)/.test(o.name)) holo.push(o); if ((g === 'pdw' || g === 'prd') && o.name === 'Glow3') holo.push(o); if (o.name === 'Glow3b') { eye.push(o); o.visible = false; } if (o.name === 'OpticDot') dots.push(o); if (/^(Optic|OpticLens|OpticDot|Scope)$/.test(o.name)) opt = true; }));
    const cf = C.GUNS[g] || {}, col = cf.rcol ? cf.rcol : g === 'harrow' ? 0xffa818 : g === 'src' ? 0x30e0c0 : cf.purple ? 0xb070ff : cf.energy && cf.fcol ? cf.fcol : 0xff3a28;
    const sty = sightStyle(g, opt, !!FPG[g].scope); OPT[g] = { lenses, dots, om, holo, eye, glass: om.filter((m) => /Glass|Lens/.test(m.name)).concat(lenses), style: FPG[g].win ? 'win' : sty === 'win' && NOTUN.has(g) ? 'holo' : sty, col }; }

  function eul(p, y, r) { return new THREE.Quaternion().setFromEuler(new THREE.Euler(p, y, r, 'YXZ')); }
  function track(keys, t) {                                // keyframes [t, px,py,pz, rp,ry,rr], smooth between keys
    if (t <= keys[0][0]) return keys[0].slice(1); for (let i = 1; i < keys.length; i++) if (t <= keys[i][0]) {
      const a = keys[i - 1], b = keys[i], u = sm(t, a[0], b[0]); return a.slice(1).map((v, j) => lerp(v, b[j + 1], u)); }
    return keys.at(-1).slice(1);
  }
  out.inspect = () => { if (!S.gun || S.busy || S.ads || S.sprint) return; F.inspectT = S.time; sfx('cloth'); };
  out.resize = (w, h) => { vmCam.aspect = w / h; vmCam.updateProjectionMatrix(); };
  const zl = () => F.zl || 1;   // zoom level picked with the wheel while aiming (x1 / x1.4 / x2), glides between levels
  out.fov = () => { const g = S.gun, sp = 7 * THREE.MathUtils.clamp(F.sprint, 0, 1.1) * (1 - F.ads);   // sprint widens the view a little (speed read)
    return (g ? lerp(72, 2 * Math.atan(Math.tan(36 * Math.PI / 180) / (FPG[g].zoom * zl())) * 180 / Math.PI, F.ads) : 72) + sp; };   // Destiny-style: ADS FOV = hip FOV / zoom magnification (tan-space)
  out.under = (th, gl) => { const k = Math.min(1, th + 0.35 * gl) * (0.9 + 0.1 * Math.sin(F.t * 43)); rim.intensity = 1.4 + 2.6 * k; rim.position.set(-2 + 2 * k, 1.2 - 4.2 * k, -3 + 2 * k); rim.color.setRGB(0.48 - 0.2 * k, 0.63, 1); };   // boot jets light the gun from below
  out.scoped = () => S.gun && FPG[S.gun].scope && F.ads > 0.93;

  const PARK = { g: null, p: new Map() };
  out.update = function (dt, mainCam) {
    const g = S.gun; if (!g) return; const P = FPG[g], G = GRIP[g]; F.t += dt;
    DT = Math.min(dt, 0.05); GRAV.set(0, -9.8, 0).applyQuaternion(_icq.copy(mainCam.quaternion).invert());
    if (g !== F.lastGun) { F.lastGun = g; F.rec.fill(0); F.recV.fill(0); }
    const swapG = PARK.g !== g; if (swapG) for (const [a, b] of MIRROR) b.visible = a.visible; else { for (const k of [g, '']) if (MIRG[k]) for (const [a, b] of MIRG[k]) b.visible = a.visible; }
    if (PARK.g !== g) { PARK.g = g; for (const n of ORDER) { const r = vb[n + '_root']; if (!r) continue;   // perf: only the held gun stays in the viewmodel graph -
        if (n === g) { if (!r.parent && PARK.p.get(r)) PARK.p.get(r).add(r); } else if (r.parent) { PARK.p.set(r, r.parent); r.parent.remove(r); } } }   // IK matrix updates no longer walk 186 hidden guns
    for (const n of swapG ? ORDER : [g]) for (const s of sock[n]) if (n !== g) s.visible = false; else if (/^SOCKET_[a-z]+$/.test(s.name) || s.isMesh) { s.visible = true; if (!s.isMesh) for (const c of s.children) if (!/^SOCKET_/.test(c.name)) c.visible = true; }   // FP: the gun model is in the hand for the whole draw (no holster grab hide)
    // ---- inputs -> smoothed layer weights
    const reloading = S.busy && S.reloadKind === g && S.time - S.reloadT < (S.reloadDur || 0) + 0.05;
    const inspecting = S.time - F.inspectT < P.inspect.at(-1)[0];
    if (inspecting && (S.trigger || S.ads || S.sprint || S.busy)) F.inspectT = -99;
    F.ads = THREE.MathUtils.damp(F.ads, S.ads && !S.busy ? 1 : 0, P.scope ? 9 : 13 / P.mass, dt);
    // sprint: a sprung blend (in ~0.15 s with a slight overshoot, like the reference), suppressed while reloading. Leaving a sprint
    // throws the gun forward (momentum) and it settles; exertion builds over ~4 s of sprinting and fades over ~6 s (heavier breathing)
    const spT = S.sprint && !reloading ? 1 : 0;
    { const k = 260, c = 2 * Math.sqrt(k) * 0.72, h = Math.min(dt, 0.05) / 2; for (let i = 0; i < 2; i++) { F.spV = (F.spV || 0) + ((spT - F.sprint) * k - (F.spV || 0) * c) * h; F.sprint += F.spV * h; } }
    if (F.spPrev !== undefined && spT !== F.spPrev && F.rs) { if (spT) F.rs.w.add(V(0.25, 0.35, 0.15)); else { F.rs.v.add(V(0, -0.02, -0.22)); F.rs.w.add(V(-0.7, -0.25, 0.35)); } }
    F.spPrev = spT; F.exert = THREE.MathUtils.clamp((F.exert || 0) + (S.sprint ? dt / 4 : -dt / 6), 0, 1);
    F.crouch = THREE.MathUtils.damp(F.crouch, S.crouch ? 1 : 0, 8, dt); F.slide = THREE.MathUtils.damp(F.slide, S.move === 'slide' ? 1 : 0, 10, dt);
    F.air = THREE.MathUtils.damp(F.air, S.airborne && !S.wr ? 1 : 0, 8, dt);
    { const on = S.wr && (S.wrPre || 0) < -0.4 && F.ads < 0.1 && !S.ads && !S.trigger && !S.busy && !S.one && S.time - (F.shotT ?? -9) > 0.6; F.wl = THREE.MathUtils.damp(F.wl || 0, on ? 1 : 0, on ? 11 : 17, dt); if (F.wl < 0.004) F.wl = 0; F.wr = THREE.MathUtils.damp(F.wr || 0, S.wr ? S.wrPre : 0, 9, dt); }   // wall run: the free hand reaches for a wall on the left
    F.climb = THREE.MathUtils.damp(F.climb || 0, S.climbing && !S.mantle ? 1 : 0, 14, dt);                 // wall-climb: gun tucked low-right
    { const M = S.mantle, u = M ? Math.min(1, M.t / M.T) : 0; F.mant = THREE.MathUtils.damp(F.mant || 0, M ? Math.sin(Math.PI * Math.min(1, u * 1.15)) : 0, 18, dt); }
    F.cph = (F.cph || 0) + dt * 9 * F.climb;
    // draw / put-away from the gameplay clip progress
    let low = 0, drawP = 1, drawing = false; const a = S.one;
    if (a && /equip|holster/.test(a.getClip().name)) { const t = a.time / a.getClip().duration, p = a.timeScale < 0 ? 1 - t : t; drawing = S.drawing;
      // FP draws are fast (pro range 0.5-0.8 s) even when the TPS clip is long: progress = max(clip, wall time / drawTime)
      const key = S.gun + a.getClip().name; if (F.drawKey !== key) { F.drawKey = key; F.drawT0 = S.time; }
      const dT = window.__drawTime ? window.__drawTime(S.gun) : 0.5; drawP = drawing ? Math.max(p, Math.min(1, (S.time - F.drawT0) / dT)) : p;
      // D2 swap: the new gun sweeps up from below-right - position eases out fast, rotation trails it and overshoots a touch
      // before settling; the old gun drops away accelerating (ease-in)
      const cl = (x) => Math.min(1, Math.max(0, x)), eo = (x) => 1 - (1 - x) ** 3, eb = (x, k = 1.7) => 1 + (k + 1) * (x - 1) ** 3 + k * (x - 1) ** 2;
      if (drawing) { low = 1 - eo(cl(drawP / 0.65)); F.lowR = 1 - eb(cl((drawP - 0.04) / 0.8)); }
      else { low = cl(p / 0.85) ** 2.2; F.lowR = low; } }
    else F.lowR = 0;
    F.lowW = low;
    if (drawing && (F.dPrev || 0) < 0.7 && drawP >= 0.7 && F.rs) { F.rs.v.add(V(0, -0.035, 0.01)); F.rs.w.add(V(-0.22, 0.04, 0.12)); }   // arrival: the hands catch the weight
    F.dPrev = drawing ? drawP : 0;
    // ---- sway / inertia (heavier guns lag more), bob from distance travelled, breathing
    let dyaw = S.yaw - F.lastYaw; dyaw = Math.atan2(Math.sin(dyaw), Math.cos(dyaw)); const dp = S.pitch - F.lastPitch; F.lastYaw = S.yaw; F.lastPitch = S.pitch;
    const sw = (1 - F.ads * 0.7) * P.mass;
    const tgt = V(THREE.MathUtils.clamp(dyaw / Math.max(dt, 1e-3) * 0.02 * sw, -0.14, 0.14), THREE.MathUtils.clamp(-dp / Math.max(dt, 1e-3) * 0.02 * sw, -0.1, 0.1), 0);
    F.swayV.addScaledVector(V().subVectors(tgt, F.sway), 140 / P.mass * dt).multiplyScalar(Math.exp(-14 * dt)); F.sway.addScaledVector(F.swayV, dt);
    const fw = V(Math.sin(S.yaw), 0, Math.cos(S.yaw)), rt = V(-Math.cos(S.yaw), 0, Math.sin(S.yaw));
    const vx = S.vel.dot(rt), vz = S.vel.dot(fw), spd = Math.hypot(vx, vz);
    F.inert.x = THREE.MathUtils.damp(F.inert.x, THREE.MathUtils.clamp(vx, -6, 6), 6, dt); F.inert.z = THREE.MathUtils.damp(F.inert.z, THREE.MathUtils.clamp(vz, -6, 6), 6, dt);
    const sprW = THREE.MathUtils.clamp(F.sprint, 0, 1.1), jogW = 1 - Math.min(1, sprW);
    if ((!S.airborne || S.wr) && S.move !== 'slide') F.bob += dt * spd * lerp(1.9, 1.65, Math.min(1, sprW));   // phase per metre: ~0.37 s steps jogging, ~0.3 s sprinting
    const bobA = Math.min(spd / 4.4, 1.45) * P.bob * (1 - 0.8 * F.ads) * (1 - F.air) * jogW;
    const sA = Math.min(spd / 6.3, 1.2) * sprW * (P.bob || 1) * (1 - F.air) * (1 - 0.6 * (F.rlInn || 0)), c3 = Math.abs(Math.cos(F.bob)) ** 3;   // sprint bob: sharp foot-plant dips
    const breathe = (1 - 0.6 * F.ads) * (P.scope ? 1.8 : 1);
    // ---- recoil springs: [back, up(rot), roll, yaw, up(pos), -]
    if ((S.shotN || 0) !== F.lastShot) { F.lastShot = S.shotN || 0; F.shotT = S.time; const r = S.gun === 'fbe' ? [0.0022, 0.0012, 0.002, 0.003, 0.0006, 0, 0, 0.0012] : P.rec, ads = 1 - 0.45 * F.ads, sgn = Math.random() < 0.5 ? -1 : 1;
      F.recV[0] += r[0] * 40 * ads; F.recV[1] += r[1] * 40 * ads; F.recV[2] += r[2] * 40 * sgn * ads; F.recV[3] += r[3] * 40 * (Math.random() * 2 - 1); F.recV[4] += r[4] * 40 * ads;
      F.kick.pv += r[7] * 30; F.kick.yv += r[7] * 12 * (Math.random() * 2 - 1);
      flashT = 0.045; F.inspectT = -99; }
    for (let s = 0; s < 2; s++) { const h = dt / 2; for (let i = 0; i < 5; i++) { F.recV[i] += (-P.rec[5] * F.rec[i] - P.rec[6] * F.recV[i]) * h; F.rec[i] += F.recV[i] * h; } }
    F.kick.pv += (-90 * F.kick.p - 16 * F.kick.pv) * dt; F.kick.p += F.kick.pv * dt; F.kick.yv += (-90 * F.kick.y - 16 * F.kick.yv) * dt; F.kick.y += F.kick.yv * dt;

    // ---- compose the gun transform (camera space)
    const pos = hipPos(g).lerp(adsPos(g), F.ads); // hip: barrel converges on the crosshair point (CONV m ahead) - yaw/pitch from where the sight sits on screen, no cant
    const so = SIGHT[g].clone().applyQuaternion(QB).add(hipPos(g)), CONV = 12, hw = P.rsight ? 1 : 1 - F.ads;
    let rp = Math.atan2(-so.y, CONV + so.z) * hw, ry = Math.atan2(so.x, CONV + so.z) * hw, rr = 0;
    if (P.rsight) { rp = 0.015; ry = 0.035; rr = -0.03; }   // tube parallel to the view, toed in a touch toward the crosshair
    const add = (o, r, w) => { if (Math.abs(w) < 1e-4) return; pos.x += o[0] * w; pos.y += o[1] * w; pos.z += o[2] * w; rp += r[0] * w; ry += r[1] * w; rr += r[2] * w; };
    { const sp = sprintOf(g); add(sp[0], sp[1], F.sprint * (1 - F.ads)); }
    add(P.lower[0], [0, 0, 0], F.lowW); add([0, 0, 0], P.lower[1], F.lowR);
    add([-0.03, -0.01, 0], [0, 0, 0.08], F.crouch * (1 - F.ads)); add([-0.05, -0.025, 0.03], [0.04, 0.03, 0.62], F.slide * (1 - F.ads));   // slide: gun canted over
    if (S.feel) { const M = S.feel.out, c = 1 - F.climb; pos.x += M.pos[0] * c; pos.y += M.pos[1] * c; pos.z += M.pos[2]; rp += M.rot[0] * c; rr += M.rot[2] * c; }   // jump / fall / flight / landing springs (movefeel.js)
    add([0.05, -0.15, 0.05], [-0.55, 0.25, 0.6], F.climb); pos.y += Math.sin(F.cph) * 0.018 * F.climb; rr += Math.sin(F.cph) * 0.05 * F.climb;   // hand-over-hand
    add([0.02, -0.13, 0.04], [-0.65, 0.1, 0.25], F.mant); { const a = Math.abs(F.wr || 0) * (1 - F.ads); add([-0.012 * Math.sign(F.wr || 0), -0.012, 0.012], [0.03, 0, 0.1 * Math.sign(F.wr || 0)], a); }
    // sway + inertia + bob + breathing
    ry += F.sway.x; rp += F.sway.y; pos.x -= F.sway.x * 0.12; pos.y -= F.sway.y * 0.1;
    pos.x -= F.inert.x * 0.004 * (1 - 0.7 * F.ads); rr -= F.inert.x * 0.018 * (1 - 0.7 * F.ads); pos.z += F.inert.z * 0.003 * (1 - 0.7 * F.ads);
    pos.x += Math.sin(F.bob) * 0.011 * bobA; pos.y += -Math.abs(Math.cos(F.bob)) * 0.009 * bobA + 0.0045 * bobA; rr += Math.sin(F.bob) * 0.022 * bobA; rp += Math.sin(2 * F.bob) * 0.012 * bobA;
    // sprint: figure-8 (side sway once per stride, dip on every foot plant), roll and yaw lag the step, muzzle nods on the plant
    pos.x += Math.sin(F.bob) * 0.026 * sA; pos.y += (0.5 - c3) * 0.03 * sA; pos.z += (0.5 - c3) * 0.008 * sA;
    rr += Math.sin(F.bob - 0.35) * 0.1 * sA; ry += Math.sin(F.bob) * 0.06 * sA; rp += (c3 - 0.5) * 0.07 * sA;
    out.cam.y = ((0.5 - c3) * 0.014 * sA + (0.64 - Math.abs(Math.cos(F.bob))) * 0.004 * bobA) * (1 - F.ads); out.cam.roll = Math.sin(F.bob - 0.5) * 0.007 * sA;
    out.cam.y += Math.sin(F.cph) * 0.012 * F.climb - 0.06 * F.mant; out.cam.roll += Math.sin(F.cph) * 0.012 * F.climb + 0.015 * F.mant;   // climb rhythm / pull-over dip   // subtle head bob / roll (kept small: motion sickness)
    // breathing ~0.27 Hz at rest, up to ~0.55 Hz and 3x deeper after a long sprint
    const ex = F.exert || 0, bAmp = breathe * (1 + 2.2 * ex); F.bph = (F.bph || 0) + dt * (1.7 + 1.75 * ex);
    pos.y += Math.sin(F.bph) * 0.0018 * bAmp; rp += Math.sin(F.bph + 0.6) * 0.004 * bAmp; ry += Math.sin(F.t * 0.9) * 0.003 * breathe;
    // recoil
    pos.z += F.rec[0]; pos.y += F.rec[4]; rp += F.rec[1]; rr += F.rec[2]; ry += F.rec[3];
    // charge rifle spool-up: brace and tremble
    if (S.charging) { pos.z += 0.01; rp += (Math.random() - 0.5) * 0.008; ry += (Math.random() - 0.5) * 0.008; pos.y -= 0.006; }
    // draw flourishes
    if (drawing) { if (P.draw === 'twirl') rr += (1 - sm(drawP, 0.1, 0.8)) * Math.PI * 2; if (P.draw === 'flip') rp += (1 - sm(drawP, 0.1, 0.7)) * -1.2; if (P.draw === 'heavy') rp += bump(drawP, 0.6, 0.78, 0.98) * 0.06; }
    // inspect
    if (inspecting) { const k = track(P.inspect, S.time - F.inspectT); pos.x += k[0]; pos.y += k[1]; pos.z += k[2]; rp += k[3]; ry += k[4]; rr += k[5]; }
    // reloads
    // the reload pose is a target the gun springs toward (it has mass: lag + a little overshoot), every impact
    // (mag release, seat slap, shell push, cylinder flick, bolt drop) kicks the spring, and a slow hand-held drift rides on top
    const RL = S.act ? actPose(g, S.act, dt) : reloading ? reloadPose(g, P) : null; LEGK.visible = false;
    const rs = F.rs || (F.rs = { p: V(), v: V(), r: V(), w: V() });
    if (!reloading && F.rlPrev !== undefined) F.rlPrev = undefined;
    const tpos = RL ? RL.pos : V(), trot = RL ? V(...RL.rot) : V();
    if (RL) for (const k of RL.kick) { rs.v.add(V(...k[0])); rs.w.add(V(...k[1])); }
    { const kS = (RL ? 420 : 230) / P.mass, cS = 2 * Math.sqrt(kS) * 0.66, h = Math.min(dt, 0.05) / 3;
      for (let i = 0; i < 3; i++) { rs.v.addScaledVector(V().subVectors(tpos, rs.p).multiplyScalar(kS).addScaledVector(rs.v, -cS), h); rs.p.addScaledVector(rs.v, h);
        rs.w.addScaledVector(V().subVectors(trot, rs.r).multiplyScalar(kS).addScaledVector(rs.w, -cS), h); rs.r.addScaledVector(rs.w, h); } }
    pos.add(rs.p); rp += rs.r.x; ry += rs.r.y; rr += rs.r.z;
    F.rlInn = THREE.MathUtils.damp(F.rlInn || 0, RL ? RL.inn : 0, 6, dt);
    { const n = F.rlInn, t = S.time; pos.x += n * 0.005 * Math.sin(t * 2.1 + 1.3); pos.y += n * 0.004 * Math.sin(t * 2.9 + 0.2); pos.z += n * 0.003 * Math.sin(t * 1.6);
      rp += n * 0.025 * Math.sin(t * 1.7 + 0.4); ry += n * 0.015 * Math.sin(t * 2.3 + 1.1); rr += n * 0.035 * Math.sin(t * 1.3 + 2.0); }
    const q = QB.clone().premultiply(eul(rp, ry, rr));
    const M = new THREE.Matrix4().compose(pos, q, V(1, 1, 1));

    // ---- body: base pose, then park the clone so its eye socket is the camera and it faces -Z
    base.rifle.setEffectiveWeight(K(g) === 'rifle' ? 1 : 0); base.pistol.setEffectiveWeight(K(g) === 'pistol' ? 1 : 0); mixer.update(0);
    const hold = window.__hold || HOLD[g] || {}, hb = hold.b || 0, hz = hold.z || 0, hr = hold.r || 0;
    // support hand wraps round the handguard: roll G.L about the bore line (root-space axis through the muzzle bone along the barrel)
    if (!MUZ[g]) { const rt = vb[g + '_root']; rt.updateMatrixWorld(true); const m = rt.worldToLocal(vb[g + '_muzzle'].getWorldPosition(V())); MUZ[g] = m; }
    F.hr = window.__hold ? hr : THREE.MathUtils.damp(F.hr || 0, hr, 8, dt);
    const RO = hold.ro ? new THREE.Matrix4().makeTranslation(hold.ro[0], hold.ro[1], hold.ro[2]) : null, LO = hold.lo ? new THREE.Matrix4().makeTranslation(hold.lo[0], hold.lo[1], hold.lo[2]) : null;   // palm seated on the grip / handguard (solved)
    const GL0 = F.hr ? new THREE.Matrix4().makeTranslation(MUZ[g].x, 0, MUZ[g].z).multiply(new THREE.Matrix4().makeRotationY(F.hr)).multiply(new THREE.Matrix4().makeTranslation(-MUZ[g].x, 0, -MUZ[g].z)).multiply(G.L) : G.L, GL = LO ? LO.clone().multiply(GL0) : GL0;
    for (const n of COLLAPSE) vb[n].scale.setScalar(1e-3);                     // after the mixer: clips carry scale tracks
    vm.position.set(0, 0, 0); vm.rotation.set(0, Math.PI, 0); vm.updateMatrixWorld(true);
    // park by the shoulders (pro viewmodel rigs: shoulder line ~10 cm behind, ~20 cm below the eye), not by the head:
    // the aim clips lean the head forward, which left the shoulders 34 cm behind the camera and the arms locked straight
    const sh = vb.mixamorigRightArm.getWorldPosition(V()).add(vb.mixamorigLeftArm.getWorldPosition(V())).multiplyScalar(0.5);
    vm.position.set(-sh.x + 0.035 * (F.oh || 0), -sh.y - 0.25 - 0.08 * (F.oh || 0), -sh.z + 0.1); vm.updateMatrixWorld(true);   // one-handed: shoulder lower/right so the forearm rises from the corner
    { // blade the torso (rifle stance): turn the shoulder line about the right shoulder until the support arm keeps a real bend
      // (~86% reach, elbow ~120 deg) instead of locking straight across the screen on long handguards
      const Rp = vb.mixamorigRightArm.getWorldPosition(V());
      F.blade = window.__hold ? hb : THREE.MathUtils.damp(F.blade || 0, P.oneHand && P.solo ? 0 : hb, 8, dt); F.hz = window.__hold ? hz : THREE.MathUtils.damp(F.hz || 0, hz, 8, dt);
      vm.position.sub(Rp).applyAxisAngle(_Y, F.blade).add(Rp); vm.rotateOnWorldAxis(_Y, F.blade); vm.position.z += F.hz; vm.updateMatrixWorld(true); }
    { // reach: slide the shoulder anchor forward until both grips are within 94% of arm length (body leans into the gun),
      // so the hands never fall short of the gun and the gun never floats off the hand
      const PG = pgOf(g), R = ARM * 0.94, tR = V().setFromMatrixPosition(M.clone().multiply(PG ? PG.H : G.rootLocal.clone().invert())), tL = V().setFromMatrixPosition(M.clone().multiply(PG ? PG.LM : GL));
      let dz = 0; for (const [b, t] of [[vb.mixamorigRightArm, tR], [vb.mixamorigLeftArm, tL]]) { const p = b.getWorldPosition(V()), h2 = R * R - (p.x - t.x) ** 2 - (p.y - t.y) ** 2, zMax = t.z + Math.sqrt(Math.max(0, h2)); if (p.z > zMax) dz = Math.min(dz, zMax - p.z); }
      F.shz = window.__hold ? Math.max(dz, -0.3) : THREE.MathUtils.damp(F.shz || 0, Math.max(dz, -0.3), 25, dt); vm.position.z += F.shz; vm.updateMatrixWorld(true); }
    // gun parts follow the gameplay mechanics (bolt, slide, pump, hammer, cylinder, crane)
    for (const n of PARTS) { vb[n].position.copy(mainBones[n].position); vb[n].quaternion.copy(mainBones[n].quaternion); }
    if (RL && RL.parts) RL.parts();
    if (drawing && P.draw === 'pump' && REST[g + '_pump']) { vb[g + '_pump'].position.y = REST[g + '_pump'][0].y + (GUNS[g].pumpT || 0.085) * bump(drawP, 0.72, 0.82, 0.95); }
    if (drawing && P.draw === 'bolt' && REST[g + '_bolt']) vb[g + '_bolt'].position.y = REST[g + '_bolt'][0].y + 0.045 * bump(drawP, 0.78, 0.86, 0.94);
    if (drawing && P.draw === 'boltcheck') vb.sniper_bolt.quaternion.copy(REST.sniper_bolt[1]).multiply(new THREE.Quaternion().setFromAxisAngle(V(0, 1, 0), -1.2 * bump(drawP, 0.7, 0.8, 0.95)));
    if (inspecting) inspectParts(g, S.time - F.inspectT);
    // ---- right hand: onto the grip (or the sniper bolt), then seat the gun exactly at M
    const rh = vb.mixamorigRightHand, PH = pgOf(g), H = PH ? M.clone().multiply(PH.H) : (RO ? M.clone().multiply(RO) : M.clone()).multiply(G.rootLocal.clone().invert()), hp = V(), hq = new THREE.Quaternion(); H.decompose(hp, hq, V());
    // arm chain restarts from the aim-clip pose right before the IK (not earlier: gun parts placed above read last frame's hand)
    { const aq = ARMQ[K(g) === 'pistol' ? 'pistol' : 'rifle']; ARMB.forEach((n, i) => vb[n].quaternion.copy(aq[i])); }
    ik(vb.mixamorigRightArm, vb.mixamorigRightForeArm, rh, hp, 1); pole(vb.mixamorigRightArm, vb.mixamorigRightForeArm, hp, V(0.75, -0.65, 0.1), 0.5); setWorldRot(rh, hq); spreadTwist(vb.mixamorigRightForeArm, rh, 0.55);
    const root = vb[g + '_root']; root.updateMatrixWorld(true);
    const local = root.parent.matrixWorld.clone().invert().multiply(M); local.decompose(root.position, root.quaternion, V()); root.updateMatrixWorld(true);
    for (const n in G.fingers) if (n.includes('RightHand')) vb[n].quaternion.copy(G.fingers[n]);
    const HG = PH || HP[g], since = S.time - (F.shotT ?? -9);
    // trigger discipline: the index rests straight along the frame and only goes onto the trigger when aiming or shooting
    { const want = (S.trigger || F.ads > 0.4 || since < 0.45) && !S.sprint && !reloading && !inspecting && !drawing ? 1 : 0; F.trig = THREE.MathUtils.damp(F.trig || 0, want, want > (F.trig || 0) ? (S.trigger ? 45 : 18) : 9, dt); }   // snaps on for a hip shot, eases off
    const squeeze = 0.16 * Math.exp(-since * 13) + 0.03 * F.trig;               // grip tightens on each shot, firmer while ready
    if (HG) { for (const n in HG.R) vb[n].quaternion.copy(HG.R[n]); for (const n in HG.Ion) vb[n].quaternion.copy(HG.Ioff[n]).slerp(HG.Ion[n], F.trig);
      for (const f of ['Middle', 'Ring', 'Pinky']) { flex('mixamorigRightHand' + f + '2', squeeze); flex('mixamorigRightHand' + f + '3', squeeze * 0.6); }
      flex('mixamorigRightHandIndex3', 0.12 * Math.exp(-since * 18) * F.trig); }   // trigger press: last joint pulls
    if (g === 'sniper' && S.freeW > 0.01) {                // bolt cycle: right hand to the knob
      const kb = vb.sniper_bolt.getWorldPosition(V()).add(V(0.085, 0.03, -0.015).applyQuaternion(q)); ik(vb.mixamorigRightArm, vb.mixamorigRightForeArm, rh, kb, S.freeW); root.updateMatrixWorld(true);
      local.copy(root.parent.matrixWorld).invert().multiply(M); local.decompose(root.position, root.quaternion, V()); root.updateMatrixWorld(true); }
    // ---- left hand: grip on the gun (rides the pump), or the reload target
    const L = M.clone(); if (REST[g + '_pump']) L.multiply(new THREE.Matrix4().makeTranslation(0, vb[g + '_pump'].position.y - REST[g + '_pump'][0].y, 0)); L.multiply(PH && !PH.pump ? PH.LM : GL);
    const lp = V(), lq = new THREE.Quaternion(); L.decompose(lp, lq, V());
    // pump handgun: the support hand rests in the two-hand hold and only goes forward to work the pump (shot, reload end, draw)
    let pw = 1; if (PH && PH.pump) { const w3 = (x, a, b, c, d) => sm(x, a, b) * (1 - sm(x, c, d)), want = Math.max(w3(since, 0.05, 0.22, 0.54, 0.72), RL && RL.pw || 0, drawing && P.draw === 'pump' ? w3(drawP, 0.55, 0.7, 0.93, 1) : 0);
      pw = F.pw = THREE.MathUtils.damp(F.pw || 0, want, 30, dt); const hp2 = V(), hq2 = new THREE.Quaternion(); M.clone().multiply(PH.LM).decompose(hp2, hq2, V()); lp.lerp(hp2, 1 - pw).addScaledVector(axis(g, 0, 0, -1), 0.05 * 4 * pw * (1 - pw)); lq.slerp(hq2, 1 - pw); }
    F.lw = THREE.MathUtils.damp(F.lw || 0, RL ? RL.lw : 0, 16, dt); if (RL && RL.lt) F.ltFn = RL.lt;
    F.oh = THREE.MathUtils.damp(F.oh || 0, P.oneHand && P.solo && !inspecting ? 1 - F.ads : 0, 10, dt);   // two hands always (user's MW/Tarkov video); P.solo = 1 brings the one-handed hip hold back
    const home = lp.clone().add(V(-0.05, -0.36, 0.12).multiplyScalar(F.oh));   // where the support hand rests (off-screen when one-handed)
    const lw = F.lw < 1e-3 ? 0 : F.lw, lt = lw && F.ltFn ? F.ltFn(home) : lp;
    F.lqw = THREE.MathUtils.damp(F.lqw || 0, RL ? RL.lqw || 0 : 0, 14, dt); F.lroll = THREE.MathUtils.damp(F.lroll || 0, RL ? RL.lroll || 0 : 0, 12, dt);
    F.hold = THREE.MathUtils.damp(F.hold || 0, RL ? RL.hold || 0 : 0, 18, dt); F.fist = THREE.MathUtils.damp(F.fist || 0, RL ? RL.fist || 0 : 0, 18, dt);
    const lpos = lp.clone().lerp(lt, lw).add(V(-0.05, -0.36, 0.12).multiplyScalar(F.oh * (1 - lw))), lgw = !a || !/equip|holster/.test(a.getClip().name) ? 0 : drawing ? 1 - sm(drawP, 0.5, 0.85) : sm(drawP, 0.05, 0.35);   // left hand joins late on a draw, leaves first on a put-away
    { const tL = lgw ? lpos.clone().add(V(-0.05, -0.35, 0.1).multiplyScalar(lgw * (1 - F.oh))) : lpos;
      // contact fit: the support palm settles onto the gun's underside (learned per gun in the first frames after equip, kept in gun space)
      // floating-grip fix: guns whose support palm hangs off the gun get a one-shot offset toward the gun (measured once per gun, kept in gun space)
      if (F.wl) tL.lerp(V(-0.265 + 0.012 * Math.sin(F.bob), -0.075 + 0.02 * Math.cos(F.bob), -0.47 + 0.03 * Math.sin(F.bob)), F.wl);
      if (!lgw && !F.wl && lw < 0.5 && F.oh < 0.5 && F.lfix) { const fh = F.lfix[g + ':h'], fa = F.lfix[g + ':a'], mw0 = vb[g + '_root'].matrixWorld, k = 1 - 2 * lw;
        const add = (v, w) => { if (v && w > 0) tL.add(v.clone().transformDirection(mw0).multiplyScalar(v.length() * w * k)); };
        add(fh, 1 - F.ads); add(fa, F.ads); }
      // reach slide: a support grip beyond arm's length slides back along the gun until the hand can hold it (never floats in the air)
      if (lw < 0.5 && F.oh < 0.5 && !lgw && !(F.wl > 0.5)) { const sh = vb.mixamorigLeftArm.getWorldPosition(V()), el = vb.mixamorigLeftForeArm.getWorldPosition(V()), wr = vb.mixamorigLeftHand.getWorldPosition(V());
        const R = (sh.distanceTo(el) + el.distanceTo(wr)) * 0.985, d = V().subVectors(tL, sh), dd = d.lengthSq();
        if (dd > R * R) { const bk = V(0, 1, 0).transformDirection(vb[g + '_root'].matrixWorld), db = d.dot(bk), disc = db * db - dd + R * R;
          const sl = Math.min(0.4, Math.max(0, disc >= 0 ? -db - Math.sqrt(disc) : -db)); tL.addScaledVector(bk, sl * (1 - 2 * lw)); F.lslide = sl; } else F.lslide = 0; }
      F.lT = tL; ik(vb.mixamorigLeftArm, vb.mixamorigLeftForeArm, vb.mixamorigLeftHand, tL, 1); pole(vb.mixamorigLeftArm, vb.mixamorigLeftForeArm, tL, window.__lpole ? V(...window.__lpole) : hold.lp ? V(...hold.lp) : V(-0.7, -1, 0.1), window.__lpw ?? 0.85); }
    // measure the palm-to-gun gap: nearest gun surface along up / inward / diagonals (QA + contact fit learning)
    const fkey = F.ads > 0.95 ? g + ':a' : F.ads < 0.05 ? g + ':h' : ''; let fitNow = !!window.__gapQA;
    if (fkey && !F.wl && !drawing && !reloading && !lgw && lw < 0.01 && F.oh < 0.5 && !(F.lfix && fkey in F.lfix)) { F.lseen ??= {}; if ((F.lseen[fkey] = (F.lseen[fkey] || 0) + 1) > 12) fitNow = true; }
    if (fitNow && !lgw && lw < 0.01 && F.oh < 0.5) { const T = THREE, mw = vb[g + '_root'].matrixWorld, up = V(0, 0, 1).transformDirection(mw), inw = V(-1, 0, 0).transformDirection(mw);
      const palm = vb.mixamorigLeftHand.getWorldPosition(V()).lerp(vb.mixamorigLeftHandMiddle1.getWorldPosition(V()), 0.6);
      F.lray ??= new T.Raycaster(); F.lmesh ??= {}; if (!F.lmesh[g]) { F.lmesh[g] = []; vb[g + '_root'].traverse((o) => { if (o.isMesh && !/Glow|Lens/.test(o.name + (o.parent ? o.parent.name : ''))) F.lmesh[g].push(o); }); }
      let best = null;
      for (const d of [up, inw, up.clone().add(inw).normalize(), up.clone().multiplyScalar(2).add(inw).normalize(), up.clone().add(inw.clone().multiplyScalar(2)).normalize()]) {
        F.lray.set(palm.clone().addScaledVector(d, -0.03), d); F.lray.far = 0.25; const h = F.lray.intersectObjects(F.lmesh[g], false)[0];
        if (h && (!best || h.distance < best.dist)) best = { dist: h.distance, d }; }
      F.lgap = best ? best.dist - 0.03 - 0.016 : null;   // palm bone sits ~1.6 cm under the skin of the palm
      F.lfix ??= {};
      if (fkey && !drawing && !reloading && !(fkey in F.lfix)) {
        if ((F.lseen?.[fkey] || 0) > 12) { const tg = !best || PH || GUNS[g].wrap || GUNS[g].lh ? null : F.lgap > 0.07 ? 0.045 : F.lgap < -0.025 ? 0.0 : null;   // floating -> onto the gun, sunk in -> back to the skin
          F.lfix[fkey] = tg === null ? null : best.d.clone().transformDirection(mw.clone().invert()).multiplyScalar(F.lgap - tg); } }
    }
    out.dbg = { r: rh.getWorldPosition(V()).distanceTo(hp), l: vb.mixamorigLeftHand.getWorldPosition(V()).distanceTo(F.lT || lpos), lw, oh: F.oh, slide: F.lslide || 0, gap: F.lgap };   // IK residuals (QA)
    // reload hand orientation: on the gun the palm keeps the grip orientation carried round with the gun (lqw), rolled about the bore
    // for the side handle / over-the-top bolt / pushing down from above (lroll)
    const lqR = Math.abs(F.lroll) > 1e-3 ? new THREE.Quaternion().setFromAxisAngle(axis(g, 0, 1, 0), F.lroll).multiply(lq) : lq;
    setWorldRot(vb.mixamorigLeftHand, lqR, lerp(1 - lw * 0.7, 1, F.lqw * lw)); spreadTwist(vb.mixamorigLeftForeArm, vb.mixamorigLeftHand, 0.65);
    if (HG && HG.L) {
      // support hand: solved wrap round the handguard; it opens as it travels (draw / reload) and closes on contact (or round a mag
      // it is carrying), breathes a little and re-grips now and then when idle
      const open = Math.max(lw * (1 - F.hold), lgw), idle = since > 2 && F.ads < 0.2 && !reloading ? 1 : 0, ph = (S.time + 1.3) % 7.3;
      const regrip = idle * (ph < 0.42 ? Math.sin(ph / 0.42 * Math.PI) : 0) * 0.32, life = 0.025 * Math.sin(S.time * 1.7) * idle;
      for (const n in HG.L) { vb[n].quaternion.copy(HG.L[n]); if (PH && PH.pump && pw > 0.01 && G.fingers[n]) vb[n].quaternion.slerp(_qf2.copy(G.fingers[n]), pw); const j = +n.slice(-1); if (!n.includes('Thumb')) flex(n, -(open * 0.35 + regrip) * (j === 1 ? 0.7 : 1) + life + squeeze * 0.5 * (1 - open) * (j > 1 ? 1 : 0) + F.fist * (j > 1 ? 0.7 : 0.4)); } }
    else for (const n in G.fingers) if (n.includes('LeftHand')) { vb[n].quaternion.copy(G.fingers[n]); if (!n.includes('Thumb')) flex(n, -0.35 * lw * (1 - F.hold) + 0.6 * F.fist + (window.__curl ?? P.curl ?? 0) * (1 - lw)); }
    if (F.wl) { window.__palmTo(vb, 'mixamorigLeftHand', V(0, 1, -0.55), V(0, 0, -1), F.wl); for (const f of ['Index', 'Middle', 'Ring', 'Pinky']) for (const j of [1, 2, 3]) { const b = vb['mixamorigLeftHand' + f + j]; if (b) b.quaternion.slerp(_qf2.set(0, 0, 0, 1), 0.85 * F.wl); } }
    if (RL && RL.gesture) gesture(RL.gesture, RL.gw, RL.handQ);
    LOADER.visible = false;
    if (RL && RL.after) RL.after(); if (PROPS && !S.act) PROPS(null);
    vm.updateMatrixWorld(true);
    // ---- muzzle flash, light from the world sun
    if (flashT > 0) { flashT -= dt; vb[g + '_muzzle'].getWorldPosition(flash.position); flash.scale.setScalar(C.GUNS[g].flash * (C.GUNS[g].pistolClass ? 0.45 : 0.9)); flash.visible = false; } else flash.visible = false;   // layered flash now drawn by gunfx.js
    if (S.charging) { vb[g + '_muzzle'].getWorldPosition(flash.position); flash.visible = true; flash.material.color.set(0x9050ff); flash.scale.setScalar(0.05 + Math.random() * 0.08); }
    const sd = V().subVectors(sun.position, sun.target.position).normalize().applyQuaternion(mainCam.quaternion.clone().invert()); key.position.copy(sd.multiplyScalar(5));
    vmScene.environmentRotation.setFromQuaternion(mainCam.quaternion, 'YXZ'); vmScene.environmentRotation.z = 0; if (C.lux) C.lux.rot.copy(vmScene.environmentRotation);   // reflections slide across the metal as you look around
    F.zl = THREE.MathUtils.damp(F.zl || 1, S.zoomLv ? ZLV[S.zoomLv[g] || 0] : 1, 14, dt);
    vmCam.fov = lerp(54, 2 * Math.atan(Math.tan(P.avf * Math.PI / 360) / Math.pow(F.zl, 0.45)) * 180 / Math.PI, F.ads);   // Destiny-style ADS: viewmodel zooms around the sight so the optic fills the centre and arms push off-screen
    vmCam.near = lerp(0.05, P.near || 0.11, F.ads); vmCam.updateProjectionMatrix();   // ADS: stock butt clips at the cheek instead of filling the screen
    scopeEl.style.display = 'none'; vm.visible = !out.scoped() || !!P.rsight;
    for (const k in RLU) if (k !== g && RLU[k]) RLU[k].visible = false;
    if (P.rsight) { const u = rlUnit(g); if (u) { u.visible = F.ads < 0.55; u.traverse((o) => { if (o.userData.spin) o.rotation.y += dt * 9; }); } }   // at ADS the screen overlay IS this unit, in front of the eye
    { const o = OPT[g], sp = vb[g + '_root'].localToWorld(SIGHT[g].clone()).project(vmCam);
      for (const d of o.dots) d.visible = o.style === 'own' || o.style === 'irons' || F.ads < 0.55;            // the overlay reticle takes over from the modelled dot
      // ADS sight window: every viewmodel pixel (gun, optic housing, hands) inside a circle around the sight is discarded, so nothing
      // ever covers the aim point; the overlay draws the sight rim + reticle there instead of the (cut) modelled post / dot.
      let tR = TUN_R * innerHeight;
      if (o.style !== 'irons' && o.om.length && F.ads > 0.5) {   // reflex / holo box: cut the WHOLE optic housing out (+ margin) so no slab ever covers the sight picture
        const cx = (sp.x * 0.5 + 0.5) * innerWidth, cy = (0.5 - sp.y * 0.5) * innerHeight; let m = 0; const q = V();
        for (const mm of o.om) { if (!mm.geometry.boundingBox) mm.geometry.computeBoundingBox(); const bb = mm.geometry.boundingBox;
          for (let i = 0; i < 8; i++) { q.set(i & 1 ? bb.max.x : bb.min.x, i & 2 ? bb.max.y : bb.min.y, i & 4 ? bb.max.z : bb.min.z).applyMatrix4(mm.matrixWorld).project(vmCam);
            if (q.z < 1) m = Math.max(m, Math.hypot((q.x * 0.5 + 0.5) * innerWidth - cx, (0.5 - q.y * 0.5) * innerHeight - cy)); } }
        tR = Math.min(0.3 * innerHeight, Math.max(tR, m * 1.06)); window.__TUNM = m / innerHeight; }
      const tr = out.scoped() || P.rsight || P.clean || (NOTUN.has(g) && !P.win) ? 0 : Math.max(0, Math.min(1, (F.ads - 0.6) / 0.3)) * tR, pr = renderer.getPixelRatio();
      TUN.uTunR.value = tr * pr; TUN.uTunC.value.set((sp.x * 0.5 + 0.5) * innerWidth * pr, (sp.y * 0.5 + 0.5) * innerHeight * pr);
      if (tr > 0 && !(TUNG = TUNG || new Set()).has(g)) { TUNG.add(g); [vm, ...sock[g]].forEach((s) => s && s.traverse((m) => { if (m.isMesh) for (const mt of [].concat(m.material)) tunPatch(mt); })); }   // once per gun, not the whole 187-gun scene every frame
      if (P.clean) for (const m of o.glass) m.visible = F.ads < 0.55;   // coated glass turns fully clear while aiming (the overlay adds the tint)
      if (HGRID.has(g)) {   // drawn hologram grids fade while aiming so their lines never clutter the target
        if (!o.grid) { o.grid = []; sock[g].forEach((q) => q && q.traverse((m) => { if (m.isMesh && /^Glow/.test(m.name) && !Array.isArray(m.material)) { m.material = m.material.clone(); m.material.transparent = true; o.grid.push([m.material, m.material.opacity]); } })); }
        for (const [mt, op] of o.grid) mt.opacity = op * (1 - 0.88 * THREE.MathUtils.smoothstep(F.ads, 0.3, 0.9)); }
      if (o.eye && o.eye.length) for (const m of o.eye) m.visible = F.ads >= 0.55;   // the shooter-facing reticle of a projected sight takes its place
      if (o.holo && o.holo.length) for (const m of o.holo) m.visible = F.ads < 0.55;   // projected panel folds away while aiming
      SIGHTS.update({ g, cls: (LEG[g] && LEG[g][1]) || '', zoom: P.zoom * F.zl, ammo: S.ammo[g], mag: C.GUNS[g].mag, label: C.GUNS[g].label, gcol: C.GUNS[g].gcol, gcol2: C.GUNS[g].gcol2, rs: !!P.rsight, style: o.style, ads: F.ads, col: o.col, eye: !!(o.eye && o.eye.length), lenses: o.lenses, cam: vmCam, scoped: out.scoped(), off: [sp.x * innerWidth / 2, -sp.y * innerHeight / 2], tun: tr, tc: [(sp.x * 0.5 + 0.5) * innerWidth, (0.5 - sp.y * 0.5) * innerHeight] }); }
    pipStep(g, mainCam);
    const x = document.getElementById('x'); if (x) x.style.opacity = F.ads > 0.5 || F.sprint > 0.5 ? 0 : 1; const hd = document.getElementById('hud'); if (hd) hd.style.opacity = F.ads > 0.5 ? 0.12 : 1;   // help panel fades out of the sight picture
  };

  // ---- picture-in-picture scope lens (hip / partial ADS): a second camera renders the world at the scope's zoom into a small render
  // target, shown on a disc in the scope's rear lens. Lens shader: fisheye/barrel warp (centre magnified), chromatic fringe at the rim,
  // vignette, eye-box shadow that slides with how far the eye is off the scope axis, illuminated crosshair, glass sheen. Hidden once the
  // full-screen scope overlay takes over (out.scoped()).
  const PIP = { rt: new THREE.WebGLRenderTarget(320, 320), cam: new THREE.PerspectiveCamera(5, 1, 0.1, 3000), lens: {} };
  PIP.rt.texture.colorSpace = THREE.SRGBColorSpace;
  const pipMat = (col, gain = 1) => new THREE.ShaderMaterial({ uniforms: { tMap: { value: PIP.rt.texture }, uOff: { value: new THREE.Vector2() }, uCol: { value: new THREE.Color(col) }, uGain: { value: gain } }, toneMapped: false,
    vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
    fragmentShader: `uniform sampler2D tMap; uniform vec2 uOff; uniform vec3 uCol; uniform float uGain; varying vec2 vUv;
      void main(){ vec2 p = vUv * 2.0 - 1.0; float r = length(p); if (r > 1.0) discard;
        vec2 q = p * (0.62 + 0.38 * r * r);                                  // fisheye: centre magnified, rim compressed
        vec3 c; c.r = texture2D(tMap, q * 1.000 * 0.5 + 0.5).r; c.g = texture2D(tMap, q * 0.985 * 0.5 + 0.5).g; c.b = texture2D(tMap, q * 0.970 * 0.5 + 0.5).b;
        c *= mix(vec3(0.9, 0.96, 1.05), vec3(1.0), 0.6) * uGain;                       // cool coated-glass tint
        float eb = 0.85 * smoothstep(0.6, 1.15, length(p - uOff));                    // eye-box shadow (off-axis eye -> crescent of black)
        c *= (1.0 - eb) * smoothstep(1.0, 0.82, r);
        float ln = step(abs(p.x), 0.012) * step(0.1, abs(p.y)) + step(abs(p.y), 0.012) * step(0.1, abs(p.x)); ln = min(ln, 1.0) * step(r, 0.9);
        c = mix(c, vec3(0.02), ln * 0.85); c += uCol * (1.0 - smoothstep(0.0, 0.03, r)) * 1.5;   // black duplex + lit centre dot
        c += vec3(0.08, 0.12, 0.18) * smoothstep(0.3, 0.0, abs(p.x + p.y - 0.9)) * 0.6;           // glass sheen band
        gl_FragColor = vec4(c, 1.0); }` });
  function pipLens(g) {
    if (PIP.lens[g] !== undefined) return PIP.lens[g];
    const Pg = FPG[g]; if (Pg && !Pg.pip && (Pg.scope || (LEG[g] && LEG[g][1] === 'sniper')) && !Pg.rsight && g !== 'wkl') Pg.pip = { r: 0.024, zoom: Pg.zoom || 5.5, col: C.GUNS[g] && C.GUNS[g].gcol || 0xff3a28 };   // every scoped sniper gets a live lens
    if (!Pg || !Pg.pip) return (PIP.lens[g] = null);
    const m = new THREE.Mesh(new THREE.CircleGeometry(Pg.pip.r, 40), pipMat(Pg.pip.col || 0x5ef0ff, Pg.pip.gain || 1)); m.rotation.set(-Math.PI / 2, 0, Math.PI);   // faces the eye with the picture upright
    m.position.copy(SIGHT[g]).add(V(0, 0.004, 0));
    { const root = vb[g + '_root']; root.updateMatrixWorld(true); const meshes = []; sock[g].forEach((s) => s && s.traverse((o) => { if (o.isMesh) meshes.push(o); }));   // seat on the scope's real rear face:
      const o0 = root.localToWorld(SIGHT[g].clone().add(V(0, 0.6, 0))), dir = V(0, -1, 0).transformDirection(root.matrixWorld);                // cast from behind the eye along the sight line
      const hit = new THREE.Raycaster(o0, dir, 0, 1.2).intersectObjects(meshes, false)[0];
      if (hit) m.position.copy(root.worldToLocal(hit.point.clone())).add(V(0, 0.0015, 0)); } m.renderOrder = 5; m.frustumCulled = false; vb[g + '_root'].add(m); return (PIP.lens[g] = m); }
  function pipStep(g, mainCam) {
    for (const k in PIP.lens) if (PIP.lens[k]) PIP.lens[k].visible = false;
    const m = pipLens(g); if (!m || out.scoped()) return;
    const P2 = FPG[g]; if (!P2.scope && !P2.pipAds && F.ads > 0.6) return;   // optic snipers: at ADS the modelled sight + overlay take over
    m.visible = true;
    PIP.cam.position.copy(mainCam.position); PIP.cam.quaternion.copy(mainCam.quaternion);
    const bd = V(0, -1, 0).transformDirection(vb[g + '_root'].matrixWorld), ax = V().copy(bd).applyQuaternion(vmCam.quaternion.clone().invert());   // scope axis in eye space
    PIP.cam.quaternion.multiply(new THREE.Quaternion().setFromUnitVectors(V(0, 0, -1), ax.clone().normalize()));   // look where the scope points
    PIP.cam.fov = mainCam.fov / (P2.pip.zoom || 6);; PIP.cam.updateProjectionMatrix();   // zoom per gun
    const sp = vb[g + '_root'].localToWorld(SIGHT[g].clone()).project(vmCam);
    m.material.uniforms.uOff.value.set(Math.max(-0.4, Math.min(0.4, -sp.x * 0.5 + ax.x * 4)), Math.max(-0.4, Math.min(0.4, -sp.y * 0.5 + ax.y * 4)));
    const rt0 = renderer.getRenderTarget(); renderer.setRenderTarget(PIP.rt); renderer.render(scene, PIP.cam); renderer.setRenderTarget(rt0); }
  out.pipStep = pipStep; out.PIP = PIP;
  out.sunK = (k) => { key.intensity = 2.2 - 1.55 * k; };
  out.render = () => { renderer.autoClear = false; renderer.clearDepth(); renderer.render(vmScene, vmCam); renderer.autoClear = true; };
  out.hide = () => { TUN.uTunR.value = 0; scopeEl.style.display = 'none'; SIGHTS.update(null); const x = document.getElementById('x'); if (x) x.style.opacity = 1; };
  out.tpsSight = tpsSight; out.OPT = OPT; out.SIGHT = SIGHT; out.THREE = THREE; out.sock = sock; out.MUZ = MUZ; out.ARMQ = ARMQ; out.HP = HP; out.state = F; out.vb = vb; out.vm = vm; out.vmCam = vmCam; out.vmScene = vmScene;

  // ---- reloads (timed to the gameplay reload: S.reloadT .. +S.reloadDur)
  // Rebuilt 2026-12-01 from the user's D2 reference video, frame by frame (refs/reloadvid/RELOAD_SPRINT_BREAKDOWN.md): the gun
  // SNAPS into a working pose in ~0.1 s (tipped up and rolled so the part being worked faces the free hand), holds nearly still
  // while the hand works, every contact is a spring kick, and it snaps back. The old mag is torn out and falls under gravity, the
  // hand goes off-screen to the belt and comes back with the new one, and each class works its own action afterwards.
  function gunPt(g, x, y, z) { return V(x, y, z).applyMatrix4(vb[g + '_root'].matrixWorld); }
  const ss = (x, a, b) => { const t = THREE.MathUtils.clamp((x - a) / (b - a), 0, 1); return t * t * t * (t * (t * 6 - 15) + 10); };
  const win = (x, a, b, c, d) => ss(x, a, b) - ss(x, c, d);
  const sm3 = (x, a, b) => { const t = THREE.MathUtils.clamp((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };   // gentler ease for long hand trips
  const arc = (a, b, t, lift) => a.clone().lerp(b, t).addScaledVector(lift, 4 * t * (1 - t));
  const POUCH = () => V(-0.24, -0.52, -0.2);                 // belt pouch, below-left of the view
  const CADDY = () => V(-0.2, -0.36, -0.24);                 // shell caddy / chest rig: a shorter trip for one-at-a-time loads
  const QX = (a) => new THREE.Quaternion().setFromAxisAngle(V(1, 0, 0), a), QY = (a) => new THREE.Quaternion().setFromAxisAngle(V(0, 1, 0), a);
  const axis = (g, x, y, z) => V(x, y, z).transformDirection(vb[g + '_root'].matrixWorld);
  const KF = (keys, t) => { if (t <= keys[0][0]) return keys[0].slice(1); for (let i = 1; i < keys.length; i++) if (t <= keys[i][0]) {
    const a = keys[i - 1], b = keys[i], u = ss(t, a[0], b[0]); return a.slice(1).map((v, j) => lerp(v, b[j + 1], u)); } return keys.at(-1).slice(1); };
  const CLSC = {}, CLS = (g) => CLSC[g] || (CLSC[g] = archOf(g, FPG[g] && FPG[g].ucClass ? { ...(GUNS[g] || {}), ucClass: FPG[g].ucClass } : GUNS[g] || {}));
  const sprintOf = (g) => { const c = CLS(g); return FPG[g].shoulder ? SPRINT.shoulder : c === 'sidearm' || c === 'hcannon' ? SPRINT.side : c === 'lmg' || c === 'sniper' || c === 'launcher' ? SPRINT.heavy : c === 'pump' ? SPRINT.pump : SPRINT.rifle; };
  const STY = {}, styleOf =(g) => STY[g] || (STY[g] = reloadStyle(g, CLS(g), GUNS[g] || {}, (p) => !!REST[g + '_' + p] && meshIn(vb[g + '_' + p])));
  out.styleOf = styleOf; out.CLS = CLS; out.REST = REST; out.RSTY = RSTY;
  // RELOAD GATE (user rule: the hands must always work the gun's REAL parts with the right choreography). Checked for every gun at
  // load; failures are console errors + window.__reloadAudit, and qa_reload.js fails the build check on any entry.
  out.reloadAudit = () => { const bad = [];
    for (const g of Object.keys(sock)) { const st = styleOf(g), c = CLS(g), mb = vb[g + '_mag'], hasMag = !!REST[g + '_mag'] && meshIn(mb);
      if (['pumpmag', 'sidearm', 'lmg'].includes(st) && !hasMag) bad.push([g, st, 'mag choreography but no magazine mesh']);
      if (c === 'pump' && st !== 'shells' && !hasMag) bad.push([g, st, 'pump without magazine must load shells']);
      if (c === 'hcannon' && !hasMag && st !== 'hcyl' && st !== 'launcher' && !(st === 'shells' && GUNS[g].mech === 'pump')) bad.push([g, st, 'hand cannon without mag must open its cylinder']);
      if (st === 'hcyl' && !REST[g + '_cylinder'] && !REST[g + '_crane']) bad.push([g, st, 'cylinder reload but no cylinder part']);
      if (hasMag) { mb.updateWorldMatrix(true, true); const bx = new THREE.Box3(); mb.traverse((m) => { if (m.isMesh) bx.expandByObject(m); });
        const d = bx.distanceToPoint(mb.getWorldPosition(V())); if (d > 0.015) bx && bad.push([g, st, 'mag bone ' + (d * 100).toFixed(1) + ' cm off its mesh: hand would miss']); } }
    if (bad.length) console.error('RELOAD GATE FAIL', JSON.stringify(bad)); window.__reloadAudit = bad; return bad; };
  const restW = (g, n) => vb[g + '_' + n].parent.localToWorld(REST[g + '_' + n][0].clone());
  const restQW = (g, n) => vb[g + '_' + n].parent.getWorldQuaternion(new THREE.Quaternion()).multiply(REST[g + '_' + n][1]);
  function placeW(b, p, q) { const par = b.parent; par.updateMatrixWorld(true); b.position.copy(par.worldToLocal(p.clone())); if (q) b.quaternion.copy(par.getWorldQuaternion(new THREE.Quaternion()).invert().multiply(q)); b.updateMatrixWorld(true); }
  const wrist = () => vb.mixamorigLeftHand.getWorldPosition(V());
  // a released part (spent mag, ejected round) drops under real gravity in camera space, tumbling
  const FALL = { id: null, p: V(), v: V(), q: new THREE.Quaternion(), w: V() };
  function fall(b, v0) {
    if (FALL.id !== S.reloadT) { FALL.id = S.reloadT; b.updateMatrixWorld(true); b.getWorldPosition(FALL.p); b.getWorldQuaternion(FALL.q); FALL.v.copy(v0); FALL.w.set((Math.random() - 0.5) * 5, (Math.random() - 0.5) * 3, 3 + Math.random() * 3); }
    FALL.v.addScaledVector(GRAV, DT); FALL.p.addScaledVector(FALL.v, DT); const a = FALL.w.length() * DT;
    if (a > 1e-6) FALL.q.premultiply(new THREE.Quaternion().setFromAxisAngle(FALL.w.clone().normalize(), a)); placeW(b, FALL.p, FALL.q); }
  // keep the work on screen: a per-gun offset learnt every frame from where the worked part really projects (spring lag included)
  const ML = {}, mlOf = (k) => ML[k] || (ML[k] = [0, 0]);
  function steer(key, p, aim) { const ml = mlOf(key), d = Math.max(0.15, -p.z), th = Math.tan(THREE.MathUtils.degToRad(vmCam.fov / 2)), kk = Math.min(1, 3 * DT);
    ml[1] = THREE.MathUtils.clamp(ml[1] + (aim[1] * d * th - p.y) * kk, -0.1, 0.14); ml[0] = THREE.MathUtils.clamp(ml[0] + (aim[0] * d * th * vmCam.aspect - p.x) * kk, -0.16, 0.12); }
  // magazine far behind the grip (bullpups): hold the gun further out and higher while the magazine is changed, so the swap is on screen
  const RLF = window.__RLF = { mam: [-0.02, 0.07, -0.2], shi: [-0.02, 0.08, -0.24], tmk: [-0.02, 0.08, -0.22] };
  const applyKF = (R0, kf, ml, w) => { R0.pos.set(kf[0] + ml[0] * w, kf[1] + ml[1] * w, kf[2] - 0.4 * Math.max(0, ml[1]) * w); R0.rot = kf.slice(3); };
  // gun landmarks in root space from the mag bone and the sight (gun +x = left side, +y = rear, +z = up)
  function land(g, what) { const m = REST[g + '_mag'] ? REST[g + '_mag'][0] : V(0, -0.08, -0.05), s = SIGHT[g], rz = lerp(m.z, s.z, 0.55);
    if (what === 'side') return V(0.034, m.y - 0.01, rz);
    if (what === 'top') return V(0, s.y + 0.07, s.z - 0.03);
    if (what === 'bolt') return V(-0.036, m.y + 0.03, rz + 0.012);
    if (what === 'cover') return V(0, m.y - 0.02, s.z - 0.04);
    return m.clone(); }
  // speedloader (hand cannons): six rounds on a hub, carried in the fingers and pushed into the open cylinder
  const LOADER = new THREE.Group(); { const dark = new THREE.MeshStandardMaterial({ color: 0x2a2c30, metalness: 0.6, roughness: 0.45 }), brass = new THREE.MeshStandardMaterial({ color: 0xc8a050, metalness: 1, roughness: 0.3 });
    LOADER.add(new THREE.Mesh(new THREE.CylinderGeometry(0.017, 0.017, 0.012, 16), dark));
    LOADER.userData.r = []; for (let i = 0; i < 8; i++) { const r = new THREE.Mesh(new THREE.CylinderGeometry(0.0045, 0.0045, 0.034, 10), brass); LOADER.userData.r.push(r); LOADER.add(r); }
    const knob = new THREE.Mesh(new THREE.CylinderGeometry(0.008, 0.01, 0.018, 12), dark); knob.position.y = -0.014; LOADER.add(knob); LOADER.visible = false; vmScene.add(LOADER); }
  const homeArc = (p, home, t) => arc(p, home, t, V(-0.02, -0.05, 0.03));

  // ---- things the free hand does while the right hand keeps the gun: punch, air kick (props for grenades and healing are added to this)
  const LEGK = new THREE.Group(); vmScene.add(LEGK); LEGK.visible = false; const _la = V(), _lb = V();
  const trackV = (K, t) => { if (t <= K[0][0]) return V(...K[0][1]); for (let i = 1; i < K.length; i++) if (t <= K[i][0]) { const u = sm3(t, K[i - 1][0], K[i][0]); return V(...K[i - 1][1]).lerp(_la.set(...K[i][1]), u); } return V(...K.at(-1)[1]); };
  // hand poses are aimed by two directions in view space: where the knuckles point and where the palm faces
  const aimHand = (dir, palm, w) => window.__palmTo(vb, 'mixamorigLeftHand', V(...dir), V(...palm), w);
  // recorded hand paths (mxacts.js) are measured from the head joint; the camera sits a little in front of it, and MXO moves each path to where the camera can see it
  const EYE = V(0, 0.09, -0.09), MXO = { punch: [0.11, 0.11, -0.06], nade: [0.05, 0.13, -0.3], throw: [0.14, 0.04, -0.22], cell: [0.09, -0.01, -0.2], med: [0.09, -0.01, -0.2], kit: [0.1, -0.11, -0.12], revive: [0.0, 0.47, -0.62], box: [0.15, 0.17, -0.28], down: [0.02, 0.27, -0.55] };
  function mxHand(k, t, T, cr) { const h = hand(k, t, T, cr), m = MXO[k]; let mx = m[0], my = m[1], mz = m[2]; if (k === 'throw') { const u = 1 - sm3(t, 0, 0.09), n = MXO.nade; mx += (n[0] - mx) * u; my += (n[1] - my) * u; mz += (n[2] - mz) * u; } const p = h.p.clone().sub(EYE).add(V(mx, my, mz)), F_ = FACE[k]; if (F_) { basis(_fq, h.d, h.n); if (!F_.q) { const z = handClip(F_.c, F_.t); F_.i = basis(new THREE.Quaternion(), z.d, z.n).invert(); F_.q = basis(new THREE.Quaternion(), V(...F_.d), V(...F_.p)); basis(_fq, h.d.copy(hand(k, t, T, cr).d), h.n); } _fq.multiply(F_.i); _fq2.identity().slerp(_fq, F_.k).multiply(F_.q); return { p, d: V(0, 0, 1).applyQuaternion(_fq2).toArray(), n: V(0, 1, 0).applyQuaternion(_fq2).toArray() }; }
    return { p, d: h.d.toArray(), n: h.n.toArray() }; }
  // items are turned so the camera sees them, not the back of the hand: at clip time t the hand stands as d / p say, and from there it moves as recorded (k = how much)
  const _fq = new THREE.Quaternion(), _fq2 = new THREE.Quaternion(), _fm = new THREE.Matrix4(), basis = (q, d, n) => { const z = d.clone().normalize(), x = V().crossVectors(n, z).normalize(); return q.setFromRotationMatrix(_fm.makeBasis(x, V().crossVectors(z, x), z)); };
  const FACE = { nade: { c: 'throw', t: 0.93, d: [0.10, 0.86, -0.48], p: [0.84, 0.10, 0.42], k: 0.7 }, cell: { c: 'drink', t: 4.4, d: [0.6, 0.3, -0.74], p: [0.62, -0.6, 0.45], k: 0.6 }, med: { c: 'drink', t: 4.4, d: [0.45, 0.6, -0.65], p: [0.75, -0.2, 0.55], k: 0.6 }, kit: { c: 'kneel', t: 1, d: [0.55, 0.28, -0.78], p: [0.68, -0.62, 0.12], k: 0.7 } }; FACE.throw = { ...FACE.nade, k: 0.8 };
  function actPose(g, A, dt) { const x = A.t / A.T, R0 = { pos: V(), rot: [0, 0, 0], lw: 1, kick: [], inn: 0, lqw: 0, lroll: 0, hold: 0, fist: 0 };
    if (A.k === 'punch') { const w = sm3(x, 0, 0.1) * (1 - sm3(x, 0.74, 1)), out = sm3(x, 0.12, 0.3) * (1 - sm3(x, 0.42, 0.8)), h = mxHand('punch', A.t, A.T); R0.lt = () => h.p.clone(); R0.lw = w;
      R0.pos.set(0.05, -0.05, 0.07).multiplyScalar(out + 0.35 * w); R0.rot = [-0.10 * w, -0.28 * out, -0.30 * out - 0.08 * w]; if (A.t - dt < 0.17 && A.t >= 0.17) R0.kick.push([[0, 0.05, 0.25], [0.5, 0.2, -0.3]]);
      R0.after = () => { aimHand(h.d, h.n, w); gesture('fist', Math.min(1, w * 1.6)); }; return R0; }
    if (A.k === 'kick') { const w = sm3(x, 0, 0.22) * (1 - sm3(x, 0.66, 1)), wl = sm3(x, 0, 0.22) * (1 - sm3(x, 0.44, 0.6)); R0.lw = 0; R0.pos.set(0.13 * w, -0.05 * w, 0.05 * w); R0.rot = [0.16 * w, -0.16 * w, -0.42 * w]; if (A.t - dt < 0.2 && A.t >= 0.2) R0.kick.push([[0, 0.06, 0.3], [0.6, 0, -0.2]]); R0.after = () => kickLeg(wl, A.t); return R0; }
    if (PROPS) return PROPS(g, A, dt, R0, { mxHand, V, sm3, trackV, aimHand, gesture, vb, x }); R0.lw = 0; return R0; }
  let PROPS = null; out.setProps = (f) => { PROPS = f; };
  // the boot: the leg pieces of whoever you play, posed on their own copy of the leg bones and drawn in front of the camera
  let legFor = null, legM = []; const legB = {}; function legBuild() { const src = C.man; legFor = C.S.heroId || 'x'; for (const m of legM) LEGK.remove(m); legM = []; src.updateMatrixWorld(true); const RX = /Right(UpLeg|Leg|Foot|Toe)/;
    src.traverse((o) => { if (!o.isSkinnedMesh || !o.visible) return; let p = o; while (p && p !== src) { if (!p.visible || /^SOCKET_/.test(p.name)) return; p = p.parent; } const G = o.geometry, si = G.attributes.skinIndex, sw = G.attributes.skinWeight, B = o.skeleton.bones, on = B.map((b) => RX.test(b.name)), ix = G.index ? G.index.array : Uint32Array.from({ length: si.count }, (_, i) => i), keep = [], yes = (v) => { let w = 0; for (let k = 0; k < 4; k++) if (on[si.getComponent(v, k)]) w += sw.getComponent(v, k); return w > 0.6; };
      const Y = new Uint8Array(si.count); for (let i = 0; i < si.count; i++) Y[i] = yes(i) ? 1 : 0; for (let i = 0; i < ix.length; i += 3) if (Y[ix[i]] && Y[ix[i + 1]] && Y[ix[i + 2]]) keep.push(ix[i], ix[i + 1], ix[i + 2]); if (keep.length < 60) return;
      const g2 = new THREE.BufferGeometry(); for (const k in G.attributes) g2.setAttribute(k, G.attributes[k]); g2.setIndex(keep); const bones = B.map((b, i) => (on[i] ? legB[b.name] ||= Object.assign(new THREE.Bone(), { name: b.name, matrixAutoUpdate: false }) : legB.mixamorigRightUpLeg ||= Object.assign(new THREE.Bone(), { name: 'mixamorigRightUpLeg', matrixAutoUpdate: false }))); const m = new THREE.SkinnedMesh(g2, o.material); m.bind(new THREE.Skeleton(bones, o.skeleton.boneInverses), new THREE.Matrix4()); m.frustumCulled = false; for (let i = 0; i < B.length; i++) if (on[i]) legB[B[i].name].userData.bind ||= o.skeleton.boneInverses[i].clone().invert(); LEGK.add(m); legM.push(m); }); }
  const _lm = new THREE.Matrix4(), _lq = new THREE.Quaternion(), _lq2 = new THREE.Quaternion(); const LJ = [V(), V(), V(), V()], LEGOFF = V(-0.26, 0.08, 0.06); function kickLeg(w, A_t) { if (legFor !== (C.S.heroId || 'x')) legBuild(); const H = legB.mixamorigRightUpLeg, K = legB.mixamorigRightLeg, Fo = legB.mixamorigRightFoot, To = legB.mixamorigRightToeBase; if (!H || !K || !Fo || !H.userData.bind) return; LEGK.visible = w > 0.01;
    const P = (b) => V().setFromMatrixPosition(b.userData.bind), h0 = P(H), k0 = P(K), f0 = P(Fo); leg(A_t, LJ); for (const q of LJ) q.add(LEGOFF).y -= 0.6 * (1 - w); const [hip, knee, foot, toe] = LJ, kd = V().subVectors(knee, hip).normalize();      // recorded joints, seen from the eye
    // bind pose stands on +y facing +z in model space; the view looks down -z, so turn half way round first, then swing each bone onto its line
    const flip = _lq.setFromAxisAngle(V(0, 1, 0), Math.PI), set = (b, at, from, to, extra) => { const b0 = b.userData.bind, p0 = V().setFromMatrixPosition(b0), dir0 = V().subVectors(from[1], from[0]).normalize().applyQuaternion(flip), q = new THREE.Quaternion().setFromUnitVectors(dir0, to).multiply(flip); if (extra) q.premultiply(extra); const R = new THREE.Matrix4().makeRotationFromQuaternion(q), M = new THREE.Matrix4().makeTranslation(at.x, at.y, at.z).multiply(R).multiply(_lm.makeTranslation(-p0.x, -p0.y, -p0.z)).multiply(b0); b.matrixWorld.copy(M); b.matrix.copy(M); };
    set(H, hip, [h0, k0], kd); const sd = V().subVectors(foot, knee).normalize(); set(K, knee, [k0, f0], sd); const t0 = To && To.userData.bind ? P(To) : f0.clone().add(V(0, -0.08, 0.14)), fd = V().subVectors(toe, foot).normalize(); set(Fo, foot, [f0, t0], fd); if (To && To.userData.bind) { const q = V().subVectors(t0, f0).length(); set(To, foot.clone().addScaledVector(fd, q), [f0, t0], fd); }
    for (const n in legB) { const b = legB[n]; if (!b.userData.bind || /UpLeg|RightLeg$|Foot|ToeBase$/.test(n)) continue; b.matrixWorld.copy(To ? To.matrixWorld : Fo.matrixWorld); } for (const m of legM) m.skeleton.update(); }

  function reloadPose(g, P) {
    const R = S.time - S.reloadT, empty = S.reloadEmpty, cfg = GUNS[g] || {}, st = styleOf(g);
    const prev = F.rlPrev === undefined || R < F.rlPrev ? -1 : F.rlPrev; F.rlPrev = R;
    const R0 = { pos: V(), rot: [0, 0, 0], lw: 1, kick: [], inn: 0, lqw: 0, lroll: 0, hold: 0, fist: 0 };
    if (st === 'drum') return drumPose(g, P, R, prev, R0);
    const spec = st === 'shells' ? null : reloadSpec(g, CLS(g), empty, cfg, (p) => !!REST[g + '_' + p] && meshIn(vb[g + '_' + p]));
    const Dn = st === 'shells' ? RL_SHELL.T0 + S.reloadN * RL_SHELL.per + RL_SHELL.tail : g === 'slj' && st === 'sniper' ? RSTY.sljr.D[0] : spec.D, k = (S.reloadDur || Dn) / Dn, x = R / k, px = prev / k;
    const hit = (te, p, r) => { if (px < te && x >= te) R0.kick.push([p, r]); };
    if (st === 'shells') return shellPose(g, P, R0, x, hit);
    if (st === 'hcyl') return hcPose(g, P, R0, x, hit);
    if (st === 'slots') return slotPose(g, P, R0, x, hit);
    const sp = g === 'slj' && st === 'sniper' ? RSTY.sljr : RSTY[st];
    if (st === 'sidearm') return sidearmPose(g, P, sp, R0, x, empty, hit);
    if (st === 'lmg') return lmgPose(g, P, sp, R0, x, empty, hit);
    if (st === 'launcher') return launcherPose(g, P, sp, R0, x, hit);
    if (MYTHR[g]) return mythRel(g, riflePose(g, P, sp, R0, x, null, empty ? sp.D[1] : sp.D[0], hit), sp, x, empty ? sp.D[1] : sp.D[0], hit);
    return riflePose(g, P, sp, R0, x, handOf(g, sp, empty), empty ? sp.D[1] : sp.D[0], hit);
  }
  // Mythic reload finishers: after the mag seats, the left hand works the gun's own moving part (anim.js movTick reads window.__mrl)
  const MYTHR = { smx: [['RecoilSlide', 'rack']], aru: [['RecoilSlide', 'rack']], grd: [['RecoilSlide', 'rack']], b11: [['RecoilSlide', 'rack']], dnd: [['RecoilSlide', 'rack']], lmu: [['RecoilSlide', 'rack']], dio: [['RecoilSlide', 'rack']], ol2: [['RecoilSlide', 'rack']], dgs: [['RecoilSlide', 'rack']], sgn: [['SpinCore', 'flick'], ['RecoilBolt', 'rack']], spd: [['RecoilBolt', 'rack']], sdr: [['SpinCore', 'flick'], ['RecoilBolt', 'rack']], smw: [['RecoilBolt', 'rack']], sep: [['SpinCore', 'flick'], ['RecoilBolt', 'rack']], smr: [['SpinCore', 'flick'], ['RecoilBolt', 'rack']], rhg: [['RecoilBolt', 'rack']], rmp: [['RecoilBolt', 'rack']], plt: [['SpinHelm', 'flick'], ['RecoilBolt', 'rack']], msd: [['SpinCore', 'flick'], ['RecoilBolt', 'rack']], mgd: [['SpinCore', 'flick']], mdw: [['RecoilBolt', 'rack']], lnh: [['RecoilBolt', 'rack']], kgk: [['RecoilBolt', 'rack']], jjr: [['SpinCore', 'flick'], ['RecoilBolt', 'rack']], hlj: [['SpinCore', 'flick'], ['RecoilBolt', 'rack']], gry: [['SpinCore', 'flick'], ['RecoilBolt', 'rack']], fex: [['SpinCore', 'flick'], ['RecoilBolt', 'rack']], elk: [['RecoilBolt', 'rack']], dch: [['RecoilBolt', 'rack']], ddg: [['SpinCore', 'flick'], ['RecoilBolt', 'rack']], cpk: [['SpinCore', 'flick'], ['RecoilSlide', 'rack']], bdx: [['SpinCore', 'flick'], ['RecoilBolt', 'rack']], asg: [['RecoilSlide', 'rack']], rgl: [['RecoilBolt', 'rack']], old: [['RecoilBolt', 'rack'], ['SpinCoils', 'flick']], twl: [['SpinRing', 'flick']], pbx: [['SpinCore', 'flick'], ['RecoilBolt', 'rack']], ppc: [['RecoilBolt', 'rack']], lsk: [['RecoilBolt', 'rack']], obr: [['SpinCyl', 'flick'], ['RecoilHammer', 'rack']], tmu: [['RecoilSlide', 'rack']], mbz: [['SpinDrum', 'flick'], ['RecoilBolt', 'rack']], vld: [['SpinDrum', 'flick'], ['RecoilBolt', 'rack']], slj: [['SpinCoil', 'flick'], ['RecoilBolt', 'bolt']], kgc: [['RecoilSlide', 'rack']], ckm: [['SpinDrum', 'flick'], ['RecoilJaw', 'rack']], mlw: [['SpinCage', 'flick'], ['RecoilHandle', 'rack']], gbl: [['RecoilSlide', 'rack'], ['RecoilHammer', 'rack']], cqc: [['SpinCylinder', 'flick'], ['RecoilHammer', 'rack']], bnm: [['SpinOrb', 'flick'], ['PulseCoil', 'rack']], bzg: [['SpinBarrels', 'flick'], ['SpinCore', 'flick']], srk: [['SpinDrum', 'flick']], abc: [['SpinCollar', 'twist'], ['RecoilBolt', 'rack']], bok: [['RecoilSleeve', 'charge'], ['SpinRingRev', 'flick']] };
  // bolt-action cycle on the gun's own bolt: reach, lift, rip back, push home, lock down, let go
  const _s = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
  const boltProf = window.__boltProf = (p) => ({ lift: _s(0.14, 0.28, p) - _s(0.7, 0.82, p), back: _s(0.28, 0.46, p) - _s(0.54, 0.7, p) });
  function mythRel(g, R0, sp, x, Dn, hit) {
    const steps = MYTHR[g], a0 = sp.seat + 0.06, a1 = Dn - 0.12, n = steps.length, seg = (a1 - a0) / n, lt0 = R0.lt;
    const root = vb[g + '_root'], nodeW = (nm) => { const o = root && root.getObjectByName(nm); return o ? o.getWorldPosition(V()) : null; };
    let cur = null, p = 0;
    steps.forEach(([nm, kind], i) => { const t0 = a0 + i * seg, t1 = t0 + seg; if (x >= t0 && x < t1) { cur = [nm, kind]; p = (x - t0) / seg; }
      if (kind === 'bolt') { hit(t0 + seg * 0.2, [0, 0.03, 0], [0.2, 0, 0.35]); hit(t0 + seg * 0.46, [0, 0, -0.1], [-0.25, 0, -0.3]); hit(t0 + seg * 0.7, [0, 0.02, 0.12], [0.35, 0, 0.2]); hit(t0 + seg * 0.82, [0, -0.04, 0], [-0.3, 0, -0.45]); return; }
      hit(t0 + seg * 0.55, [0, 0.05, kind === 'rack' || kind === 'charge' ? -0.08 : 0], [kind === 'twist' || kind === 'flick' ? 0.2 : -0.3, 0, kind === 'twist' ? 0.6 : -0.3]); });
    window.__mrl = cur ? { g, part: cur[0], kind: cur[1], p } : null;
    if (cur && x > a0) R0.lt = (home) => { const w = nodeW(cur[0]); if (!w) return lt0(home);
      const dn = axis(g, 0, 0, -1), lf = axis(g, 1, 0, 0), bk = axis(g, 0, 1, 0), grab = w.addScaledVector(dn, 0.05).addScaledVector(lf, 0.03);
      if (cur[1] === 'rack' || cur[1] === 'charge') grab.addScaledVector(bk, (cur[1] === 'rack' ? 0.07 : 0.045) * Math.sin(Math.PI * Math.min(1, Math.max(0, (p - 0.2) / 0.6))));
      if (cur[1] === 'twist' || cur[1] === 'flick') grab.addScaledVector(lf, 0.03 * Math.sin(Math.PI * p));
      if (cur[1] === 'bolt') { const b = boltProf(p), up = dn.clone().negate(); grab.addScaledVector(dn, -0.035).addScaledVector(lf, 0.035).addScaledVector(up, 0.03 * b.lift).addScaledVector(bk, 0.075 * b.back); }
      const into = Math.min(1, p / 0.2), out = Math.max(0, (p - 0.85) / 0.15);
      return home.clone().lerp(grab, into * (1 - out) + (1 - into) * 0 ); };
    if (cur) { R0.lqw = 1; R0.hold = 1; R0.lroll = cur[1] === 'twist' ? 1.0 : cur[1] === 'bolt' ? 0.9 * boltProf(p).lift : 0; }
    return R0;
  }

  // mag phases shared by the rifle-type and LMG choreographies: torn out on the hand, dropped, fetched, pushed in front-first
  function magPhases(g, sp, R0, x, key, GR = 0.08, RIP = 0.15) {
    GR = (window.__magGR || {})[g] || (GUNS[g] || {}).magGR || GR;   // wrist distance below the mag centre; big magazines need more so the palm cups them instead of going through
    const n = g + '_mag', mb = vb[n], r = REST[n];
    // revolver cylinder held in a closed frame: it swings out to the left first, then drops (u 0..1 out); never down through the stock wood
    const CY = g === 'srk' ? { off: (u) => [0.13 * ss(u, 0, 0.75), -0.05 * ss(u, 0.55, 1)], GR: 0.085 } : null, cw = (u, w) => { const [a, b] = CY.off(u); return w.addScaledVector(axis(g, 1, 0, 0), a + CY.GR).addScaledVector(axis(g, 0, 0, -1), 0.03 - b); };
    R0.parts = ((prevParts) => () => { if (prevParts) prevParts();
      if (CY) { const u = x >= sp.grab - 0.001 && x < sp.drop ? ss(x, sp.grab, sp.pull) : x >= sp.ins ? 1 - ss(x, sp.ins, sp.seat) : -1; if (u >= 0) { const [a, b] = CY.off(u); mb.position.copy(r[0]).add(V(a, 0, b)); mb.quaternion.copy(r[1]); } }
      else if (x >= sp.grab - 0.001 && x < sp.drop) { const s = ss(x, sp.grab, sp.pull); mb.position.copy(r[0]).add(V(0.04 * s, 0, -RIP * s)); mb.quaternion.copy(r[1]).multiply(QX(-0.25 * s)); }
      else if (x >= sp.ins) { const s = ss(x, sp.ins, sp.seat); mb.position.copy(r[0]).add(V(0.015 * (1 - s), 0, -0.1 * (1 - s))); mb.quaternion.copy(r[1]).multiply(QX(0.25 * (1 - s))); } })(R0.parts);
    R0.after = ((prevAfter) => () => { if (prevAfter) prevAfter();
      const dn = axis(g, 0, 0, -1), lf = axis(g, 1, 0, 0);
      if (x > sp.grab - 0.15 && x < sp.seat) steer(g + key, restW(g, 'mag'), sp.aim);
      if (x >= sp.drop && x < sp.pouch) fall(mb, dn.clone().multiplyScalar(0.9).addScaledVector(lf, 0.5).add(V(0, -0.5, 0)));
      else if (CY && x >= sp.pouch && x < sp.ins) placeW(mb, wrist().addScaledVector(lf, -CY.GR).addScaledVector(dn, -0.03), restQW(g, 'mag'));
      else if (x >= sp.pouch && x < sp.ins) placeW(mb, wrist().addScaledVector(dn, -GR), restQW(g, 'mag').multiply(QX(0.3))); })(R0.after);
    // left-hand (wrist) target through the mag phases, or null outside them
    return (home, from) => { const mw = restW(g, 'mag'), dn = axis(g, 0, 0, -1), lf = axis(g, 1, 0, 0), gp = (p) => p.addScaledVector(dn, GR);
      if (CY) { if (x < sp.grab) return arc(from, cw(0, mw.clone()), ss(x, sp.grab - 0.22, sp.grab), V(-0.05, -0.02, 0.04));
        if (x < sp.drop) return cw(ss(x, sp.grab, sp.pull), mw.clone());
        if (x < sp.pouch) return arc(cw(1, mw.clone()), POUCH(), sm3(x, sp.drop, sp.pouch), V(-0.06, 0.02, 0.05));
        if (x < sp.under) return arc(POUCH(), cw(1, mw.clone()), sm3(x, sp.pouch, sp.under), V(-0.08, -0.02, 0.07));
        return cw(x < sp.ins ? 1 : 1 - ss(x, sp.ins, sp.seat), mw.clone()); }
      const ripW = (s) => gp(mw.clone().addScaledVector(dn, RIP * s).addScaledVector(lf, 0.04 * s));
      if (x < sp.grab) return arc(from, gp(mw.clone()), ss(x, sp.grab - 0.22, sp.grab), V(-0.03, -0.05, 0.05));
      if (x < sp.drop) return ripW(ss(x, sp.grab, sp.pull));
      if (x < sp.pouch) return arc(ripW(1), POUCH(), sm3(x, sp.drop, sp.pouch), V(-0.06, 0.02, 0.05));
      const under = gp(mw.clone().addScaledVector(dn, 0.1).addScaledVector(lf, 0.015));
      if (x < sp.under) return arc(POUCH(), under, sm3(x, sp.pouch, sp.under), V(-0.05, -0.03, 0.07));
      if (x < sp.ins) return under;
      if (x < sp.seat) { const s = ss(x, sp.ins, sp.seat); return gp(mw.clone().addScaledVector(dn, 0.1 * (1 - s)).addScaledVector(lf, 0.015 * (1 - s))); }
      return gp(mw.clone()).addScaledVector(dn, -0.014 * win(x, sp.seat - 0.02, sp.seat, sp.seat + 0.03, sp.seat + 0.1)); };   // palm drives up through the slap
  }
  const magHold = (sp, x) => ((x > sp.grab - 0.03 && x < sp.drop) || (x > sp.pouch - 0.05 && x < sp.seat + 0.03) ? 1 : 0);

  // AR / carbine / battle / marksman / SMG / pulse / sniper / energy / mag-fed pump
  function riflePose(g, P, sp, R0, x, hand, Dn, hit) {
    const o = sp.off || [-0.03, 0.05, 0.03], ho = sp.hoff || [-0.02, 0.02, 0], po = sp.pose, hp = sp.hpose || po;
    const keys = [[0, 0, 0, 0, 0, 0, 0], [sp.snap, ...o, ...po], [sp.pull, o[0], o[1] + 0.01, o[2], po[0] + 0.07, po[1], po[2] - 0.06],
      [Math.min(sp.drop + 0.1, sp.ins - 0.05), ...o, ...po], [sp.ins, o[0], o[1] - 0.006, o[2], po[0] - 0.04, po[1], po[2]], [sp.seat + 0.04, o[0], o[1] + 0.012, o[2], po[0] + 0.04, po[1], po[2] + 0.05]];
    if (hand && hand !== 'pump') keys.push([sp.h0, ...ho, ...hp], [sp.h2, ho[0], ho[1] - 0.005, ho[2], hp[0] - 0.03, hp[1], hp[2] + 0.03]);
    if (hand === 'pump') keys.push([sp.h0, ...ho, ...hp], [sp.h2, ...ho, ...hp]);
    if (!hand && sp.fin) { const fo = sp.foff || ho; keys.push([sp.seat + 0.3, ...fo, ...sp.fin], [sp.fin2 || Dn - 0.3, ...fo, ...(sp.finB || sp.fin)]); }   // mythic finisher: present the moving part to the working hand
    keys.push([Dn, 0, 0, 0, 0, 0, 0]);
    applyKF(R0, KF(keys, x), mlOf(g + ':m'), win(x, sp.snap * 0.5, sp.snap, sp.seat + 0.04, hand && hand !== 'pump' ? sp.h0 : Dn - (sp.fin ? 0.25 : 0.1)));
    if (RLF[g]) { const w = ss(x, 0.02, sp.snap + 0.08) * (1 - ss(x, sp.seat + 0.02, Dn - 0.12)); R0.pos.x += RLF[g][0] * w; R0.pos.y += RLF[g][1] * w; R0.pos.z += RLF[g][2] * w; }
    R0.inn = ss(x, 0, sp.snap) * (1 - ss(x, Dn - 0.3, Dn));
    hit(sp.grab, [0, 0.07, 0], [0.3, 0, 0.25]);                          // release: the gun hops as the mag unlatches
    hit(sp.pull - 0.06, [0.03, -0.06, 0], [-0.35, 0.05, -0.3]);          // the hand tears the mag out, the gun is tugged after it
    hit(sp.seat, [0, 0.26, 0.06], [1.0, 0.1, -0.55]);                     // seat slap
    if (hand === 'side' || hand === 'top') hit(sp.h1, [0.06, 0, 0.12], [-0.5, 0.2, 0.7]);   // handle let go: the bolt slams home
    if (hand === 'slap') hit(sp.h0 + 0.05, [0.09, 0.02, 0], [0.1, 0.45, 0.9]);              // palm slaps the bolt catch
    if (hand === 'fist') hit(sp.h0 + 0.07, [0, 0.32, 0.05], [1.25, 0, -0.4]);              // fist punches the cell home
    if (hand === 'pump') { hit(sp.h0 + 0.12, [0, -0.02, -0.1], [-0.2, 0, 0.1]); hit(sp.h1 - 0.1, [0, 0.02, 0.16], [0.35, 0, -0.25]); }
    if (hand === 'bolt') { hit(sp.h0 + 0.1, [0, 0.03, 0], [0.25, 0, 0.3]); hit(sp.h2 - 0.1, [0, 0, -0.1], [-0.3, 0, -0.35]); }
    const magT = magPhases(g, sp, R0, x, ':m');
    R0.lt = (home) => {
      if (x < sp.seat + 0.04) return magT(home, home);
      const seated = magT(home, home);
      if (!hand) return homeArc(seated, home, ss(x, sp.seat + 0.05, Dn - 0.08));
      if (hand === 'pump') return x < sp.h0 ? homeArc(seated, home, ss(x, sp.seat + 0.05, sp.h0)) : home;   // back on the pump, which racks under the hand
      const dn = axis(g, 0, 0, -1), up = dn.clone().negate(), lf = axis(g, 1, 0, 0), bk = axis(g, 0, 1, 0);
      if (hand === 'fist') { const below = seated.clone().addScaledVector(dn, 0.07);   // wind up under the cell, punch it home
        if (x < sp.h0) return arc(seated, below, ss(x, sp.seat + 0.03, sp.h0), V(-0.02, -0.02, 0.03));
        if (x < sp.h1) return below.lerp(seated.clone().addScaledVector(up, 0.012), win(x, sp.h0, sp.h0 + 0.07, sp.h0 + 0.1, sp.h1));
        return homeArc(below, home, ss(x, sp.h1, Dn - 0.08)); }
      const outA = hand === 'bolt' ? lf.clone().negate() : hand === 'top' ? up : lf;   // the side the hand works from
      const c = gunPt(g, ...land(g, hand === 'slap' ? 'side' : hand).toArray());
      const base = c.addScaledVector(outA, 0.045).addScaledVector(hand === 'top' ? lf : dn, 0.045).addScaledVector(bk, 0.02);
      if (hand === 'slap') { const off = base.clone().addScaledVector(outA, 0.05);
        if (x < sp.h0) return arc(seated, off, ss(x, sp.seat + 0.04, sp.h0), outA.clone().multiplyScalar(0.04));
        const p = off.lerp(base, win(x, sp.h0, sp.h0 + 0.05, sp.h0 + 0.07, sp.h1)); return x < sp.h1 ? p : homeArc(p, home, ss(x, sp.h1, Dn - 0.06)); }
      if (x < sp.h0) return arc(seated, base, ss(x, sp.seat + 0.04, sp.h0), outA.clone().multiplyScalar(0.07));
      if (hand === 'bolt') { const lift = ss(x, sp.h0, sp.h0 + 0.12) - ss(x, sp.h2 - 0.12, sp.h2 - 0.02), back = ss(x, sp.h0 + 0.12, sp.h1) - ss(x, sp.h1 + 0.02, sp.h2 - 0.12);
        const p = base.clone().addScaledVector(up, 0.025 * lift).addScaledVector(bk, 0.08 * back); return x < sp.h2 ? p : homeArc(p, home, ss(x, sp.h2, Dn - 0.08)); }
      const pull = ss(x, sp.h0 + 0.02, sp.h1), off = ss(x, sp.h1, sp.h2), p = base.clone().addScaledVector(bk, (hand === 'top' ? 0.09 : 0.07) * pull).addScaledVector(outA, 0.05 * off);
      return x < sp.h2 ? p : homeArc(p, home, ss(x, sp.h2, Dn - 0.06));
    };
    const onAct = hand && hand !== 'pump' && x > sp.h0 - 0.08 && x < sp.h2 + 0.04;
    R0.lqw = magHold(sp, x) || onAct ? 1 : x < sp.seat + 0.1 ? 0.35 : 0.6;
    R0.lroll = onAct ? (window.__lroll ? window.__lroll[hand] || 0 : hand === 'side' || hand === 'slap' ? 1.25 : hand === 'top' ? Math.PI : hand === 'bolt' ? Math.PI : 0) : 0;
    R0.hold = Math.max(magHold(sp, x), onAct && hand !== 'slap' ? 1 : 0); R0.fist = hand === 'fist' && x > sp.seat + 0.05 && x < sp.h1 ? 1 : 0;
    R0.parts = ((prevParts) => () => { prevParts();
      const act = REST[g + '_bolt'] ? g + '_bolt' : REST[g + '_slide'] ? g + '_slide' : null;
      if (hand && act && hand !== 'pump') { const a = hand === 'bolt' ? (ss(x, sp.h0 + 0.12, sp.h1) - ss(x, sp.h1 + 0.02, sp.h2 - 0.12)) * 0.08
        : hand === 'slap' ? 0.03 * (1 - ss(x, sp.h0 + 0.04, sp.h0 + 0.07)) : (ss(x, sp.h0 + 0.02, sp.h1) - ss(x, sp.h1, sp.h1 + 0.03)) * (act.endsWith('slide') ? 0.026 : 0.045);
        vb[act].position.y = REST[act][0].y + a; }
      if (hand === 'pump' && REST[g + '_pump']) vb[g + '_pump'].position.y = REST[g + '_pump'][0].y + (GUNS[g].pumpT || 0.085) * win(x, sp.h0 + 0.02, sp.h0 + 0.14, sp.h0 + 0.2, sp.h1 - 0.1);
    })(R0.parts);
    return R0;
  }

  // sidearms + mag-fed hand cannons: rolled left, the mag slides out under gravity, new one from below, slap flips it upright
  function sidearmPose(g, P, sp, R0, x, empty, hit) {
    const Dn = sp.D[empty ? 1 : 0], o = sp.off, po = sp.pose, fa = empty ? 1 : 0.55, fl = po.map((v, i) => lerp(v, sp.fpose[i], fa)), n = g + '_mag', mb = vb[n], r = REST[n];
    const keys = [[0, 0, 0, 0, 0, 0, 0], [sp.snap, ...o, ...po], [sp.drop + 0.06, o[0], o[1] + 0.012, o[2], po[0] + 0.06, po[1], po[2] + 0.08], [sp.under, ...o, ...po],
      [sp.seat + 0.03, o[0], o[1] + 0.01, o[2], po[0] + 0.06, po[1], po[2] - 0.04], [sp.slap + 0.09, o[0] + 0.02, o[1] + 0.035, o[2], ...fl],
      [sp.slap + 0.22, o[0] * 0.6, o[1] * 0.7, o[2] * 0.5, ...fl.map((v) => v * 0.85)], [Dn, 0, 0, 0, 0, 0, 0]];
    applyKF(R0, KF(keys, x), mlOf(g + ':m'), win(x, sp.snap * 0.5, sp.snap, sp.seat, sp.slap));
    R0.inn = ss(x, 0, sp.snap) * (1 - ss(x, Dn - 0.3, Dn));
    hit(sp.drop, [0, 0.08, 0], [0.25, 0, 0.3]); hit(sp.seat, [0, 0.16, 0.03], [0.55, 0, -0.25]); hit(sp.slap, [0, 0.3, 0.04], [1.5, 0, -0.2]);
    const GR = 0.1;
    R0.lt = (home) => { const mw = restW(g, 'mag'), dn = axis(g, 0, 0, -1), gp = (p) => p.addScaledVector(dn, GR);
      if (x < sp.pouch) return arc(home, POUCH(), sm3(x, 0, sp.pouch), V(-0.03, -0.02, 0.04));
      const under = gp(mw.clone().addScaledVector(dn, 0.11));
      if (x < sp.under) return arc(POUCH(), under, sm3(x, sp.pouch, sp.under), V(-0.06, -0.02, 0.07));
      if (x < sp.seat) return gp(mw.clone().addScaledVector(dn, 0.11 * (1 - ss(x, sp.under, sp.seat))));
      const seated = gp(mw.clone()), low = seated.clone().addScaledVector(dn, 0.06);
      if (x < sp.slap) return seated.clone().lerp(low, ss(x, sp.seat + 0.02, sp.slap - 0.06)).lerp(seated, ss(x, sp.slap - 0.06, sp.slap));   // drop the palm, slap it home
      return homeArc(seated, home, ss(x, sp.slap + 0.04, Dn - 0.08)); };
    R0.lqw = x > sp.under - 0.12 && x < sp.slap + 0.05 ? 1 : 0.3; R0.hold = x > sp.pouch - 0.05 && x < sp.seat + 0.02 ? 1 : 0; R0.fist = x > sp.seat + 0.02 && x < sp.slap + 0.04 ? 0.5 : 0;
    R0.parts = () => {
      if (x < sp.drop) { mb.position.copy(r[0]); mb.quaternion.copy(r[1]); }
      else if (x >= sp.under) { const s = ss(x, sp.under, sp.seat); mb.position.copy(r[0]).add(V(0, 0, -0.11 * (1 - s))); mb.quaternion.copy(r[1]); }
      const sl = REST[g + '_slide']; if (sl && empty) vb[g + '_slide'].position.y = sl[0].y + 0.026 * (1 - ss(x, sp.slap, sp.slap + 0.03)); };   // slide locked back until the slap
    R0.after = () => { const dn = axis(g, 0, 0, -1);
      if (x > sp.snap * 0.5 && x < sp.seat) steer(g + ':m', restW(g, 'mag'), sp.aim);
      if (x >= sp.drop && x < sp.pouch) fall(mb, dn.clone().multiplyScalar(1.1));
      else if (x >= sp.pouch && x < sp.under) placeW(mb, wrist().addScaledVector(dn, -GR), restQW(g, 'mag')); };
    return R0;
  }

  // hand cannon (cylinder): roll left, flick upright and drive the ejector, speedloader up from below, lower to point left with the
  // cylinder facing the eye, twist the loader off, wrist flick shuts it, back to the hip
  function hcPose(g, P, R0, x, hit) {
    const keys = [[0, 0, 0, 0, 0, 0, 0], [0.1, -0.03, 0.01, 0, 0.35, 0.05, 0.6], [0.24, -0.07, 0.05, 0.02, 1.4, 0, 0.22], [0.34, -0.07, 0.06, 0.02, 1.48, 0, 0.26],
      [0.84, -0.07, 0.05, 0.02, 1.4, 0, 0.24], [0.95, -0.07, 0.065, 0.02, 1.34, 0, 0.2], [1.12, -0.1, -0.02, 0, 0.12, 1.25, -0.15], [1.36, -0.1, -0.025, 0, 0.1, 1.2, -0.12],
      [1.45, -0.08, -0.01, 0, 0.3, 0.85, -0.55], [1.95, 0, 0, 0, 0, 0, 0]];
    const kf = KF(keys, x), w1 = win(x, 0.2, 0.3, 0.9, 1.0), w2 = win(x, 1.02, 1.12, 1.38, 1.46), m1 = mlOf(g + ':c1'), m2 = mlOf(g + ':c2');
    applyKF(R0, kf, [m1[0] * w1 + m2[0] * w2, m1[1] * w1 + m2[1] * w2], 1);
    R0.inn = ss(x, 0, 0.1) * (1 - ss(x, 1.6, 1.95));
    hit(0.1, [-0.03, 0.03, 0], [0.12, 0.05, 0.7]);           // cylinder swings out
    hit(0.27, [0, -0.07, 0.02], [-0.5, 0, 0.1]);             // palm drives the ejector, empties fall
    hit(0.95, [0, 0.06, 0], [0.35, 0, 0.05]);                // speedloader pushed home from below
    hit(1.45, [0.05, 0.05, 0], [0.25, -0.15, -1.6]);         // wrist flick: cylinder shut
    const open = ss(x, 0.06, 0.2) - ss(x, 1.4, 1.46);
    R0.lt = (home) => { const c = cylPt(g), dn = axis(g, 0, 0, -1), lf = axis(g, 1, 0, 0), bk = axis(g, 0, 1, 0);
      const ej = c.clone().addScaledVector(lf, 0.035).addScaledVector(bk, -0.035).addScaledVector(dn, 0.03);
      if (x < 0.22) return arc(home, ej, ss(x, 0.02, 0.22), V(-0.03, -0.04, 0.05));
      if (x < 0.32) return ej.addScaledVector(bk, 0.03 * win(x, 0.22, 0.26, 0.28, 0.32));
      const under = c.clone().addScaledVector(bk, 0.11).addScaledVector(lf, 0.01).addScaledVector(dn, 0.02), inP = c.clone().addScaledVector(bk, 0.05).addScaledVector(dn, 0.02);
      if (x < 0.62) return arc(ej, POUCH(), sm3(x, 0.32, 0.62), V(-0.06, 0, 0.05));
      if (x < 0.84) return arc(POUCH(), under, sm3(x, 0.62, 0.84), V(-0.05, -0.03, 0.07));
      if (x < 0.95) return under.lerp(inP, ss(x, 0.84, 0.95));
      if (x < 1.38) return inP.addScaledVector(bk, 0.05 * ss(x, 1.22, 1.36)).addScaledVector(lf, 0.006 * Math.sin(x * 40) * win(x, 1.12, 1.15, 1.2, 1.24));   // twist the loader free, pull it off
      return homeArc(inP.addScaledVector(bk, 0.05), home, ss(x, 1.38, 1.9)); };
    R0.lqw = x < 0.32 || (x > 0.78 && x < 1.38) ? 1 : 0.3; R0.hold = x > 0.58 && x < 1.36 ? 1 : 0;
    R0.parts = () => {   // cylinder out on the crane (real crane on the base revolver; the others swing the cylinder bone out)
      const cr = vb[g + '_crane'], cy = vb[g + '_cylinder'];
      if (REST[g + '_crane'] && REST[g + '_cylinder'] && cy.parent !== cr) {   // crane + cylinder as sibling bones (mythic revolvers): the crane pin is the crane bone,
        const q = QY(1.5 * open), pv = REST[g + '_crane'][0];                    // cylinder + ejector orbit it out to the left, the ejector rod strokes on the eject
        cr.quaternion.copy(REST[g + '_crane'][1]).multiply(q);
        for (const sfx of ['_cylinder', '_mag']) { const b = vb[g + sfx], r = REST[g + sfx]; if (!b || !r) continue;
          b.position.copy(r[0]).sub(pv).applyQuaternion(q).add(pv); b.quaternion.copy(q).multiply(r[1]); }
        if (vb[g + '_mag']) vb[g + '_mag'].position.add(V(0, 0.024 * win(x, 0.22, 0.26, 0.31, 0.38), 0).applyQuaternion(q));
        return; }
      if (REST[g + '_crane']) vb[g + '_crane'].quaternion.copy(REST[g + '_crane'][1]).multiply(QY(1.35 * open));
      else if (REST[g + '_cylinder']) vb[g + '_cylinder'].position.addScaledVector(V(1, 0, -0.45), 0.032 * open); };
    R0.after = () => { const c = cylPt(g), bk = axis(g, 0, 1, 0);
      if (x > 0.3 && x < 0.9) steer(g + ':c1', c, [0.22, -0.1]); if (x > 1.12 && x < 1.38) steer(g + ':c2', c, [0.05, -0.42]);
      if (x > 0.6 && x < 1.5) { const hp = wrist().lerp(vb.mixamorigLeftHandMiddle1.getWorldPosition(V()), 0.8), seat = c.clone().addScaledVector(bk, 0.03);
        LOADER.position.copy(hp.lerp(seat, win(x, 0.86, 0.95, 1.22, 1.32))); LOADER.quaternion.setFromUnitVectors(V(0, 1, 0), bk.clone().negate()); LOADER.visible = true; const nC = (GUNS[g] || {}).chambers || 6; if (LOADER.userData.n !== nC) { LOADER.userData.n = nC; LOADER.userData.r.forEach((r, i) => { r.visible = i < nC; const a = i * 2 * Math.PI / nC, q = nC > 6 ? 0.0135 : 0.011; r.position.set(Math.cos(a) * q, 0.023, Math.sin(a) * q); }); } } };
    return R0;
  }

  // slot reload: gun tipped so the reels face the player, index finger swipes each reel down in turn, then the verdict gesture
  function slotPose(g, P, R0, x, hit) {
    const { D, spin, ges } = RL_SLOT, sl = window.__slot || { good: 1 };
    const tip = window.__tip || [0.15, 1.3, 0.3], o = window.__toff || [0.04, 0.06, -0.06], ge = [-0.02, -0.03, 0.0];
    const keys = [[0, 0, 0, 0, 0, 0, 0], [0.4, ...o, ...tip], [spin[2][1], o[0], o[1] + 0.005, o[2], tip[0] + 0.04, tip[1], tip[2]],
      [ges[0] + 0.15, ...ge, 0.05, -0.15, 0.25], [ges[1] - 0.1, ...ge, 0.05, -0.15, 0.25], [D, 0, 0, 0, 0, 0, 0]];
    applyKF(R0, KF(keys, x), [0, 0], 0);
    R0.inn = ss(x, 0, 0.35) * (1 - ss(x, D - 0.35, D));
    spin.forEach(([t0, t1]) => { hit(t0 - 0.02, [0, -0.03, 0], [-0.25, 0, 0.12]); hit(t1, [0, 0.03, 0], [0.18, 0, -0.08]); });
    const root = vb[g + '_root'], reelW = (i) => { const o = root && root.getObjectByName('Reel' + (i + 1)); return o ? o.getWorldPosition(V()) : root.getWorldPosition(V()); };
    // which reel the hand is working: approach (t0-0.34..t0-0.14) to the top of the reel, swipe down (..t0+0.04), hover off
    let ri = -1; spin.forEach(([t0], i) => { if (x >= t0 - 0.42 && x < t0 + 0.34) ri = i; });
    const swipe = (i, u) => { const lf = axis(g, 1, 0, 0), up = axis(g, 0, 0, 1), bk = axis(g, 0, 1, 0);
      return reelW(i).addScaledVector(lf, (window.__sw || [0.035, -0.11, 0.045, 0.05])[0]).addScaledVector(bk, (window.__sw || [0.035, -0.11, 0.045, 0.05])[1]).addScaledVector(up, (window.__sw || [0.035, -0.11, 0.045, 0.05])[2] - (window.__sw || [0.035, -0.11, 0.045, 0.05])[3] * u); };
    const gesW = () => { const cam = vmCam.getWorldPosition(V()), cu = V(0, 1, 0).applyQuaternion(vmCam.getWorldQuaternion(new THREE.Quaternion())), r2 = reelW(1);
      const gp = window.__gp || [0.05, 0.06, -0.04], cr = V(1, 0, 0).applyQuaternion(vmCam.getWorldQuaternion(new THREE.Quaternion()));
      const p = r2.clone().lerp(cam, gp[0]).addScaledVector(cu, gp[1]).addScaledVector(cr, gp[2]);
      if (!sl.good) p.lerp(r2, 0.12 * Math.max(0, Math.sin((x - ges[0] - 0.3) * 14)) * win(x, ges[0] + 0.3, ges[0] + 0.35, ges[1] - 0.35, ges[1] - 0.25));   // jabs it at the gun
      else p.addScaledVector(cu, 0.012 * Math.sin((x - ges[0]) * 9) * win(x, ges[0] + 0.3, ges[0] + 0.4, ges[1] - 0.3, ges[1] - 0.2));                       // little pump of the thumb
      return p; };
    R0.lt = (home) => {
      if (x < spin[0][0] - 0.42) return arc(home, swipe(0, 0), ss(x, 0.15, spin[0][0] - 0.42), V(-0.02, 0.03, 0.05));
      if (ri >= 0) { const t0 = spin[ri][0];
        if (x < t0 - 0.14) return ri === 0 ? swipe(0, 0) : arc(swipe(ri - 1, 1), swipe(ri, 0), ss(x, t0 - 0.42, t0 - 0.14), V(0, 0.03, 0.03));
        if (x < t0 + 0.04) return swipe(ri, ss(x, t0 - 0.14, t0 + 0.04));
        return swipe(ri, 1); }
      if (x < ges[0] - 0.05) return arc(swipe(2, 1), gesW(), ss(x, spin[2][0] + 0.34, ges[0] + 0.05), V(0, 0.04, 0.04));
      if (x < ges[1]) return gesW();
      return homeArc(gesW(), home, ss(x, ges[1], D - 0.08)); };
    R0.lqw = 0; R0.hold = 0;
    // hand orientation + finger gesture, applied after the grip fingers (see the left-hand block)
    const gw = win(x, ges[0] - 0.25, ges[0] + 0.05, ges[1] - 0.05, ges[1] + 0.2), pw = win(x, 0.3, 0.55, spin[2][0] + 0.3, ges[0] - 0.1);
    R0.gesture = gw > pw ? (sl.good ? 'thumb' : 'middle') : 'point'; R0.gw = Math.max(gw, pw);
    // hand bone axes (measured): +Y = finger direction, +Z = palm normal, -X = index side
    const basis = (y, z0) => { const yy = y.clone().normalize(), xx = yy.clone().cross(z0).normalize(), z = xx.clone().cross(yy).normalize(); return new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(xx, yy, z)); };
    R0.handQ = () => { const cq = vmCam.getWorldQuaternion(new THREE.Quaternion()), cu = V(0, 1, 0).applyQuaternion(cq), cb = V(0, 0, 1).applyQuaternion(cq), cr = V(1, 0, 0).applyQuaternion(cq);
      if (R0.gesture === 'point') { const fw = window.__fy || [0.15, -0.25, 1.0], lf = axis(g, 1, 0, 0);
        return basis(axis(g, 0, 0, -1).multiplyScalar(fw[0]).addScaledVector(lf, fw[1]).addScaledVector(axis(g, 0, 1, 0), fw[2]), lf.clone().negate()); }   // pad of the index on the reel face
      if (sl.good) { const k = window.__tu || [0, -0.3]; return basis(cr.clone().addScaledVector(cu, k[0]).addScaledVector(cb, k[1]), cb.clone().addScaledVector(cr, -0.2)); }   // thumbs up: fist across, thumb to the sky
      return basis(cu.clone().addScaledVector(cb, -0.2), cb);                                                    // middle finger up, back of the hand to the gun
    };
    return R0;
  }

  // pump: thrown up with the loading port turned to the free hand, one shell at a time from the caddy, rack
  function shellPose(g, P, R0, x, hit) {
    const N = S.reloadN, { T0, per, tail } = RL_SHELL, end = T0 + N * per, Dn = end + tail;
    const po = [1.1, -0.1, -1.15], o = [-0.05, -0.04, -0.1], rk = [0.55, -0.05, -0.4], ro = [0, 0.03, 0];
    const keys = [[0, 0, 0, 0, 0, 0, 0], [0.3, ...o, ...po], [Math.max(0.31, end - 0.02), ...o, ...po], [end + 0.16, ...ro, ...rk], [end + 0.36, ro[0], ro[1] + 0.01, ro[2], rk[0] + 0.05, rk[1], rk[2] - 0.05], [Dn, 0, 0, 0, 0, 0, 0]];
    applyKF(R0, KF(keys, x), mlOf(g + ':s'), win(x, 0.15, 0.3, end, end + 0.12));
    R0.inn = ss(x, 0, 0.3) * (1 - ss(x, Dn - 0.35, Dn));
    for (let i = 0; i < N; i++) hit(T0 + (i + 0.62) * per, [0, -0.05, 0.06], [-0.2, 0.04, 0.15]);   // thumb pushes the shell past the latch
    hit(end + 0.3, [0, 0.02, 0.16], [0.35, 0, -0.25]);                                             // pump slammed home
    const port = () => gunPt(g, 0, g === 'shotgun' ? -0.1 : -0.12, g === 'shotgun' ? -0.075 : -0.06);
    const i = Math.floor((x - T0) / per), s = (x - T0 - i * per) / per, on = x >= T0 && x < end;
    R0.lt = (home) => { const dn = axis(g, 0, 0, -1), bk = axis(g, 0, 1, 0), pt = port().addScaledVector(dn, 0.06);
      if (x < T0) return arc(home, CADDY(), sm3(x, 0.02, T0), V(-0.04, -0.03, 0.05));
      if (!on) return home;
      const push = win(s, 0.45, 0.58, 0.68, 0.8), p = arc(CADDY(), pt, sm3(s, 0, 0.45), V(-0.05, 0.03, 0.06)).addScaledVector(dn, -0.025 * push).addScaledVector(bk, -0.03 * push);
      if (s < 0.72) return p; return i === N - 1 ? homeArc(p, home, ss(s, 0.72, 1)) : arc(p, CADDY(), sm3(s, 0.72, 1), V(-0.05, 0.03, 0.06)); };
    R0.lqw = on && s > 0.3 && s < 0.78 ? 1 : 0.4; R0.hold = on && s < 0.7 ? 1 : 0; R0.pw = win(x, end - 0.25, end, end + 0.32, end + 0.5);
    R0.parts = () => { if (REST[g + '_pump']) vb[g + '_pump'].position.y = REST[g + '_pump'][0].y + (GUNS[g].pumpT || 0.085) * win(x, end + 0.1, end + 0.2, end + 0.24, end + 0.3); };
    R0.after = () => { if (x > 0.35 && x < end) steer(g + ':s', port(), [0.12, -0.6]);
      const sh = vb[g + '_shell'], show = on && s > 0.04 && s < 0.66;
      sock[g].forEach((so) => { if (so.name === 'SOCKET_' + g + '_Shell') { so.visible = show; so.traverse((q) => (q.visible = show)); } });
      if (show && sh) { sh.position.copy(sh.parent.worldToLocal(vb.mixamorigLeftHandIndex1.getWorldPosition(V()))); sh.updateMatrixWorld(true); } };
    return R0;
  }

  // LMG: swing left and low, flip the feed cover up, box swap, lay the belt, slam the cover (+ charging handle when empty)
  function lmgPose(g, P, sp, R0, x, empty, hit) {
    const Dn = sp.D[empty ? 1 : 0], A = [...sp.offA, ...sp.poseA], B = [...sp.offB, ...sp.poseB], Hs = [-0.02, 0.02, 0, 0.55, 0.1, -0.3];
    const keys = [[0, 0, 0, 0, 0, 0, 0], [sp.snap, ...A], [sp.grab - 0.12, ...A], [sp.grab + 0.05, ...B], [sp.seat + 0.04, ...B], [sp.belt - 0.1, ...A], [sp.slam - 0.05, ...A],
      [sp.slam + 0.06, A[0], A[1] - 0.01, A[2], A[3] - 0.06, A[4], A[5]]];
    if (empty) keys.push([sp.h0, ...Hs], [sp.h2, ...Hs]);
    keys.push([Dn, 0, 0, 0, 0, 0, 0]);
    applyKF(R0, KF(keys, x), mlOf(g + ':l'), win(x, sp.grab - 0.1, sp.grab + 0.05, sp.seat + 0.04, sp.belt - 0.1));
    R0.inn = ss(x, 0, sp.snap) * (1 - ss(x, Dn - 0.35, Dn));
    hit(sp.open, [0, 0.04, 0], [0.15, 0, 0.1]); hit(sp.grab, [0, 0.06, 0], [0.25, 0, 0.2]); hit(sp.pull - 0.06, [0.03, -0.06, 0], [-0.3, 0.05, -0.25]);
    hit(sp.seat, [0, 0.22, 0.05], [0.8, 0.1, -0.4]); hit(sp.slam, [0, -0.18, 0], [-0.9, 0, 0.1]); if (empty) hit(sp.h1, [0.06, 0, 0.12], [-0.5, 0.2, 0.7]);
    const magT = magPhases(g, sp, R0, x, ':l', 0.085, 0.16);
    R0.lt = (home) => { const dn = axis(g, 0, 0, -1), up = dn.clone().negate(), lf = axis(g, 1, 0, 0), bk = axis(g, 0, 1, 0);
      const cover = gunPt(g, ...land(g, 'cover').toArray()).addScaledVector(up, 0.05).addScaledVector(lf, 0.04), lifted = cover.clone().addScaledVector(up, 0.09).addScaledVector(bk, 0.02);
      if (x < 0.3) return arc(home, cover, ss(x, 0.02, 0.3), V(-0.03, 0.02, 0.05));
      if (x < 0.5) return cover.lerp(lifted, ss(x, 0.32, 0.48));
      if (x < sp.seat + 0.04) return magT(home, lifted);
      const seated = magT(home, home), bS = cover.clone().addScaledVector(lf, 0.03), bE = cover.clone().addScaledVector(lf, -0.05);
      if (x < sp.belt) return arc(seated, bS, ss(x, sp.seat + 0.04, sp.belt), V(-0.03, 0.03, 0.04));
      if (x < sp.belt + 0.32) return bS.lerp(bE, ss(x, sp.belt, sp.belt + 0.32));                       // lay the belt across the tray
      if (x < sp.slam) return bE.lerp(lifted, ss(x, sp.belt + 0.34, sp.slam - 0.12)).lerp(cover.clone().addScaledVector(up, -0.015), ss(x, sp.slam - 0.1, sp.slam));   // cover up, slammed down
      if (!empty) return homeArc(cover, home, ss(x, sp.slam + 0.05, Dn - 0.06));
      const base = gunPt(g, ...land(g, 'side').toArray()).addScaledVector(lf, 0.045).addScaledVector(dn, 0.045).addScaledVector(bk, 0.02);
      if (x < sp.h0) return arc(cover, base, ss(x, sp.slam + 0.05, sp.h0), lf.clone().multiplyScalar(0.07));
      const p = base.clone().addScaledVector(bk, 0.07 * ss(x, sp.h0 + 0.02, sp.h1)).addScaledVector(lf, 0.05 * ss(x, sp.h1, sp.h2));
      return x < sp.h2 ? p : homeArc(p, home, ss(x, sp.h2, Dn - 0.06)); };
    const onCover = (x > 0.24 && x < 0.52) || (x > sp.belt - 0.05 && x < sp.slam + 0.05), onAct = empty && x > sp.h0 - 0.08 && x < sp.h2 + 0.04;
    R0.lqw = magHold(sp, x) || onCover || onAct ? 1 : 0.4; R0.lroll = onCover ? Math.PI : onAct ? 1.25 : 0; R0.hold = Math.max(magHold(sp, x), onAct ? 1 : 0);
    R0.parts = ((prevParts) => () => { prevParts(); const b = REST[g + '_bolt']; if (b && empty) vb[g + '_bolt'].position.y = b[0].y + 0.045 * (ss(x, sp.h0 + 0.02, sp.h1) - ss(x, sp.h1, sp.h1 + 0.03));
      if (REST[g + '_aux']) vb[g + '_aux'].quaternion.copy(REST[g + '_aux'][1]).multiply(QX(-1.3 * (ss(x, 0.32, 0.48) - ss(x, sp.slam - 0.1, sp.slam)))); })(R0.parts);
    return R0;
  }

  // launchers: lowered and swung muzzle-left with the breech up, the spent round pops out, a fresh one comes up from the belt and is
  // pushed down into the breech from above, palm slaps it shut
  function launcherPose(g, P, sp, R0, x, hit) {
    const UP = ((GUNS[g] || {}).magAx || [0, 0, 1])[2] < 0, Dn = sp.D[0], o = UP ? [sp.off[0], sp.off[1] + 0.1, sp.off[2] - 0.06] : sp.off, po = sp.pose, n = g + '_mag', mb = vb[n], hasM = !!REST[n], MA = (GUNS[g] || {}).magAx || [0, 0, 1];   // magAx: the axis the mag leaves along (side-loading drums)
    const keys = [[0, 0, 0, 0, 0, 0, 0], [sp.snap, ...o, ...po], [sp.ins, ...o, ...po], [sp.seat, o[0], o[1] - 0.015, o[2], po[0] - 0.05, po[1], po[2]],
      [sp.slapT + 0.06, o[0], o[1] - 0.01, o[2], po[0] - 0.06, po[1], po[2] + 0.05], [Dn, 0, 0, 0, 0, 0, 0]];
    applyKF(R0, KF(keys, x), mlOf(g + ':r'), win(x, sp.snap * 0.5, sp.snap, sp.slapT, sp.slapT + 0.2));
    R0.inn = ss(x, 0, sp.snap) * (1 - ss(x, Dn - 0.35, Dn));
    hit(sp.eject, [0, 0.05, 0.04], [0.2, 0, 0.1]); hit(sp.seat, [0, -0.12, 0], [-0.5, 0, 0]); hit(sp.slapT, [0, -0.15, 0.02], [-0.6, 0, 0.2]);
    const DW = (GUNS[g] || {}).magW || 0.13, BL = MA[2] < 0, RW = MA[0] ? DW / 2 + 0.01 : BL ? ((GUNS[g] || {}).magH || 0.13) + 0.01 : 0.06, MD = MA[0] ? DW : 0.13;   // wrist above the round; a wide side-loading drum has to travel its whole width
    const brW = () => (hasM ? restW(g, 'mag') : gunPt(g, 0, -0.06, 0.04));
    R0.lt = (home) => { const up = axis(g, ...MA), lf = axis(g, 1, 0, 0), mw = brW(), above = mw.clone().addScaledVector(up, MD + RW).addScaledVector(lf, 0.01);
      if (x < sp.pouch) return arc(home, POUCH(), sm3(x, 0.02, sp.pouch), V(-0.03, -0.02, 0.04));
      if (x < sp.above) return arc(POUCH(), above, sm3(x, sp.pouch, sp.above), V(-0.04, 0.12, 0.06));
      if (x < sp.ins) return above;
      const inP = mw.clone().addScaledVector(up, RW);
      if (x < sp.seat) return above.lerp(inP, ss(x, sp.ins, sp.seat));
      const slapP = inP.clone().addScaledVector(up, 0.05 * (ss(x, sp.seat + 0.02, sp.slapT - 0.08) - ss(x, sp.slapT - 0.07, sp.slapT)));
      return x < sp.slapT + 0.03 ? slapP : homeArc(slapP, home, ss(x, sp.slapT + 0.03, Dn - 0.06)); };
    R0.lqw = x > sp.above - 0.08 && x < sp.slapT + 0.04 ? 1 : 0.3; R0.lroll = !BL && x > sp.pouch && x < sp.slapT + 0.04 ? Math.PI : 0; R0.hold = x > sp.pouch - 0.05 && x < sp.seat + 0.02 ? 1 : 0;
    R0.parts = () => { if (hasM && x >= sp.ins) { const s = ss(x, sp.ins, sp.seat); mb.position.copy(REST[n][0]).add(V(...MA).multiplyScalar(MD * (1 - s))); mb.quaternion.copy(REST[n][1]); } };
    R0.after = () => { if (x > sp.snap && x < sp.seat) steer(g + ':r', brW(), sp.aim); if (!hasM) return; const up = axis(g, ...MA), bk = MA[2] ? axis(g, 0, 1, 0) : axis(g, 0, 0, -1);
      if (x >= sp.eject && x < sp.pouch) fall(mb, up.clone().multiplyScalar(0.9).addScaledVector(bk, 0.5));
      else if (x >= sp.pouch && x < sp.ins) placeW(mb, wrist().addScaledVector(up, -RW), restQW(g, 'mag')); };
    return R0;
  }

  // drum launcher (ALL-TRUSTED): cant, thumb the gate, feed each grenade, index, snap shut (unchanged choreography)
  function drumPose(g, P, R, prev, R0) {
    const hit = (te, p, r) => { if (prev < te && R >= te) R0.kick.push([p, r]); };
    const N = S.reloadN, T0 = 0.45, per = 0.4, end = T0 + N * per, inn = ss(R, 0, 0.32) - ss(R, end + 0.1, end + 0.5); R0.inn = inn;
    R0.pos.set(-0.08 * inn, 0.04 * inn, 0.05 * inn); R0.rot = P.tilt.map((v) => v * inn);
    hit(0.4, [0, 0.05, 0], [0.2, 0, 0.25]);
    for (let i = 0; i < N; i++) hit(T0 + (i + 0.62) * per, [0, -0.04, 0.05], [-0.15, 0.03, 0.12]);
    hit(end + 0.12, [0.04, 0.06, 0], [0.25, 0, -0.4]);
    const uu = ((R - T0) % per) / per, on = R > T0 && R < end, out = on ? (uu < 0.38 ? sm3(uu, 0, 0.38) : 1 - sm3(uu, 0.38, 0.66)) : 0;
    R0.lw = ss(R, 0.05, 0.3) - ss(R, end + 0.1, end + 0.4);
    R0.lt = () => arc(cylPt(g).add(V(-0.05, -0.04, 0)), CADDY(), out, V(-0.07, 0.05, 0.08));
    return R0;
  }
  function inspectParts(g, t) {
    if (g === 'pistol') vb.pistol_slide.position.y = REST.pistol_slide[0].y + 0.012 * bump(t, 0.4, 0.55, 0.85);            // press check
    if (g === 'shotgun') vb.shotgun_pump.position.y = REST.shotgun_pump[0].y + 0.04 * bump(t, 0.6, 0.8, 1.1);              // half-rack
    if (g === 'sniper') vb.sniper_bolt.quaternion.copy(REST.sniper_bolt[1]).multiply(new THREE.Quaternion().setFromAxisAngle(V(0, 1, 0), -1.2 * bump(t, 2.1, 2.3, 2.7)));
    if (g === 'rifle') vb.rifle_bolt.position.y = REST.rifle_bolt[0].y + 0.03 * bump(t, 1.9, 2.05, 2.25);
    if (g === 'harrow') { vb.harrow_bolt.position.y = REST.harrow_bolt[0].y + 0.035 * bump(t, 1.9, 2.05, 2.3); vb.harrow_mag.position.z = REST.harrow_mag[0].z - 0.025 * bump(t, 0.9, 1.05, 1.35); }   // chamber check, mag press
    const turn = (n, ax, a) => { if (REST[n]) vb[n].quaternion.copy(REST[n][1]).multiply(new THREE.Quaternion().setFromAxisAngle(ax, a)); };
    if (g === 'reissue') { vb.reissue_bolt.position.y = REST.reissue_bolt[0].y + 0.035 * bump(t, 1.9, 2.05, 2.3); turn('reissue_aux', V(1, 0, 0), 0.8 * bump(t, 0.6, 0.75, 1.2)); }   // chamber check, flick the selector
    if (g === 'defender') { vb.defender_pump.position.y = REST.defender_pump[0].y + 0.045 * bump(t, 0.6, 0.8, 1.1); turn('defender_aux', V(1, 0, 0), 0.4 * bump(t, 1.9, 2.0, 2.3)); }
    if (g === 'trusted') turn('trusted_cylinder', V(0, 1, 0), 2 * Math.PI * sm(t, 0.7, 2.2));                         // spin the drum by hand, listen to it click
    if (g === 'peb') { turn('peb_cylinder', V(0, 1, 0), 6 * Math.PI * sm(t, 0.6, 2.4)); vb.peb_aux.position.z = REST.peb_aux[0].z + 0.012 * bump(t, 1.2, 1.4, 2.4); vb.peb_aux2.position.z = REST.peb_aux2[0].z - 0.012 * bump(t, 1.2, 1.4, 2.4); }
    if (g === 'hvr') turn('hvr_cylinder', V(0, 1, 0), 4 * Math.PI * sm(t, 0.7, 1.8));
    if (g === 'amr') vb.amr_bolt.position.y = REST.amr_bolt[0].y + 0.09 * bump(t, 1.2, 1.5, 2.0);
    if (g === 'response') turn('response_cylinder', V(0, 1, 0), 4 * Math.PI * sm(t, 0.7, 1.8));
    if (g === 'revolver') { const open = sm(t, 0.4, 0.6) - sm(t, 1.9, 2.05); vb.revolver_crane.quaternion.copy(REST.revolver_crane[1]).multiply(new THREE.Quaternion().setFromAxisAngle(V(0, 1, 0), 1.35 * open));
      vb.revolver_cylinder.quaternion.copy(REST.revolver_cylinder[1]).multiply(new THREE.Quaternion().setFromAxisAngle(V(0, 1, 0), 4 * Math.PI * sm(t, 0.7, 1.8))); }
  }
  return out;
}
