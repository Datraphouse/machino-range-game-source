import { GRIPS, RIGHT_FINGERS } from './grips.js';
import { loadCity, SUN_DIR } from './citymap.js'; import { loadIsland } from './islandmap.js';
import HOLDT from './hold.json'; import { pgOf } from './pistolgrip.js';
import HANDT from './handpose.json';
import { createFP, ZLV, FP_TUNING, studioEnv, reloadSpec, RSTY, RL_SHELL, RL_HC, RL_SLOT, CSW_STRIP, meshIn } from './fp.js';
import { music } from './music.js';
import { SFXHOOK, sfx as SFXP, sfxGun, sfxCls, sfxPrep, sfxMyth, sfxWorld, sfxHit, sfxTick, sfxMove, sfxFly, sfxBoom, sfxFar, sfxStepFar, sfxAlarm, sfxKO, sfxBR, sfxVol, sfxSplat, sfxVoid, sfxFlame, audioStart } from './sfx.js'; import { createVoidFX } from './voidfx.js'; import { createProps } from './props.js';
import { createMagmaFX } from './magmafx.js';
import { createFlameFX } from './flamefx.js';
import { createCrosshair, archOf } from './crosshair.js';
import { createGunFX } from './gunfx.js'; import { createHitFX } from './hitfx.js';
import { createFlightFX } from './flightfx.js';
import { createMoveFeel } from './movefeel.js';
import { createBoomFX } from './boomfx.js';
import { createDebug } from './debug.js';
let fp = null;
const BUILD = typeof __BUILD__ !== 'undefined' ? __BUILD__ : (document.currentScript && (/v=(\w+)/.exec(document.currentScript.src) || [])[1]) || Date.now();   // same version = browser cache is reused
// Machino weapon-animation test range. Plays the Blender-baked clips (machino.glb, NLA tracks, 60 fps)
// through one AnimationMixer with an upper/lower body split, additive fire/aim offsets and per-gun sockets.
import * as THREE from 'three';
import { upgradeOptic } from './optics3d.js';
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { unpackGLB } from './mq.js';
import { beltInit, beltTick } from './belt.js';
import { skyEnv, createPost } from './post.js'; import { createHeroes, savedHero, HEROES } from './heroes.js'; import { createPad } from './pad.js'; import { createBR, ROSTER } from './br.js'; import { createMenu } from './menu.js';

// a lit screen seen only from its front: keep the triangles facing the way the screen faces (drops the side walls of its cells, so a sight stays clear from behind)
function frontOnly(g) {
  if (!g.index) return;
  const p = g.attributes.position, ix = g.index.array, A = new THREE.Vector3(), B = new THREE.Vector3(), C = new THREE.Vector3(), N = [], sum = new THREE.Vector3();
  for (let i = 0; i < ix.length; i += 3) { A.fromBufferAttribute(p, ix[i]); B.fromBufferAttribute(p, ix[i + 1]).sub(A); C.fromBufferAttribute(p, ix[i + 2]).sub(A); const n = B.cross(C).clone(); N.push(n); sum.add(n); }
  sum.normalize(); const keep = []; N.forEach((n, k) => { if (n.lengthSq() && n.normalize().dot(sum) > 0.9) keep.push(ix[k * 3], ix[k * 3 + 1], ix[k * 3 + 2]); }); g.setIndex(keep);
}
const LUX = { map: null, rot: new THREE.Euler() }, SHINE = { value: 1 }; window.__shine = SHINE;   // Legendary polish amount (0 = old paint)
const GUNS = {
  rifle:    { label: 'MILITARY — assault rifle', auto: 0.095, additiveFire: true, flash: 0.35, reload: ['rifle_reload_tactical', 'rifle_reload_empty'], mag: 20, groups: { Receiver: 'upper', Handguard: 'upper', Stock: 'lower', Grip: 'lower', Magazine: 'lower', Trigger: 'lower', Selector: 'lower' }, hide: ['Case'] },
  shotgun:  { label: "KNOCK 'EM DEAD — pump shotgun", auto: 0, flash: 0.55, reload: 'shells', mag: 5, groups: { Receiver: 'upper', Safety: 'upper', Stock: 'lower', Riser: 'lower', Forend: 'lower', Trigger: 'lower' }, hide: ['Shell'] },
  sniper:   { label: 'RAMPAGER — bolt sniper', auto: 0, flash: 0.7, reload: ['sniper_reload_tactical', 'sniper_reload_empty'], mag: 5, groups: { Shroud: 'upper', Receiver: 'lower', Stock: 'lower', Magazine: 'lower', Trigger: 'lower', Safety: 'lower' }, hide: ['Case'] },
  charge:   { label: 'PORTABLE ANTI-MATTER — charge rifle', auto: 0, flash: 0.6, purple: true, reload: ['charge_reload_tactical', 'charge_reload_empty'], mag: 3, fireAt: 30, groups: { Shroud: 'upper', Receiver: 'lower', Stock: 'lower', Trigger: 'lower', Safety: 'lower' }, hide: [] },
  pistol:   { label: 'SIDEARM.09 — pistol', auto: 0, flash: 0.15, reload: ['pistol_reload_tactical', 'pistol_reload_empty'], mag: 17, groups: { Slide: 'upper', Barrel: 'upper', Frame: 'lower', Trigger: 'lower', SlideStop: 'lower', MagRelease: 'lower', Magazine: 'lower' }, hide: ['Suppressor', 'BayoModule', 'Blade', 'Decal_Supp', 'Decal_Module'] },
  revolver: { label: 'BIG DADY — hand cannon', auto: 0, flash: 0.4, reload: 'revolver_reload', mag: 6, groups: { Barrel: 'upper', Module: 'upper', Frame: 'lower', Grip: 'lower', Trigger: 'lower', Hammer: 'lower' }, hide: ['Round', 'Case'] },
  // ---- second series (Blender build_<id>.py). base = first-series gun whose hand grip, Mixamo set and holster it shares.
  // anchor = this gun's grip point (Blender mm, x fwd z up) that lands on the base gun's grip point; lt = left wrist on the foregrip.
  // parts: GLB part object -> rig node suffix (driven procedurally in procFrame / fp.js)
  reissue:  { label: 'FIRST REISSUE — battle semi-rifle', base: 'rifle', anchor: [-22.5, -42], lt: [330, -150], muzzle: [657, -17], auto: 0, flash: 0.42, mag: 15,
    parts: { Bolt: 'bolt', Magazine: 'mag', Trigger: 'trigger', Selector: 'aux', Bipod: 'aux2' },
    groups: { Receiver: 'upper', Handguard: 'upper', Underbody: 'upper', Lower: 'lower', Grip: 'lower', Stock: 'lower', Magazine: 'lower', Trigger: 'lower', Selector: 'lower' }, hide: ['Case'] },
  defender: { label: 'HOME DEFENDER — pump shotgun', base: 'shotgun', anchor: [-228, -60], lt: [205, -58], muzzle: [516, 0], sight: [-125, 38], auto: 0, flash: 0.6, mag: 6, rk: 'shells', pump: 1,
    parts: { Forend: 'pump', Trigger: 'trigger', Safety: 'aux', Ejector: 'aux2', Shell: 'shell' },
    groups: { Receiver: 'upper', Barrel: 'upper', Stock: 'lower', Grip: 'lower', Trigger: 'lower', Safety: 'lower', Forend: 'lower', Sights: 'attach', Ejector: 'attach', Shell: 'attach' }, hide: ['Shell'] },
  trusted:  { label: 'ALL-TRUSTED — grenade launcher', base: 'rifle', anchor: [0, -72], lt: [392, -108], muzzle: [560, 0], sight: [-20, 87], auto: 0, flash: 0.7, mag: 6, cls: 'launcher', magAx: [1, 0, 0], magW: 0.131, fcol: 0xffd080, gcol: 0xffa018,
    parts: { Mag: 'mag', Trigger: 'trigger', RecoilSlide: 'bolt' },
    groups: { Receiver: 'upper', Shroud: 'upper', Brake: 'upper', Sights: 'upper', Frame: 'lower', Stock: 'lower', Trigger: 'lower', Grip: 'lower', Mag: 'attach', Grenade: 'attach', RecoilSlide: 'attach', Glow: 'attach' }, hide: ['Grenade'] },
  peb:      { label: 'P.E.B — energy laser rifle', base: 'charge', anchor: [43, -58], lt: [330, -100], muzzle: [600, 0], sight: [206, 114], auto: 0, flash: 0.55, mag: 8, fireAt: 22, up: 'peb_up', fcol: 0x80f0ff, glowGlass: 1, energy: 1, beam: [0.022, 0.22],
    parts: { Coil: 'cylinder', Magazine: 'mag', Trigger: 'trigger', VentU: 'aux', VentL: 'aux2' },
    groups: { Body: 'upper', Prongs: 'upper', Coil: 'upper', Housing: 'lower', Grip: 'lower', Magazine: 'lower', Trigger: 'lower', Optic: 'attach', Hoses: 'attach', VentU: 'attach', VentL: 'attach', Glow: 'attach' }, hide: [] },
  response: { label: 'FIRST RESPONSE — energy pulse hand cannon', base: 'revolver', ltf: [-0.0141, 0.0232, -0.0059], pistolClass: 1, anchor: [-260, -53], muzzle: [0, -32], sight: [-235, 28], auto: 0, flash: 0.35, mag: 6, rk: 'cells', fcol: 0x60f0e0, energy: 1,
    parts: { Cylinder: 'cylinder', Trigger: 'trigger', Latch: 'aux' },
    groups: { Slide: 'upper', Barrel: 'upper', Cylinder: 'upper', Frame: 'lower', Trigger: 'lower', Latch: 'lower', Sights: 'attach', Cables: 'attach', Glow: 'attach' }, hide: [] },
  // ---- third series (build_hvr / build_vpr / build_amr)
  hvr: { label: 'HV-50 — THE HAMMER heavy revolver', base: 'revolver', ltf: [-0.0420, 0.2228, 0.0250], pistolClass: 1, anchor: [-472, -14], muzzle: [0, 0], sight: [-441.3, 73.6], auto: 0, flash: 0.5, mag: 6, rk: 'swing', rate: 0.55, mech: 'revolver', parts: { Cylinder: 'cylinder', Trigger: 'trigger', Hammer: 'aux' }, groups: { Barrel: 'upper', Shroud: 'upper', Frame: 'lower', Grip: 'lower', Trigger: 'lower', Hammer: 'lower', Cylinder: 'attach' }, hide: [] },
  vpr: { label: 'SIX-NINER — VIPER-9X FANG bullpup carbine', base: 'rifle', anchor: [-410, -78], lt: [-262, -112], muzzle: [0, 0], sight: [-421.1, 90.2], auto: 0.075, flash: 0.3, mag: 32, rate: 0.075, mech: 'bolt', boltT: 0.03, parts: { Magazine: 'mag', Trigger: 'trigger', Bolt: 'bolt' }, groups: { Barrel: 'upper', Handguard: 'upper', Foregrip: 'upper', Mount: 'upper', Tube: 'upper', Receiver: 'lower', Grip: 'lower', Stock: 'lower', Magazine: 'lower', Trigger: 'lower', Optic: 'attach', Bolt: 'attach', Carabiner: 'attach' }, hide: [] },
  amr: { label: 'SAGE — GHOST anti-materiel rifle', base: 'rifle', ltf: [0.0016, -0.0013, 0.0261], anchor: [-1141, -100], lt: [-600, -40], muzzle: [0, 0], sight: [-1127.6, 146.7], auto: 0, flash: 0.8, mag: 5, parts: { Magazine: 'mag', Trigger: 'trigger', Bolt: 'bolt', Monopod: 'aux' }, groups: { Barrel: 'upper', Handguard: 'upper', Scope: 'upper', Receiver: 'lower', Lower: 'lower', Stock: 'lower', Grip: 'lower', Trigger: 'lower', Magazine: 'attach', Bolt: 'attach', Monopod: 'attach' }, hide: [] },
  // rest of series 3 (generic mechanics via cfg.mech: slide | revolver | pump | bolt | boltaction | none)
  cba: { label: 'CHEAP BUT ACCEPTABLE — service pistol', base: 'pistol', ltf: [0.0002, 0.1704, -0.0286], pistolClass: 1, anchor: [-158, -44], muzzle: [1, 0], sight: [-178, 15], auto: 0, flash: 0.15, mag: 15, rate: 0.15, mech: 'slide', parts: { Slide: 'slide', Trigger: 'trigger', Mag: 'mag', Lever: 'aux', MagRelease: 'aux2' }, groups: { Slide: 'upper', Barrel: 'upper', Frame: 'lower', Block: 'attach', Trigger: 'lower', Lever: 'lower', MagRelease: 'lower', Mag: 'lower' }, hide: [] },
  ae9: { label: 'AETHER-9 — sci-fi pistol', base: 'pistol', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, anchor: [-205, -40], muzzle: [0, 0], sight: [-178.2, 67.8], auto: 0, flash: 0.2, mag: 14, fcol: 0x60e0ff, energy: 1, rate: 0.2, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Loops: 'upper', Receiver: 'upper', Optic: 'upper', Plate: 'upper', Shroud: 'upper', Slide: 'upper', Rail: 'lower', Frame: 'lower', Grip: 'lower' }, hide: [] },
  utr: { label: 'CLINTWOOD — Foundry Utilitarian heavy revolver', base: 'revolver', ltf: [-0.0333, 0.2344, 0.0226], pistolClass: 1, anchor: [-428, -53], muzzle: [0, 0], sight: [-413, 58], auto: 0, flash: 0.45, mag: 6, rk: 'swing', rate: 0.55, mech: 'revolver', parts: { Cylinder: 'cylinder', Hammer: 'aux', Trigger: 'trigger' }, groups: { Housing: 'upper', Rail: 'upper', Window: 'upper', Tube: 'upper', Frame: 'lower', Grip: 'lower', Guard: 'lower' }, hide: [] },
  hxr: { label: 'BIG BANG — Model Z-Util long-barrel revolver', base: 'revolver', ltf: [-0.0536, 0.2116, 0.025], pistolClass: 1, anchor: [-390, -57], muzzle: [0, 0], sight: [-353, 54], auto: 0, flash: 0.4, mag: 6, rk: 'swing', rate: 0.5, mech: 'revolver', parts: { Cylinder: 'cylinder', Hammer: 'aux', Trigger: 'trigger', Latch: 'aux2' }, groups: { Housing: 'upper', Rail: 'upper', Shroud: 'upper', Frame: 'lower', Grip: 'lower', Guard: 'lower' }, hide: [] },
  cmp: { label: 'BUSTER — compact pump shotgun', base: 'shotgun', anchor: [-134, -100], lt: [225, -90], muzzle: [429, 0], sight: [-128, 42.6], auto: 0, flash: 0.55, mag: 5, rk: 'shells', rate: 0.8, mech: 'pump', pumpT: 0.075, parts: { Pump: 'pump', Trigger: 'trigger' }, groups: { Barrel: 'upper', Receiver: 'upper', Stock: 'lower', Grip: 'lower', Trigger: 'lower', Pump: 'lower', Sights: 'attach', Bolt: 'attach' }, hide: [] },
  bps: { label: 'NEW AGE — Blue Steel pump shotgun', base: 'shotgun', gcol: 0x20e8dc, ltf: [-0.009, -0.004, -0.0045], anchor: [-787, -92], lt: [-290, -132], muzzle: [1, 0], sight: [-652, 61.5], auto: 0, flash: 0.6, mag: 6, rk: 'shells', rate: 0.85, mech: 'pump', parts: { Pump: 'pump', Trigger: 'trigger' }, groups: { Shroud: 'upper', Rail: 'upper', Barrel: 'upper', Cover: 'upper', Tube: 'upper', Pump: 'lower', Lower: 'lower', Grip: 'lower', Trigger: 'lower', Receiver: 'attach', Optic: 'attach', OpticGlass: 'attach' }, hide: [] },
  c6: { label: 'HOME RUNNER — Service Model C-6 suppressed carbine', base: 'rifle', gcol: 0xffa030, ltf: [0.0225, 0.007, 0.0206], anchor: [-655, -72], lt: [-400, -96], muzzle: [0, 0], sight: [-700, 95.3], auto: 0.09, flash: 0.12, mag: 30, rate: 0.09, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Suppressor: 'upper', Barrel: 'upper', Hand: 'upper', Truss: 'upper', SideRail: 'upper', Guard: 'upper', Cowl: 'lower', Frame: 'lower', Foregrip: 'lower', Mag: 'lower', Trigger: 'lower', Receiver: 'attach', Stock: 'attach', Scope: 'attach' }, hide: [] },
  cga: { label: 'HARDLINER — Model-CGA Util marksman rifle', base: 'rifle', ltf: [0.0225, 0.007, 0.0206], anchor: [-911, -85], lt: [-577, -125], muzzle: [0, 0], sight: [-839, 116], auto: 0, flash: 0.45, mag: 10, rate: 0.28, mech: 'bolt', parts: { Mag: 'mag', Trigger: 'trigger', Bolt: 'bolt', Bipod: 'aux' }, groups: { Barrel: 'upper', Handguard: 'upper', Receiver: 'upper', Rail: 'upper', Lower: 'lower', Stock: 'lower', Grip: 'lower', Foregrip: 'lower', Optic: 'attach', OpticGlass: 'attach' }, hide: [] },
  cgs: { label: 'KINGSMAN — Service Model D-S sniper', base: 'rifle', ltf: [0.0225, 0.007, 0.0206], anchor: [-911, -85], lt: [-670, -125], muzzle: [0, 0], sight: [-931.5, 95.7], auto: 0, flash: 0.7, mag: 5, rate: 1.2, mech: 'boltaction', parts: { Mag: 'mag', Trigger: 'trigger', Bolt: 'bolt', Bipod: 'aux' }, groups: { Barrel: 'upper', Handguard: 'upper', Receiver: 'upper', Rail: 'upper', Lower: 'lower', Stock: 'lower', Grip: 'lower', Foregrip: 'lower', Optic: 'attach', Laser: 'attach' }, hide: [] },
  odr: { label: 'FIRST GRADE — olive marksman carbine', base: 'rifle', ltf: [0.0225, 0.007, 0.0206], anchor: [-798, -92], lt: [-440, -86], muzzle: [0, 0], sight: [-818, 109.3], auto: 0.1, flash: 0.35, mag: 30, rate: 0.1, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Barrel: 'upper', Tubes: 'upper', Cover: 'upper', Light: 'upper', Guard: 'lower', Strap: 'lower', Lower: 'lower', Mag: 'lower', Trigger: 'lower', Receiver: 'attach', Grip: 'attach', Stock: 'attach', Optic: 'attach', OpticGlass: 'attach', Glow: 'attach' }, hide: [] },
  src: { label: 'STANDARD USE — SR-C-19842 Omni Corp carbine', base: 'rifle', ltf: [0.0225, 0.007, 0.0206], anchor: [-556, -80], lt: [-265, -84], muzzle: [0, 0], sight: [-552, 97.3], auto: 0.11, flash: 0.35, mag: 25, rate: 0.11, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Barrel: 'upper', Guard: 'upper', Rail: 'upper', Chassis: 'upper', GlassWindow: 'upper', Cradle: 'lower', Foregrip: 'lower', Mag: 'lower', Lower: 'lower', Trigger: 'lower', Receiver: 'attach', Grip: 'attach', Stock: 'attach', Optic: 'attach', OpticGlass: 'attach' }, hide: [] },
  omn: { label: 'SHARPSHOOTER — Omnis Foundry 07 compact SMG', base: 'rifle', anchor: [-298, -80], lt: [-134, -96], muzzle: [1, 0], sight: [-321, 64.5], auto: 0.065, flash: 0.25, mag: 32, rate: 0.065, mech: 'bolt', boltT: 0.022, parts: { Magazine: 'mag', Trigger: 'trigger', Bolt: 'bolt' }, groups: { Barrel: 'upper', FrontSight: 'upper', Shroud: 'upper', Rail: 'upper', Receiver: 'upper', Grip: 'lower', Magazine: 'lower', Foregrip: 'lower', Stock: 'lower', Trigger: 'lower', Optic: 'attach', Bolt: 'attach', Spring: 'attach' }, hide: [] },
  cgu: { label: 'BATTERIZER — MODEL C-GUTIL burst laser rifle', base: 'rifle', anchor: [-435, -43], lt: [-150, -45], muzzle: [0, 0], sight: [-227.6, 88.8], auto: 0, burst: [3, 0.075], flash: 0.25, mag: 36, fcol: 0x70e8ff, energy: 1, beam: [0.012, 0.07], rate: 0.42, mech: 'none', parts: { Magazine: 'mag', Trigger: 'trigger', Charger: 'bolt' }, groups: { Barrel: 'upper', Rail: 'upper', Body: 'upper', Coil: 'upper', Receiver: 'lower', Arm: 'lower', Grip: 'lower', Trigger: 'lower', Stock: 'lower', Magazine: 'attach', Charger: 'attach' }, hide: [] },
  cdb: { label: 'NRG R1-FLE — cable-fed energy rifle', base: 'rifle', ltf: [0.0225, 0.007, 0.0206], anchor: [-590, -112], lt: [-300, -142], muzzle: [3, -57], sight: [-606, 76.2], auto: 0, flash: 0.5, mag: 8, fcol: 0x90ff60, energy: 1, rate: 0.35, mech: 'none', parts: { Pack: 'mag', Trigger: 'trigger' }, groups: { Shell: 'upper', Tube: 'upper', Shaft: 'upper', Rail: 'upper', Panels: 'lower', Grip: 'lower', Pack: 'lower', Trigger: 'lower', Cover: 'attach', Hoses: 'attach', Stock: 'attach' }, hide: [] },
  fam: { label: 'V1KT0R — FUSION-ACCEL MARK V twin-coil accelerator', base: 'charge', anchor: [-507, -68], lt: [-260, -95], muzzle: [0, 0], sight: [-366, 75.6], auto: 0, flash: 0.55, mag: 12, fcol: 0xffa040, energy: 1, beam: [0.03, 0.3], rate: 0.45, mech: 'none', parts: { Magazine: 'mag', Trigger: 'trigger' }, groups: { Barrels: 'upper', Coils: 'upper', Sinks: 'upper', Shroud: 'upper', Receiver: 'lower', Housing: 'lower', Grip: 'lower', Magazine: 'lower', Trigger: 'lower', Optic: 'attach', Stock: 'attach', Charger: 'attach' }, hide: [] },
  lch: { label: 'Bonnie and Clyde — caged shoulder launcher', base: 'rifle', anchor: [-637, -230], lt: [-125, -170], muzzle: [0, 0], sight: [-577, 190], auto: 0, flash: 0.75, mag: 4, rk: 'shells', fcol: 0xffd080, rate: 0.9, mech: 'none', parts: { Fore: 'aux', Trigger: 'trigger' }, groups: { Tube: 'upper', Cage: 'upper', Case: 'upper', Chassis: 'lower', Stock: 'lower', Trigger: 'lower', Hood: 'attach', Scopes: 'attach', Fore: 'attach' }, hide: [] },
  harrow: { label: 'HARROW AR-9 — Vestral ceramic auto rifle', base: 'rifle', anchor: [33, 90], lt: [340, 62], muzzle: [666, 145], sight: [125.6, 205], auto: 0.088, flash: 0.35, mag: 30, rate: 0.088, mech: 'none', parts: { Magazine: 'mag', Trigger: 'trigger', Bolt: 'bolt' }, groups: { Receiver: 'upper', Handguard: 'upper', Sight: 'upper', Stock: 'lower', Grip: 'lower', Magazine: 'lower', Trigger: 'lower', Barrel: 'attach', Bolt: 'attach' }, hide: [] },
  // Uncommon Grade (Armor Wars Royale) - muzzle-origin frame, mm; bd = decals baked into the atlas (keep their paint colour)
  b11: { label: 'B-11 BIGBOSS II — auto rifle', base: 'rifle', bd: 1, anchor: [-627, -118], lt: [-330, -82], muzzle: [0, 0], sight: [-581, 113], auto: 0.09, flash: 0.35, mag: 32, rate: 0.09, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Frame: 'upper', Optic: 'upper', RecoilSlide: 'upper', Barrels: 'lower', Forend: 'lower', Trigger: 'lower', Stock: 'attach', Grip: 'attach', Mag: 'attach' }, hide: [] },
  ol2: { label: 'OUTLANDER 2 — truss-frame assault rifle', base: 'rifle', bd: 1, gcol: 0xff4a30, anchor: [-630, -122], lt: [-302, -69], muzzle: [0, 0], sight: [-602, 78], auto: 0.1, flash: 0.35, mag: 30, rate: 0.1, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Frame: 'upper', Shroud: 'upper', Optic: 'upper', OpticTint: 'upper', OpticDot: 'upper', GlowVents: 'upper', Under: 'lower', Lower: 'lower', Wings: 'lower', RecoilSlide: 'lower', Trigger: 'lower', Stock: 'attach', Grip: 'attach', Mag: 'attach' }, hide: [] },
  grd: { label: 'GRADUATION — bullpup pulse rifle', base: 'rifle', bd: 1, anchor: [-622, -95], lt: [-300, -78], muzzle: [0, 0], sight: [-558, 104], auto: 0, burst: [3, 0.07], flash: 0.3, mag: 36, rate: 0.36, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Frame: 'upper', Optic: 'upper', OpticTint: 'upper', OpticDot: 'upper', Barrels: 'lower', Forend: 'lower', RecoilSlide: 'lower', Trigger: 'lower', Stock: 'attach', Grip: 'attach', Mag: 'attach' }, hide: [] },
  clm: { label: 'CLAYMORE-4 — linear fusion rifle', base: 'rifle', bd: 1, gcol: 0xa4e820, anchor: [-769, -154], lt: [-405, -136], muzzle: [0, 0], sight: [-662, 109.7], auto: 0, burst: [3, 0.05], flash: 0.6, mag: 7, fcol: 0x8cff30, energy: 1, beam: [0.02, 0.25], rate: 1.0, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Forend: 'upper', Optic: 'upper', OpticTint: 'upper', OpticDot: 'upper', Frame: 'lower', Barrels: 'lower', GlowVents: 'lower', Trigger: 'lower', Stock: 'attach', Grip: 'attach', Mag: 'attach' }, hide: [] },
  lmu: { label: 'LEAD MULCHER — drum-fed machine gun', base: 'rifle', bd: 1, anchor: [-795, -131], lt: [-492, -126], muzzle: [0, 0], sight: [-661, 124], auto: 0.07, flash: 0.45, mag: 100, rate: 0.07, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Forend: 'upper', Optic: 'upper', Frame: 'lower', Barrels: 'lower', RecoilSlide: 'lower', Trigger: 'lower', Stock: 'attach', Grip: 'attach', Mag: 'attach' }, hide: [] },
  hts: { label: 'HOT SHOTS — quad-barrel pump shotgun', base: 'shotgun', bd: 1, anchor: [-565, -74], lt: [-313, -49], muzzle: [0, 0], sight: [-422.6, 69.8], auto: 0, flash: 0.75, mag: 4, rk: 'shells', rate: 0.85, mech: 'pump', parts: { Pump: 'pump', Trigger: 'trigger' }, groups: { Block: 'upper', Shroud: 'upper', Barrels: 'upper', Receiver: 'upper', Decals: 'upper', Stock: 'lower', Guard: 'lower' }, hide: [] },
  hpp: { label: 'HEAD POPPA — junk flanker pump shotgun', base: 'shotgun', bd: 1, anchor: [-727, -116], lt: [-229, -72], muzzle: [0, 0], sight: [-596.8, 56], auto: 0, flash: 0.8, mag: 6, rk: 'shells', rate: 0.9, mech: 'pump', parts: { Pump: 'pump', Trigger: 'trigger' }, groups: { Shroud: 'upper', Front: 'upper', Receiver: 'upper', Spikes: 'upper', Decals: 'upper', Stock: 'lower', Grip: 'lower', Tube: 'lower', Straps: 'lower' }, hide: [] },
  tkd: { label: '1000 DEGREES — suppressed heat sidearm', base: 'pistol', bd: 1, gcol: 0xff6a1a, ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, anchor: [-425, -58], muzzle: [0, 0], sight: [-322, 61], auto: 0, flash: 0.12, fcol: 0xff8a40, mag: 12, rate: 0.22, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Supp: 'upper', Slide: 'upper', PlasmaCore: 'upper', Frame: 'lower', Grip: 'lower', Mag: 'lower', Trigger: 'lower', Shroud: 'attach', Optic: 'attach', OpticGlass: 'attach', Module: 'attach', PlasmaGauge: 'attach' }, hide: [] },
  six: { label: '6IX PELLETZ — tactical pump shotgun', base: 'shotgun', bd: 1, anchor: [-778, -54], lt: [-411, -72], muzzle: [0, 0], sight: [-573, 73.6], auto: 0, flash: 0.75, mag: 6, rk: 'shells', rate: 0.85, mech: 'pump', parts: { Pump: 'pump', Trigger: 'trigger' }, groups: { Brake: 'upper', Barrel: 'upper', Shield: 'upper', Rails: 'upper', Sleeve: 'upper', Receiver: 'upper', Pod: 'lower', Tube: 'lower', Lower: 'lower', Grip: 'lower', Stock: 'lower', Butt: 'lower', Trigger: 'lower', Rail: 'attach', Optic: 'attach', OpticGlass: 'attach', Pump: 'attach' }, hide: [] },
  aru: { label: 'A.R.U — assault rifle unit', base: 'rifle', bd: 1, gcol: 0x40ff60, anchor: [-600, -110], lt: [-276, -70], muzzle: [0, 0], sight: [-559, 108.4], auto: 0.085, flash: 0.35, mag: 30, rate: 0.085, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Frame: 'upper', Cover: 'upper', Optic: 'upper', OpticTint: 'upper', OpticDot: 'upper', GlowVents: 'upper', Glow2Fx: 'upper', Barrels: 'lower', Forend: 'lower', RecoilSlide: 'lower', Trigger: 'lower', Grip: 'attach', Stock: 'attach', Mag: 'attach' }, hide: [] },
  c45: { label: 'CANNON-45 — six-shot grenade launcher', base: 'rifle', bd: 1, anchor: [-614, -67], lt: [-250, -114], muzzle: [0, 0], sight: [-620.8, 84.9], auto: 0, flash: 0.9, fcol: 0xffa040, mag: 6, rate: 0.7, mech: 'none', magAx: [1, 0, 0], magW: 0.165, parts: { Drum: 'mag', Trigger: 'trigger' }, groups: { Barrel: 'upper', Receiver: 'upper', Optic: 'upper', Decals: 'upper', Frame: 'lower', Fore: 'lower', Grip: 'lower', Stock: 'lower', Drum: 'attach', Trigger: 'attach' }, hide: [] },
  dby: { label: 'DAMNED BUSYA — energy SMG', base: 'rifle', bd: 1, gcol: 0x30e8d8, anchor: [-565, -109], lt: [-400, -128], muzzle: [0, 0], sight: [-453.2, 79.5], auto: 0.07, flash: 0.25, fcol: 0x40f0e0, energy: 1, mag: 40, rate: 0.07, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Tubes: 'upper', Coil: 'upper', Optic: 'upper', Decals: 'upper', Frame: 'lower' }, hide: [] },
  dnd: { label: 'DANDY MAN — suppressed DMR', base: 'rifle', bd: 1, gcol: 0x25dcbc, gcol2: 0x9a60ff, anchor: [-752, -143], lt: [-419, -83], muzzle: [0, 0], sight: [-747, 45.5], auto: 0, flash: 0.2, mag: 20, rate: 0.22, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Frame: 'upper', Optic: 'upper', RecoilSlide: 'upper', Barrels: 'lower', GlowVents: 'lower', Glow2Fx: 'lower', Trigger: 'lower', Stock: 'attach', Grip: 'attach', Mag: 'attach' }, hide: [] },
  ddn: { label: 'DIRTY DAN — twin-bore hand cannon', base: 'pistol', bd: 1, ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, anchor: [-327, -46], muzzle: [0, 0], sight: [-262, 24.4], auto: 0, flash: 0.4, mag: 6, rate: 0.45, mech: 'none', parts: { Cylinder: 'cylinder', Trigger: 'trigger', Hammer: 'aux' }, groups: { Front: 'upper', Housing: 'upper', Shell: 'upper', Frame: 'lower', Guard: 'lower', Cylinder: 'lower', Trigger: 'lower', Hammer: 'lower', Bottom: 'lower', Cover: 'attach', Band: 'attach', Grip: 'attach' }, hide: [] },
  bfb: { label: 'BABY FIRST BLASTER — compact pump shotgun', base: 'shotgun', bd: 1, anchor: [-614, -50], lt: [-181, -72], muzzle: [0, 0], sight: [-573, 38], auto: 0, flash: 0.75, mag: 6, rk: 'shells', rate: 0.85, mech: 'pump', parts: { Pump: 'pump', Trigger: 'trigger' }, groups: { Shield: 'upper', Barrel: 'upper', Cover: 'upper', Strap: 'upper', Receiver: 'lower', Grip: 'lower', Stock: 'lower', Butt: 'lower', Trigger: 'lower', Pump: 'attach', Tube: 'attach' }, hide: [] },
  dgs: { label: "DADDY'S GIRLS — mag-fed auto shotgun", base: 'rifle', bd: 1, anchor: [-555, -121], lt: [-240, -100], muzzle: [0, 0], sight: [-505, 75], auto: 0.24, flash: 0.7, mag: 10, rate: 0.24, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Frame: 'upper', Optic: 'upper', Glow2Fx: 'upper', Barrels: 'lower', Forend: 'lower', RecoilSlide: 'lower', Trigger: 'lower', Stock: 'attach', Grip: 'attach', Mag: 'attach' }, hide: [] },
  dio: { label: 'DAIO — rail SMG', base: 'rifle', bd: 1, gcol: 0x4ad8e8, anchor: [-408, -109], lt: [-276, -117], muzzle: [0, 0], sight: [-353, 41], auto: 0.075, flash: 0.3, fcol: 0x80e8ff, mag: 32, rate: 0.075, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Frame: 'upper', Optic: 'upper', OpticTint: 'upper', OpticDot: 'upper', GlowVents: 'upper', Glow2Fx: 'upper', Barrels: 'lower', RecoilSlide: 'lower', Trigger: 'lower', Grip: 'lower', Stock: 'attach', Cells: 'attach', Mag: 'attach' }, hide: [] },
  fen: { label: 'FULL ENERGIZER — cell-fed energy carbine', base: 'rifle', bd: 1, gcol: 0x7dff8a, energy: 1, anchor: [-501, -109], lt: [-190, -84], muzzle: [0, 0], sight: [-331.5, 91], auto: 0.09, flash: 0.3, fcol: 0x90ffb0, mag: 40, rate: 0.09, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Forend: 'upper', Optic: 'upper', OpticTint: 'upper', OpticDot: 'upper', Frame: 'lower', Barrels: 'lower', Trigger: 'lower', Stock: 'attach', Grip: 'attach', Mag: 'attach' }, hide: [] },
  gig: { label: 'GIGANTO — bullpup coil rifle', base: 'rifle', bd: 1, gcol: 0x50e890, anchor: [-693, -103], lt: [-394, -83], muzzle: [0, 0], sight: [-754.4, 113.5], auto: 0, flash: 0.45, mag: 12, rate: 0.35, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Brake: 'upper', Cover: 'upper', Coil: 'upper', Optic: 'upper', Decals: 'upper', Lower: 'lower', Rear: 'lower', Grip: 'lower', Butt: 'lower', Cables: 'lower' }, hide: [] },
  hak: { label: 'HAKAI — bullpup rifle', base: 'rifle', bd: 1, gcol: 0xffc040, gcol2: 0x30e0c8, anchor: [-531, -97], lt: [-260, -50], muzzle: [0, 0], sight: [-486, 90], auto: 0.09, flash: 0.35, mag: 30, rate: 0.09, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Frame: 'upper', Optic: 'upper', OpticTint: 'upper', OpticDot: 'upper', GlowVents: 'upper', Glow2Fx: 'upper', Barrels: 'lower', Forend: 'lower', Trigger: 'lower', Grip: 'lower', Stock: 'attach', Mag: 'attach' }, hide: [] },
  irb: { label: 'IRON BLOWER — bolt-action sniper', base: 'rifle', bd: 1, anchor: [-954, -21], lt: [-684, -72], muzzle: [0, 0], sight: [-940, 86], auto: 0, flash: 0.6, mag: 5, rate: 1.1, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger', Bolt: 'bolt' }, groups: { Brake: 'upper', Hand: 'upper', Barrel: 'upper', Rail: 'upper', Scope: 'upper', Frame: 'lower', Fore: 'lower', Receiver: 'lower', Lever: 'lower', Trigger: 'lower', Stock: 'attach', Bolt: 'attach', Mag: 'attach' }, hide: [] },
  ked: { label: 'KNOCK EM DEAD — shrouded pump shotgun', base: 'shotgun', bd: 1, anchor: [-692, -76], lt: [-268, -76], muzzle: [0, 0], sight: [-596.0, 89.6], auto: 0, flash: 0.8, mag: 6, rk: 'shells', rate: 0.9, mech: 'pump', parts: { Pump: 'pump', Trigger: 'trigger' }, groups: { Shroud: 'upper', Receiver: 'upper', Optic: 'upper', Decals: 'upper', Stock: 'lower', MagTube: 'lower', Cable: 'lower' }, hide: [] },
  mag: { label: 'MAGGY THE MAGSTA — heavy carbine', base: 'rifle', bd: 1, gcol: 0x40ff70, anchor: [-579, -53], lt: [-247, -77], muzzle: [3, 0], sight: [-453, 91], auto: 0.11, flash: 0.45, mag: 24, rate: 0.11, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Brake: 'upper', Shroud: 'upper', Receiver: 'upper', Stock: 'upper', Fore: 'lower', House: 'lower', Frame: 'lower', Grip: 'lower', Trigger: 'lower', PlasmaLeds: 'lower', Rail: 'attach', Optic: 'attach', OpticGlass: 'attach', Mag: 'attach' }, hide: [] },
  nby: { label: 'NASTY BUNCH — suppressed marksman rifle', base: 'rifle', bd: 1, gcol: 0xa0ff40, anchor: [-919, -62], lt: [-520, -34], muzzle: [0, 0], sight: [-936, 70], auto: 0, flash: 0.2, mag: 10, rate: 0.3, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Supp: 'upper', Barrel: 'upper', Cap: 'upper', Hand: 'upper', Receiver: 'upper', Boxes: 'lower', Strap: 'lower', Grip: 'lower', Stock: 'lower', Butt: 'lower', Trigger: 'lower', Hoses: 'lower', Hood: 'attach', Scope: 'attach', Term: 'attach', Mag: 'attach', PlasmaGlow: 'attach' }, hide: [] },
  ots: { label: 'OLD TIMEY SHOOTA — suppressed bullpup rifle', base: 'rifle', bd: 1, gcol: 0x50ff80, anchor: [-685, -28], lt: [-397, -31], muzzle: [0, 0], sight: [-675, 73], auto: 0, flash: 0.2, mag: 20, rate: 0.22, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Supp: 'upper', Barrel: 'upper', Cover: 'upper', Optic: 'upper', Action: 'upper', Fore: 'lower', Receiver: 'lower', Stock: 'lower', Grip: 'lower', Trigger: 'lower', Mag: 'attach' }, hide: [] },
  ped: { label: 'PERFECT EDGE — suppressed bayonet pistol', base: 'pistol', bd: 1, ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, anchor: [-262, -30], muzzle: [0, 0], sight: [-226, 27.6], auto: 0, flash: 0.1, mag: 15, rate: 0.2, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Supp: 'upper', Slide: 'upper', Wire: 'upper', Frame: 'lower', Grip: 'lower', Mag: 'lower', Trigger: 'lower', Light: 'attach', Blade: 'attach', Optic: 'attach', OpticGlass: 'attach' }, hide: [] },
  ryu: { label: 'RYUJIN — single-shot launcher', base: 'rifle', bd: 1, gcol: 0x60ff80, anchor: [-510, -66], lt: [-225, -126], muzzle: [0, 0], sight: [-229, 122.0], auto: 0, flash: 1.1, mag: 1, rate: 1.2, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Housing: 'upper', Tube: 'upper', Spine: 'upper', Sight: 'upper', Decals: 'upper', Fore: 'lower', Grip: 'lower', Cap: 'lower' }, hide: [] },
  smx: { label: 'SUPER-MAX — energy bullpup', base: 'rifle', bd: 1, energy: 1, fcol: 0x60ff70, gcol: 0x40ff60, gcol2: 0x90ffa0, anchor: [-440, -112], lt: [-204, -79], muzzle: [0, 0], sight: [-444, 108], auto: 0.1, flash: 0.4, mag: 45, rate: 0.1, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Frame: 'upper', Deck: 'upper', Optic: 'upper', GlowVents: 'upper', Glow2Fx: 'upper', GlowMag: 'upper', Barrels: 'lower', RecoilSlide: 'lower', Trigger: 'lower', Grip: 'attach', Stock: 'attach', Mag: 'attach' }, hide: [] },
  bal: { label: 'THE BALBOA — shrouded heavy revolver', base: 'pistol', bd: 1, ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, anchor: [-296, -40], muzzle: [0, 0], sight: [-243, 30.3], auto: 0, flash: 0.45, mag: 6, rate: 0.42, mech: 'none', parts: { Cylinder: 'cylinder', Trigger: 'trigger', Hammer: 'aux' }, groups: { Shroud: 'upper', Front: 'upper', Rail: 'upper', Receiver: 'upper', Lower: 'lower', Guard: 'lower', Cylinder: 'lower', Grip: 'lower', Trigger: 'lower', Hammer: 'lower', SideRail: 'attach', Light: 'attach', Lens: 'attach' }, hide: [] },
  hmb: { label: 'THE HAMBURGER — low-bore armoured revolver', base: 'pistol', bd: 1, gcol: 0x50ff60, ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, anchor: [-290, -10], muzzle: [0, 0], sight: [-234.9, 63.7], auto: 0, flash: 0.5, mag: 6, rate: 0.45, mech: 'none', parts: { Cylinder: 'cylinder', Trigger: 'trigger', Hammer: 'aux' }, groups: { Shroud: 'upper', Armor: 'upper', Body: 'upper', Barrel: 'upper', Frame: 'lower', Cylinder: 'lower', Grip: 'lower', Trigger: 'lower', Hammer: 'lower', Fold: 'attach', Cage: 'attach', Sight: 'attach' }, hide: [] },
  tim: { label: 'TIME IMPERFECT — compact SMG', base: 'rifle', bd: 1, gcol: 0x50ffe8, anchor: [-393, -28], lt: [-248, -118], muzzle: [0, 0], sight: [-340, 73], auto: 0.075, flash: 0.35, mag: 32, rate: 0.075, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, carry: { GlassTubesMag: 'Mag', PlasmaMag: 'Mag' }, groups: { Supp: 'upper', Shroud: 'upper', PlasmaCells: 'upper', Receiver: 'upper', Stock: 'lower', Grip: 'lower', Guard: 'lower', Trigger: 'lower', Fore: 'attach', Optic: 'attach', OpticGlass: 'attach', Mag: 'attach', GlassTubesMag: 'attach', PlasmaMag: 'attach' }, hide: [] },
  trw: { label: 'TRAINING WHEELS — bullpup marksman', base: 'rifle', bd: 1, gcol: 0x50ffd0, anchor: [-692, -27], lt: [-400, -62], muzzle: [0, 0], sight: [-638.5, 108.8], auto: 0, flash: 0.7, mag: 10, rate: 0.32, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Barrel: 'upper', Cover: 'upper', Frame: 'upper', Rear: 'upper', Rail: 'upper', Optic: 'upper', Cables: 'upper', Decals: 'upper', Lower: 'lower', Grip: 'lower', Guard: 'lower', Brace: 'lower', Butt: 'lower' }, hide: [] },
  ttt: { label: 'TUNG TUNG TUNG SAHUR — compact carbine', base: 'rifle', bd: 1, gcol: 0x50ff50, anchor: [-479, -42], lt: [-335, -80], muzzle: [0, 0], sight: [-466.8, 108.0], auto: 0.09, flash: 0.45, mag: 30, rate: 0.09, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Brake: 'upper', Guard: 'upper', Shroud: 'upper', Cover: 'upper', Optic: 'upper', Block: 'upper', Decals: 'upper', Lower: 'lower', Stock: 'lower', Brace: 'lower', Fore: 'lower', Grip: 'lower', Cables: 'lower' }, hide: [] },
  wmc: { label: 'WAR MACHINE — bullpup carbine', base: 'rifle', bd: 1, gcol: 0x60ff70, anchor: [-565, -40], lt: [-382, -90], muzzle: [0, 0], sight: [-547.2, 118.2], auto: 0.08, flash: 0.5, mag: 30, rate: 0.08, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Supp: 'upper', Body: 'upper', Tube: 'upper', Shroud: 'upper', Optic: 'upper', Decals: 'upper', Hand: 'lower', Fore: 'lower', Lower: 'lower', Grip: 'lower', Guard: 'lower', Stock: 'lower', Butt: 'lower', Mag: 'attach', Trigger: 'attach' }, hide: [] },
  wkb: { label: 'WICKED BUSTER — over-under hand cannon', base: 'pistol', bd: 1, gcol: 0x2a6bff, ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, anchor: [-382, -58], muzzle: [1, 0], sight: [-276, 53.5], auto: 0, flash: 0.55, mag: 8, rate: 0.4, mech: 'none', parts: { Cylinder: 'cylinder', Trigger: 'trigger' }, carry: { PlasmaCells: 'Cylinder' }, groups: { Nose: 'upper', Slide: 'upper', Box: 'upper', Arm: 'upper', Optic: 'upper', Mid: 'lower', Frame: 'lower', Launcher: 'lower', Pump: 'lower', Foregrip: 'lower', Cylinder: 'attach', PlasmaCells: 'attach', Grip: 'attach', Trigger: 'attach', OpticGlass: 'attach', Glow: 'attach' }, hide: [] },
  wkl: { label: 'WICKED LAUNCHER — recoilless shoulder launcher', base: 'rifle', bd: 1, gcol: 0x40ff60, magpt: [-110, 70], anchor: [-371, -148], lt: [-255, -133], muzzle: [0, 0], sight: [-552.8, 144.0], auto: 0, flash: 1.0, fcol: 0xffa040, mag: 1, rate: 1.2, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Cage: 'upper', Collar: 'upper', Hood: 'upper', Rail: 'upper', Optic: 'upper', Decals: 'upper', Core: 'lower', Cables: 'lower', Belly: 'lower', Rear: 'lower', Venturi: 'lower', Lower: 'lower', Grip: 'lower', Bipod: 'lower', Trigger: 'attach', Glow: 'attach' }, hide: [] },
  wdc: { label: 'WOODCOCKA — battle rifle', base: 'rifle', bd: 1, gcol: 0x60ff70, anchor: [-711, -43], lt: [-340, -76], muzzle: [0, 0], sight: [-590, 83], auto: 0.1, flash: 0.55, mag: 20, rate: 0.1, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger', Knob: 'aux' }, groups: { Brake: 'upper', Guard: 'upper', Front: 'upper', Receiver: 'upper', Rear: 'upper', Knob: 'upper', Sub: 'lower', Frame: 'lower', Grip: 'lower', Stock: 'lower', Pad: 'lower', Trigger: 'lower', Rail: 'attach', Optic: 'attach', OpticGlass: 'attach', Mag: 'attach' }, hide: [] },
  ykz: { label: 'YOKUZUNA — anti-materiel rifle', base: 'rifle', bd: 1, gcol: 0x40ff60, anchor: [-1002, -92], lt: [-516, -33], muzzle: [0, 0], sight: [-1010.7, 68.4], auto: 0, flash: 0.9, mag: 5, rate: 0.9, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger', Bolt: 'aux' }, groups: { Barrel: 'upper', Loops: 'upper', Shroud: 'upper', Receiver: 'upper', Rail: 'upper', Scope: 'upper', Decals: 'upper', Plate: 'lower', Rod: 'lower', Tube: 'lower', Bipod: 'lower', Lower: 'lower', Guard: 'lower', Grip: 'lower', Stock: 'lower', Butt: 'lower', Mag: 'attach', Trigger: 'attach', Bolt: 'attach', Glow: 'attach' }, hide: [] },
  dsh: { label: 'DA SHOOTUR — scrap-built assault rifle', base: 'rifle', bd: 1, gcol: 0x60ff70, anchor: [-685, -86], lt: [-522, -92], muzzle: [0, 0], sight: [-697.7, 97.9], auto: 0.085, flash: 0.5, mag: 30, rate: 0.085, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Supp: 'upper', Collar: 'upper', Receiver: 'upper', Upper: 'upper', Pipes: 'upper', Scope: 'upper', Decals: 'upper', RearBlock: 'lower', Stock: 'lower', Well: 'lower', Grip: 'lower', Brace: 'lower', Mag: 'attach', Trigger: 'attach' }, hide: [] },
  anr: { label: "ANARCHIST — void scatter emitter", base: 'rifle', bd: 1, rare: 1, cls: 'fusion', gcol: 0x40e0ff, rcol: 0x40f0e8, anchor: [-767.5, -112], lt: [-335, -92], muzzle: [0, 0], sight: [-687, 117.2], auto: 0, flash: 0.5, mag: 6, rate: 0.5, mech: 'none', parts: { Magazine: 'mag', Trigger: 'trigger' }, groups: { Barrel: 'upper', Body: 'upper', Shell: 'upper', Rear: 'upper', GlowCyan: 'upper', Foregrip: 'lower', Wing: 'lower', Well: 'lower', Trigger: 'lower', Optic: 'lower', OpticGlass: 'lower', Stock: 'attach', Frame: 'attach', Grip: 'attach', Magazine: 'attach' }, hide: [] },
  atm: { label: "ATOMIC AGE — orb-core pulse rifle", base: 'rifle', bd: 1, rare: 1, cls: 'pulse', gcol: 0x40e0ff, rcol: 0x40f0e8, anchor: [-706, -131], lt: [-300, -80], muzzle: [0, 0], sight: [-473, 122.1], auto: 0, flash: 0.35, mag: 24, rate: 0.32, mech: 'none', parts: { Magazine: 'mag', Trigger: 'trigger' }, groups: { Barrel: 'upper', Hub: 'upper', Rods: 'upper', Shell: 'upper', GlowCyan: 'upper', Optic: 'upper', OpticGlass: 'upper', Receiver: 'lower', Plumbing: 'lower', PlasmaPipes: 'lower', PlasmaOrbs: 'lower', Truss: 'lower', Trigger: 'lower', Magazine: 'lower', Stock: 'attach', Can: 'attach', Butt: 'attach', Grip: 'attach' }, hide: [] },
  bby: { label: "BABY BOUNCER — compact grenade launcher", base: 'rifle', bd: 1, rare: 1, cls: 'launcher', gcol: 0x40e0ff, gcol2: 0x2f86ff, rcol: 0x40f0e8, anchor: [-597, -153], lt: [-175, -127], muzzle: [0, 0], sight: [-446, 114.3], auto: 0, flash: 0.9, mag: 6, rate: 0.9, mech: 'none', magAx: [1, 0, 0], magW: 0.1, carry: { OpticGlassDrum: 'Magazine' }, parts: { Magazine: 'mag', Trigger: 'trigger' }, groups: { Barrel: 'upper', Ridge: 'upper', Optic: 'upper', OpticGlass: 'upper', OpticGlassDrum: 'upper', GlowCyan: 'upper', GlowBlue: 'upper', Module: 'lower', Console: 'lower', Magazine: 'lower', Frame: 'lower', Trigger: 'lower', Stock: 'attach', Top: 'attach', Butt: 'attach' }, hide: [] },
  bdg: { label: "BULLDAWG — bullpup battle rifle", base: 'rifle', bd: 1, rare: 1, cls: 'battle', gcol: 0x40e0ff, rcol: 0x50f0ff, anchor: [-701, -152], lt: [-538, -112], muzzle: [6, 0], sight: [-567.6, 95], auto: 0, flash: 0.45, mag: 20, rate: 0.2, mech: 'none', magAx: [1, 0, 0], magW: 0.07, carry: { GlowDrum: 'Magazine' }, parts: { Magazine: 'mag', Trigger: 'trigger' }, groups: { Barrel: 'upper', Cables: 'upper', Housing: 'upper', Optic: 'upper', OpticGlass: 'upper', GlowCyan: 'upper', GlowDrum: 'upper', Magazine: 'lower', Body: 'lower', Foregrip: 'lower', Trigger: 'lower', Grip: 'attach', Stock: 'attach', Butt: 'attach' }, hide: [] },
  cob: { label: "COBALT ARMS — pump shotgun", base: 'shotgun', bd: 1, rare: 1, cls: 'pump', gcol: 0x40e0ff, rcol: 0x50f0ff, anchor: [-664, -138], lt: [-235, -64], muzzle: [0, 0], sight: [-527.4, 62.6], auto: 0, flash: 0.7, mag: 6, rate: 0.85, mech: 'pump', parts: { Pump: 'pump', Trigger: 'trigger' }, groups: { Barrel: 'upper', Shroud: 'upper', Optic: 'upper', OpticGlass: 'upper', Receiver: 'lower', GlowCyan: 'lower', Trigger: 'lower', Grip: 'lower', Tube: 'attach', Pump: 'attach', Stock: 'attach', Butt: 'attach' }, hide: [] },
  cyc: { label: "CYCLONE — heavy revolver", base: 'pistol', bd: 1, rare: 1, cls: 'hcannon', ltf: [-0.0004, 0.2350, -0.0800], pistolClass: 1, anchor: [-389.5, -87.2], muzzle: [-2, 0], sight: [-247.4, 57.7], rcol: 0xff4a30, auto: 0, flash: 0.45, mag: 6, rate: 0.45, mech: 'revolver', parts: { Cylinder: 'cylinder', Trigger: 'trigger', Hammer: 'aux' }, groups: { Shroud: 'upper', Cover: 'upper', Optic: 'upper', OpticGlass: 'upper', Frame: 'lower', Cylinder: 'lower', Trigger: 'lower', Hammer: 'lower', Guard: 'lower', Tube: 'attach', Gear: 'attach', Grip: 'attach' }, hide: [] },
  dog: { label: "DOGGYSHOT — coil SMG", base: 'rifle', bd: 1, rare: 1, cls: 'smg', gcol: 0x40e0ff, rcol: 0x7fe8ff, anchor: [-385, -109], lt: [-176.5, -68], muzzle: [0, 0], sight: [-335, 87.7], auto: 0.07, flash: 0.25, mag: 32, rate: 0.07, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Brake: 'upper', Shell: 'upper', Trim: 'upper', Core: 'upper', Optic: 'upper', PlasmaRing: 'upper', PlasmaRods: 'upper', OpticGlass: 'upper', Leg: 'lower', Frame: 'lower', Fore: 'lower', Trigger: 'lower', Stock: 'attach', Mag: 'attach' }, hide: [] },
  dom: { label: "DOMESTIC ASSAULTER — energy carbine", base: 'rifle', bd: 1, rare: 1, cls: 'carbine', gcol: 0x40e0ff, rcol: 0x7fe8ff, anchor: [-695.7, -149.4], lt: [-310.4, -65.5], muzzle: [0, 0], sight: [-690, 69.5], auto: 0.1, flash: 0.3, mag: 30, rate: 0.1, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Barrel: 'upper', Block: 'upper', Body: 'upper', Lamp: 'upper', Receiver: 'upper', Optic: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Fore: 'lower', Cells: 'lower', Frame: 'lower', Trigger: 'lower', GlassTubesCell: 'lower', Stock: 'attach', Mag: 'attach' }, hide: [] },
  fal: { label: "FALCON-56 — long-range sniper", base: 'rifle', bd: 1, rare: 1, cls: 'sniper', gcol: 0x40e0ff, rcol: 0x7fe8ff, anchor: [-1126.9, -134.1], lt: [-725.5, -62.9], muzzle: [0, 0], sight: [-1083, 100], auto: 0, flash: 0.75, mag: 5, rate: 1.1, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Brake: 'upper', Hand: 'upper', Side: 'upper', Scope: 'upper', GlowCyan: 'upper', OpticFrostHolo: 'upper', OpticGlass: 'upper', PlasmaPanel: 'upper', Receiver: 'lower', Fore: 'lower', Frame: 'lower', Trigger: 'lower', Tube: 'lower', Stock: 'attach', Mag: 'attach', Bipod: 'attach' }, hide: [] },
  fng: { label: "FINE N GORY — drum LMG", base: 'rifle', bd: 1, rare: 1, cls: 'lmg', gcol: 0x40e0ff, rcol: 0x7fe8ff, anchor: [-802.0, -130.0], lt: [-537.8, -47.8], muzzle: [0, 0], sight: [-840, 104], auto: 0.08, flash: 0.4, mag: 75, rk: 'rear', rate: 0.08, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Barrel: 'upper', Gas: 'upper', Shell: 'upper', Laser: 'upper', Rear: 'upper', Sight: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Core: 'lower', Action: 'lower', Lower: 'lower', Frame: 'lower', Trigger: 'lower', Stock: 'attach', Mag: 'attach', Bipod: 'attach' }, hide: [] },
  hgl: { label: "HE GON' LET IT CLANK — heavy revolver", base: 'pistol', bd: 1, rare: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x40e0ff, rcol: 0x58fff0, anchor: [-398.1, -94.6], muzzle: [0, 0], sight: [-293.2, 51.6], auto: 0, flash: 0.5, mag: 8, rate: 0.5, mech: 'revolver', chambers: 8, parts: { Cylinder: 'cylinder', Trigger: 'trigger' }, groups: { Barrel: 'upper', Shell: 'upper', Cables: 'upper', Optic: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Shroud: 'lower', Cylinder: 'lower', Mech: 'lower', Trigger: 'lower', Frame: 'attach', Guard: 'attach', Grip: 'attach' }, hide: [] },
  hns: { label: "HARD N STIFF — energy pump shotgun", base: 'shotgun', bd: 1, rare: 1, cls: 'pump', gcol: 0x40e0ff, rcol: 0x50f4f0, anchor: [-894.4, -139.5], lt: [-494.1, -118.9], muzzle: [0, 0], sight: [-669.2, 79.5], auto: 0, flash: 0.7, mag: 6, rate: 0.85, mech: 'pump', parts: { Pump: 'pump', Trigger: 'trigger' }, groups: { Barrel: 'upper', Shroud: 'upper', Rails: 'upper', Emitter: 'upper', Cowl: 'upper', Sight: 'upper', GlowCyan: 'upper', OpticFrostHolo: 'upper', Light: 'lower', Pump: 'lower', Receiver: 'lower', Lower: 'lower', Trigger: 'lower', Grip: 'attach', Stock: 'attach' }, hide: [] },
  hyl: { label: "HYLEX-676 — bullpup kinetic rifle", base: 'rifle', bd: 1, rare: 1, cls: 'ar', gcol: 0x40e0ff, rcol: 0x58fff0, anchor: [-463.3, -107.4], lt: [-230.1, -64.0], muzzle: [3, 0], sight: [-495.6, 87.6], auto: 0.09, flash: 0.35, mag: 30, rate: 0.09, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Barrel: 'upper', Hood: 'upper', Window: 'upper', Cables: 'upper', Sight: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Shroud: 'lower', Under: 'lower', Rear: 'lower', Stock: 'lower', Frame: 'attach', Trigger: 'attach', Mag: 'attach' }, hide: [] },
  jir: { label: "JOHN'S IRON — rail-mount hand cannon", base: 'pistol', bd: 1, rare: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x40e0ff, rcol: 0x40f0e8, anchor: [-394, -56], muzzle: [15, 0], sight: [-291.5, 55.9], auto: 0, flash: 0.45, mag: 6, rate: 0.45, mech: 'none', parts: { Cylinder: 'cylinder', Trigger: 'trigger' }, groups: { Shroud: 'upper', Top: 'upper', Core: 'upper', Fore: 'lower', Rail: 'lower', Grip: 'lower', Frame: 'attach', Trigger: 'attach', Cylinder: 'attach', Optic: 'attach', OpticGlass: 'attach', PlasmaCells: 'attach', PlasmaLeds: 'attach' }, carry: { PlasmaCells: 'Cylinder' }, hide: [] },
  kbl: { label: "KABLEW — drum grenade launcher", base: 'rifle', bd: 1, rare: 1, cls: 'launcher', gcol: 0x40e0ff, rcol: 0x58fff0, anchor: [-524.5, -96.9], lt: [-128.0, -97.7], muzzle: [0, 0], sight: [-328.4, 112.8], auto: 0, flash: 0.9, mag: 6, rate: 0.8, mech: 'none', magAx: [1, 0, 0], magW: 0.107, carry: { GlowCyanDrum: 'Drum', OpticFrostDrum: 'Drum' }, parts: { Drum: 'mag', Trigger: 'trigger' }, groups: { Barrel: 'upper', Rail: 'upper', Housing: 'upper', Holo: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Receiver: 'lower', Grip: 'lower', Foregrip: 'lower', Stock: 'lower', Trigger: 'lower', Drum: 'attach', Bracket: 'attach', GlowCyanDrum: 'attach', OpticFrostDrum: 'attach' }, hide: [] },
  lot: { label: "LOT-73 — kinetic SMG", base: 'rifle', bd: 1, rare: 1, cls: 'smg', gcol: 0x40e0ff, rcol: 0x40f0e8, anchor: [-374.9, -90], lt: [-244, -92], muzzle: [0, 0], sight: [-362.6, 66.5], auto: 0.065, flash: 0.25, mag: 32, rate: 0.065, mech: 'none', parts: { Magazine: 'mag', Trigger: 'trigger' }, groups: { Barrel: 'upper', Housing: 'upper', Bracket: 'upper', GlowCyan: 'upper', Receiver: 'lower', Optic: 'lower', OpticGlass: 'lower', Trigger: 'lower', Stock: 'attach', Grip: 'attach', Foregrip: 'attach', Magazine: 'attach' }, hide: [] },
  ltm: { label: "LITTLE MAN — compact coil SMG", base: 'rifle', bd: 1, rare: 1, cls: 'smg', gcol: 0x40e0ff, rcol: 0x40f0e8, anchor: [-391.5, -112], lt: [-268, -98], muzzle: [0, 0], sight: [-346.4, 86.0], auto: 0.06, flash: 0.22, mag: 28, rate: 0.06, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Barrel: 'upper', Cell: 'upper', Hood: 'upper', Optic: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Frame: 'lower', Foregrip: 'lower', Trigger: 'lower', Receiver: 'attach', Tube: 'attach', Grip: 'attach', Stock: 'attach' }, hide: [] },
  lzb: { label: "LAZZER BLAZZER — cell laser rifle", base: 'rifle', bd: 1, rare: 1, cls: 'pulse', gcol: 0x40e0ff, rcol: 0x58fff0, anchor: [-578.8, -102.8], lt: [-205.9, -69.9], muzzle: [0, 0], sight: [-349.5, 138.0], auto: 0, flash: 0.3, mag: 30, rate: 0.3, mech: 'none', carry: { GlowCyanBat: 'Battery', OpticFrostBat: 'Battery' }, parts: { Battery: 'mag', Trigger: 'trigger' }, groups: { Barrel: 'upper', Rail: 'upper', Cradle: 'upper', Block: 'upper', Cells: 'upper', Sight: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Receiver: 'lower', Lens: 'lower', Grip: 'lower', Stock: 'lower', Trigger: 'lower', Frame: 'attach', Battery: 'attach', GlowCyanBat: 'attach', OpticFrostBat: 'attach' }, hide: [] },
  mam: { label: "MAMA'S TOYS — arc tube rifle", base: 'rifle', bd: 1, rare: 1, cls: 'fusion', gcol: 0x40e0ff, rcol: 0x58fff0, anchor: [-524.4, -151.2], lt: [-251.5, -129.4], muzzle: [0, 0], sight: [-394.5, 100.0], auto: 0, flash: 0.5, mag: 8, rate: 0.55, mech: 'none', carry: { GlowCyanMag: 'Mag', OpticFrostMag: 'Mag' }, parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Barrel: 'upper', Rail: 'upper', Body: 'upper', Sight: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Tube: 'lower', Coupler: 'lower', Receiver: 'lower', Stock: 'lower', Trigger: 'lower', Frame: 'attach', Mag: 'attach', Grip: 'attach', GlowCyanMag: 'attach', OpticFrostMag: 'attach' }, hide: [] },
  mna: { label: "MISTA NASTY — heavy revolver", base: 'pistol', bd: 1, rare: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x40e0ff, rcol: 0x58fff0, anchor: [-446.4, -63.2], muzzle: [1, 0], sight: [-269.4, 70.5], auto: 0, flash: 0.5, mag: 8, rate: 0.5, mech: 'revolver', chambers: 8, parts: { Cylinder: 'cylinder', Trigger: 'trigger', Hammer: 'aux' }, groups: { Brake: 'upper', Shroud: 'upper', Optic: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Frame: 'lower', Works: 'lower', Guard: 'lower', Cylinder: 'attach', Rear: 'attach', Trigger: 'attach', Hammer: 'attach', Grip: 'attach' }, hide: [] },
  mse: { label: "MISSLE EAGLE — rocket launcher", base: 'rifle', bd: 1, rare: 1, cls: 'launcher', gcol: 0x40e0ff, rcol: 0x58fff0, anchor: [-677.4, -170.9], lt: [-299.5, -184.2], muzzle: [0, 0], sight: [-432.4, 139.4], auto: 0, flash: 1.0, mag: 1, rate: 1.3, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Barrel: 'upper', Collar: 'upper', Body: 'upper', Sight: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Conduit: 'lower', Lower: 'lower', Coupler: 'lower', Tube: 'lower', Tail: 'lower', Receiver: 'attach', Frame: 'attach', Grip: 'attach', Stock: 'attach', Trigger: 'attach' }, hide: [] },
  ops: { label: "OPP STOPPA — scoped recoilless rifle", base: 'rifle', bd: 1, rare: 1, cls: 'launcher', gcol: 0x40e0ff, rcol: 0x58fff0, anchor: [-417.8, -161.5], lt: [-200, -141], muzzle: [-4, 0], sight: [-208.5, 97.0], auto: 0, flash: 1.0, mag: 1, rate: 1.2, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Bell: 'upper', Housing: 'upper', Bay: 'upper', Rail: 'upper', Scope: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Tube: 'lower', Frame: 'lower', Bipod: 'lower', Grip: 'attach', Stock: 'attach', Mag: 'attach', Trigger: 'attach' }, hide: [] },
  pat: { label: "PORTABLE ATOMIZER — split-prong energy rifle", base: 'rifle', bd: 1, rare: 1, cls: 'fusion', gcol: 0x40e0ff, anchor: [-489.7, -125.9], lt: [-205, -92], muzzle: [215, 0], sight: [-346, 137.2], rcol: 0x7ff0ff, auto: 0, flash: 0.55, mag: 10, rate: 0.6, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { ProngUp: 'upper', ProngLo: 'upper', Body: 'upper', Rear: 'lower', Frame: 'lower', Mag: 'lower', Trigger: 'lower', Optic: 'lower', Core: 'attach', Hoses: 'attach', GlowTeal: 'attach', PlasmaCells: 'attach', OpticGlass: 'attach', OpticGlassCore: 'attach' }, hide: [] },
  pnk: { label: "PORTABLE NUKABOOM — cage launcher", base: 'rifle', bd: 1, rare: 1, cls: 'launcher', gcol: 0x40e0ff, rcol: 0x58fff0, anchor: [-417.8, -161.5], lt: [-108.8, -176.4], muzzle: [7, 0], sight: [-202.6, 88.0], auto: 0, flash: 1.0, mag: 1, rate: 1.3, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Cage: 'upper', Housing: 'upper', Bay: 'upper', Optic: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Tube: 'lower', Frame: 'lower', Foregrip: 'lower', Grip: 'attach', Stock: 'attach', Trigger: 'attach' }, hide: [] },
  rbz: { label: "RICK BLASCHEZ — slab-shroud shotgun", base: 'shotgun', bd: 1, rare: 1, cls: 'pump', gcol: 0x40e0ff, rcol: 0x6ff0e8, anchor: [-695.7, -137.0], lt: [-282.0, -104.1], muzzle: [0, 0], sight: [-623.4, 84], auto: 0, flash: 0.7, mag: 6, rk: 'shells', rate: 0.85, mech: 'pump', parts: { Pump: 'pump', Trigger: 'trigger' }, groups: { Brake: 'upper', Shroud: 'upper', Blade: 'upper', Core: 'upper', Optic: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Receiver: 'lower', Cover: 'lower', Pump: 'lower', Grip: 'attach', Stock: 'attach', Trigger: 'attach' }, hide: [] },
  rwb: { label: "REFINED WARBEAST — cable pump shotgun", base: 'shotgun', bd: 1, rare: 1, cls: 'pump', gcol: 0x40e0ff, rcol: 0x58d8ff, anchor: [-632.0, -106.8], lt: [-315.4, -78], muzzle: [0, 0], sight: [-507.4, 67.9], auto: 0, flash: 0.7, mag: 6, rk: 'shells', rate: 0.85, mech: 'pump', parts: { Pump: 'pump', Trigger: 'trigger' }, groups: { Brake: 'upper', Shroud: 'upper', Chin: 'upper', Barrel: 'upper', Optic: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Receiver: 'lower', Pump: 'lower', Grip: 'attach', Stock: 'attach', Trigger: 'attach' }, hide: [] },
  shi: { label: "SHOT IT — skeleton marksman rifle", base: 'rifle', bd: 1, rare: 1, cls: 'marksman', gcol: 0x40e0ff, rcol: 0x58fff0, anchor: [-562.5, -126.8], lt: [-345.0, -55.5], muzzle: [0, 0], sight: [-459.5, 78.0], auto: 0, flash: 0.45, mag: 12, rate: 0.28, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Barrel: 'upper', Handguard: 'upper', Power: 'upper', Ammo: 'upper', Optic: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Frame: 'lower', Trigger: 'lower', Receiver: 'attach', Cheek: 'attach', Mag: 'attach' }, hide: [] },
  spz: { label: "SPLATTERHOUZE — gear revolver", base: 'pistol', bd: 1, rare: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x40e0ff, anchor: [-338, -60], muzzle: [0, 0], sight: [-262, 39.5], auto: 0, flash: 0.5, mag: 6, rate: 0.5, mech: 'none', parts: { Trigger: 'trigger', Hammer: 'aux', Cylinder: 'cylinder' }, groups: { Shroud: 'upper', Brake: 'upper', Fore: 'upper', Frame: 'lower', Grip: 'lower', Trigger: 'lower', Hammer: 'lower', Mech: 'attach', Cylinder: 'attach', Optic: 'attach', OpticGlass: 'attach' }, hide: [] },
  thc: { label: "THUNDERCATS — beast-head grenade launcher", base: 'rifle', bd: 1, rare: 1, cls: 'launcher', gcol: 0x40e0ff, rcol: 0x58fff0, anchor: [-565.6, -130.5], lt: [-193.5, -162.1], muzzle: [12, 0], sight: [-206.0, 103.5], auto: 0, flash: 0.8, mag: 6, rate: 0.75, mech: 'none', magAx: [1, 0, 0], magW: 0.085, carry: { GlowDrum: 'Drum' }, parts: { Drum: 'mag', Trigger: 'trigger' }, groups: { Head: 'upper', Body: 'upper', Rail: 'upper', Sight: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Barrel: 'lower', Drum: 'lower', GlowDrum: 'lower', Shell: 'lower', Trigger: 'lower', Chin: 'attach', Foregrip: 'attach', Frame: 'attach', Stock: 'attach' }, hide: [] },
  tmk: { label: "TEAMAKER — bipod battle rifle", base: 'rifle', bd: 1, rare: 1, cls: 'battle', gcol: 0x40e0ff, rcol: 0x58fff0, anchor: [-585.0, -125.3], lt: [-239.5, -108.0], muzzle: [0, 0], sight: [-529.0, 96.0], auto: 0, flash: 0.45, mag: 20, rate: 0.2, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Barrel: 'upper', Hood: 'upper', Guard: 'upper', Optic: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Frame: 'lower', Mag: 'lower', Trigger: 'lower', Under: 'lower', Receiver: 'attach', Side: 'attach', Stock: 'attach', Bipod: 'attach' }, hide: [] },
  vgd: { label: "VANGUARD — honeycomb revolver", base: 'pistol', bd: 1, rare: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x45dcd8, rcol: 0x40f0e8, anchor: [-497.7, -58], muzzle: [1, 0], sight: [-385.1, 54.7], auto: 0, flash: 0.5, mag: 6, rate: 0.5, mech: 'revolver', chambers: 9, parts: { Trigger: 'trigger', Hammer: 'aux', Cylinder: 'cylinder' }, carry: { GlowCyl: 'Cylinder' }, groups: { Barrel: 'upper', Frame: 'upper', Optic: 'upper', OpticGlass: 'upper', TFrame: 'lower', Grip: 'lower', Trigger: 'lower', Hammer: 'lower', GlowCyan: 'lower', GlowCyl: 'lower', Shroud: 'attach', Cylinder: 'attach' }, hide: [] },
  vsp: { label: "VEIST SERPENT — bolt sniper", base: 'rifle', bd: 1, rare: 1, cls: 'sniper', gcol: 0x40e0ff, rcol: 0x58fff0, anchor: [-857.5, -79.7], lt: [-581.1, -72.0], muzzle: [0, 0], sight: [-905.0, 92.5], auto: 0, flash: 0.75, mag: 5, rate: 1.1, mech: 'boltaction', parts: { Mag: 'mag', Trigger: 'trigger', Bolt: 'bolt' }, groups: { Brake: 'upper', Barrel: 'upper', Canopy: 'upper', Plate: 'upper', Scope: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Clamp: 'lower', Receiver: 'lower', Mag: 'lower', Trigger: 'lower', Bolt: 'lower', Mount: 'lower', Chassis: 'attach', Grip: 'attach', Stock: 'attach' }, hide: [] },
  wdm: { label: "WIDOWMAKER — thumbhole sniper", base: 'rifle', bd: 1, rare: 1, cls: 'sniper', gcol: 0x40e0ff, rcol: 0x58fff0, anchor: [-767.2, -91.6], lt: [-426.1, -70.0], muzzle: [0, 0], sight: [-608.0, 94.0], auto: 0, flash: 0.75, mag: 5, rate: 1.1, mech: 'boltaction', parts: { Mag: 'mag', Trigger: 'trigger', Bolt: 'bolt' }, groups: { Brake: 'upper', Barrel: 'upper', Canopy: 'upper', Shroud: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Handguard: 'lower', Gas: 'lower', Receiver: 'lower', Bolt: 'lower', Magwell: 'lower', Mag: 'lower', Trigger: 'lower', Chassis: 'attach', Stock: 'attach', Scope: 'attach' }, hide: [] },
  wke: { label: "WHACK EM — holo canister carbine", base: 'rifle', bd: 1, rare: 1, cls: 'carbine', gcol: 0x40e0ff, rcol: 0x58fff0, anchor: [-671.8, -109.4], lt: [-271.6, -68.0], muzzle: [5, 0], sight: [-386.0, 73.0], auto: 0.1, flash: 0.3, mag: 30, rate: 0.1, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Brake: 'upper', Barrel: 'upper', Handguard: 'upper', Cells: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Receiver: 'lower', Clamp: 'lower', Action: 'lower', Sight: 'lower', Trigger: 'lower', Magwell: 'attach', Mag: 'attach', Grip: 'attach', Stock: 'attach' }, hide: [] },
  // LEG-BEGIN
  slj: { label: "SLEEPING JOE — Mythic void sniper rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'sniper', gcol: 0x7a66ff, fcol: 0x7a66ff, ltf: [-0.0197, 0, 0], anchor: [-778.0, -68.4], lt: [-456.0, -68.0], muzzle: [0, 0], sight: [-818.0, 43.7], auto: 0, flash: 2.6, mag: 5, rate: 1.3, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Receiver: 'upper', Optic: 'upper', SpinCoil: 'upper', PulseCore: 'upper', RecoilBolt: 'upper', Fore: 'lower', Barrel: 'lower', Mag: 'lower', Trigger: 'lower', Lower: 'lower', Stock: 'attach', Grip: 'attach' }, hide: [] },
  kgc: { label: "KING CANNON — Mythic lion-head hand cannon", base: 'pistol', bd: 1, leg: 1, lfx: 1, env: 1.05, f90: 0.09, lux: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0xff7a1c, gcol2: 0xffe2a8, gcol3: 0xd8ff48, fcol: 0xff8a20, anchor: [-297.0, -60.0], muzzle: [0, 0.5], sight: [-306, 35.0], auto: 0, flash: 1.6, mag: 7, rate: 0.45, mech: 'none', magAx: [-0.264, 0, -0.965], magH: 0.05, parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Lion: 'upper', Barrel: 'upper', Scepter: 'upper', Shroud: 'lower', Clamps: 'lower', Under: 'lower', Armor: 'lower', Frame: 'attach', Guard: 'attach', RecoilSlide: 'attach', Hammer: 'attach', Trigger: 'attach', Mag: 'attach', Grip: 'attach' }, hide: [] },
  hhr: { label: "HEADHUNTER — Mythic engraved bolt rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.7, lux: 1, cls: 'marksman', gcol: 0xffb040, gcol3: 0xff9a30, fcol: 0xffb040, anchor: [-744.0, -128.0], lt: [-332.0, -72.0], muzzle: [0, 0], sight: [-650.0, 92.0], auto: 0, flash: 1.6, mag: 5, rate: 0.9, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Barrel: 'upper', Shroud: 'upper', Core: 'upper', SpinCage: 'upper', PlasmaFire: 'upper', Glow3: 'upper', Optic: 'upper', OpticGlass: 'upper', Rear: 'lower', Housing: 'lower', Fore: 'lower', Trigger: 'lower', Grip: 'lower', Stock: 'attach', Mag: 'attach', Butt: 'attach' }, hide: [] },
  ems: { label: "ELECTROSTATIC — Mythic arc railgun", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.1, lux: 1, cls: 'marksman', gcol: 0x8ef4ff, gcol3: 0x5cff3c, fcol: 0x8ef4ff, anchor: [-662, -86], lt: [-290, -96], muzzle: [-14, -4], sight: [-640, 100], auto: 0, flash: 2.2, mag: 8, rate: 0.35, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { TopRail: 'upper', LowRail: 'upper', Chamber: 'upper', Coils: 'upper', PlasmaFire: 'upper', GlowCyan: 'upper', Glow3: 'upper', GlassTubes: 'upper', Body: 'lower', Mag: 'lower', Frame: 'attach', Trigger: 'attach', Stock: 'attach' }, hide: [] },
  dlt: { label: "DELTA — Mythic bullpup burst rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.05, cls: 'ar', gcol: 0x2ee6ff, fcol: 0x2ee6ff, gcol3: 0xffa81c, lux: 1, anchor: [-638, -108], lt: [-385, -82], muzzle: [0, 0], sight: [-549.2, 106.3], auto: 1, flash: 1.8, mag: 36, rate: 0.075, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Muzzle: 'upper', Housing: 'upper', Handle: 'upper', Optic: 'upper', PlasmaFire: 'upper', GlowCyan: 'upper', Glow3: 'upper', OpticGlass: 'upper', Foregrip: 'lower', Receiver: 'lower', Trigger: 'lower', Mag: 'lower', Grip: 'attach', Stock: 'attach' }, hide: [] },
  bhn: { label: "BLACK HUNTER — Mythic void rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'ar', gcol: 0x7a4cff, fcol: 0x7a4cff, anchor: [-607, -57], lt: [-370, -56], muzzle: [2, 0], sight: [-566, 74.8], rcol: 0xb070ff, auto: 1, flash: 2.0, mag: 28, rate: 0.1, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Barrel: 'upper', Collar: 'upper', Body: 'upper', Rod: 'upper', Covers: 'upper', Fox: 'upper', Under: 'lower', Lower: 'lower', Trigger: 'lower', Mag: 'lower', Receiver: 'attach', Stock: 'attach', Optic: 'attach', OpticGlass: 'attach', PlasmaVoid: 'attach' }, hide: [] },
  bjx: { label: "BURNING JUSTICE — Mythic crystal-core assault rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.05, lux: 1, cls: 'ar', gcol: 0xffa838, fcol: 0xff8a1e, anchor: [-577, -96], lt: [-275, -76], muzzle: [0, 0], sight: [-566.4, 93.9], auto: 1, flash: 2.2, mag: 30, rate: 0.09, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Muzzle: 'upper', Body: 'upper', Cover: 'upper', Fore: 'upper', Optic: 'upper', PlasmaFire: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Cage: 'lower', Lower: 'lower', Skirt: 'lower', Trigger: 'lower', Mag: 'lower', Brace: 'lower', Grip: 'attach', Stock: 'attach' }, hide: [] },
  bnm: { label: "BOOMNIMYTE — Mythic star-map rocket launcher", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'launcher', gcol: 0xff8a24, fcol: 0xff8a24, anchor: [-736.0, -137.6], lt: [-461.0, -163.4], muzzle: [0, 0], sight: [-700.6, 133.9], auto: 0, flash: 3.0, mag: 3, rate: 0.9, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Receiver: 'upper', Top: 'upper', Optic: 'upper', SpinOrb: 'upper', Lower: 'lower', Fore: 'lower', Trigger: 'lower', PulseCoil: 'lower', Rear: 'attach' }, hide: [] },
  lsk: { label: "LIL SHOCKA JR — Mythic arc target sidearm", base: 'pistol', bd: 1, leg: 1, lfx: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0xa24cff, fcol: 0xa24cff, anchor: [-343.0, -58.0], muzzle: [0, 0], sight: [-338.0, 36.0], auto: 0, flash: 1.6, mag: 10, rate: 0.3, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Barrels: 'upper', Frame: 'upper', RecoilBolt: 'upper', Mag: 'lower', Trigger: 'lower', Grip: 'attach' }, hide: [] },
  fsk: { label: "FLYING SKIES — Mythic eagle rocket launcher", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.95, cls: 'launcher', gcol: 0xffa030, fcol: 0xffa030, gcol2: 0xffb040, anchor: [-592, -160], lt: [-213, -226], lh: { c: [-213, -226], ax: [0.677, -0.736], r: 21.5 }, muzzle: [0, 0], sight: [-740.0, 125.0], auto: 0, flash: 2.6, mag: 1, rate: 1.0, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Muzzle: 'upper', Housing: 'upper', Pods: 'upper', RearTube: 'upper', PlasmaFire: 'upper', GlowCyan: 'upper', Glow3: 'upper', OpticGlass: 'upper', Chassis: 'lower', Trigger: 'lower', Mag: 'lower', Eagle: 'attach', Grip: 'attach' }, hide: [] },
  ppc: { label: "POPCORN POPPER — Mythic glass-kettle grenade launcher", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'launcher', gcol: 0xffa22a, fcol: 0xffa22a, gcol2: 0xff4418, anchor: [-568.8, -108.0], lt: [-197.0, -94.0], muzzle: [0, 0], sight: [-583.2, 86.4], auto: 0, flash: 2.8, mag: 6, rate: 0.55, mech: 'none', magAx: [1, 0, 0], magW: 0.215, carry: { GlowDrum: 'Drum', Glow2Drum: 'Drum', OpticFrostDrum: 'Drum' }, parts: { Drum: 'mag', Trigger: 'trigger' }, groups: { Barrels: 'upper', Frame: 'upper', Receiver: 'upper', Decals: 'upper', Stock: 'lower', Trigger: 'lower', RecoilBolt: 'lower', Grip: 'lower', Drum: 'attach' }, hide: [] },
  pbx: { label: "PROTOTYPE BLASTER — Mythic twin-rail trace rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'ar', gcol: 0x4ab8ff, fcol: 0x4ab8ff, anchor: [-669.9, -73.2], lt: [-300.3, -80.9], muzzle: [0, 0], sight: [-537.5, 100.9], auto: 1, flash: 2.4, mag: 80, rate: 0.075, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Barrels: 'upper', Frame: 'upper', SpinCore: 'lower', Mag: 'lower', Trigger: 'lower', RecoilBolt: 'lower', Grip: 'attach', Stock: 'attach' }, hide: [] },
  twl: { label: "THE WALL — Mythic patrol slug shotgun", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'pump', gcol: 0xff9a2a, fcol: 0xff9a2a, anchor: [-812.0, -88.0], lt: [-270.0, -66.0], muzzle: [0, 0], sight: [-706.0, 63.0], auto: 0, flash: 2.8, mag: 5, rate: 0.85, mech: 'pump', parts: { Mag: 'mag', Trigger: 'trigger', Forend: 'pump' }, pumpT: 0.068, rcol: 0x58ff8a, groups: { Barrels: 'upper', Forend: 'upper', Harness: 'upper', Frame: 'lower', Trigger: 'lower', Mag: 'lower', SpinRing: 'lower', Grip: 'attach', Optic: 'attach', OpticLens: 'attach', GlowCable: 'attach', GlowRing: 'attach' }, hide: [] },
  old: { label: "THE OLDEN DAYS — Mythic glow-cell battle rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'marksman', gcol: 0xffb040, fcol: 0xffb040, anchor: [-624, -116], lt: [-228, -76], muzzle: [0, 0], sight: [-512, 50], rcol: 0xffb040, auto: 0, flash: 2.6, mag: 10, rate: 0.32, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Barrels: 'upper', Shroud: 'upper', Handguard: 'upper', Blade: 'upper', Frame: 'lower', Mag: 'lower', Trigger: 'lower', RecoilBolt: 'lower', SpinCoils: 'lower', PlasmaCells: 'lower', Stock: 'attach', Grip: 'attach', Optic: 'attach', OpticLens: 'attach', GlowFil: 'attach' }, hide: [] },
  rgl: { label: "RO9UEL1KE — Mythic retro double-barrel shotgun", base: 'shotgun', bd: 1, leg: 1, lfx: 1, cls: 'pump', gcol: 0x40a8ff, fcol: 0x40a8ff, gcol2: 0xffd060, anchor: [-592.0, -36.0], lt: [-300.0, -62.0], muzzle: [0, 0], sight: [-487.0, 52.0], auto: 0, flash: 2.0, mag: 2, rate: 0.35, mech: 'pump', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Receiver: 'upper', GlassTubes: 'upper', HoloGlass: 'upper', SunCore: 'upper', Upper: 'lower', Fore: 'lower', Mag: 'lower', RecoilBolt: 'lower', Frame: 'attach', Grip: 'attach', Trigger: 'attach' }, hide: [] },
  fbe: { label: "FLAMEBURST ENGINE — Mythic V8 supercharged flamethrower", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.0, f90: 0.09, lux: 1, cls: 'ar', gcol: 0xff6a18, fcol: 0xff8a30, gcol2: 0xffc860, gcol3: 0xff2a18, anchor: [-478.0, -126.0], lt: [-176.0, -215.0], lh: { c: [-176, -215], ax: [0.70, -0.714], r: 20 }, muzzle: [0, 0], sight: [-360.0, 205.0], auto: 1, flash: 1.0, mag: 120, rate: 0.066, mech: 'none', magAx: [0, 0, -1], magH: 0.05, parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Shell: 'upper', Tail: 'upper', Nozzle: 'upper', GlowCyan: 'upper', Glow2: 'upper', Glow3: 'upper', Valves: 'lower', Headers: 'lower', Lines: 'lower', Plate: 'lower', Handle: 'lower', Engine: 'attach', Cap: 'attach', Frame: 'attach', Leg: 'attach', Trigger: 'attach', SpinFan: 'attach', SpinHelmA: 'attach', SpinHelmB: 'attach', SpinTurbine: 'attach', Mag: 'attach' }, hide: [] },
  aac: { label: "ALL-AMERICAN COMPENSATOR — Mythic liberty pump shotgun", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.95, f90: 0.09, lux: 1, cls: 'pump', gcol: 0x40b8ff, fcol: 0x40b8ff, gcol3: 0xff5030, anchor: [-744.0, -102.0], lt: [-350.0, -90.0], muzzle: [0, 0], sight: [-629.0, 52.2], auto: 0, flash: 2.8, mag: 7, rate: 0.8, mech: 'pump', pumpT: 0.032, parts: { Pump: 'pump', Trigger: 'trigger' }, groups: { Barrel: 'upper', Cowl: 'upper', Emitter: 'upper', Sight: 'upper', GlowCyan: 'upper', Glow3: 'upper', OpticGlass: 'upper', Receiver: 'lower', Lower: 'lower', Trigger: 'lower', Pump: 'lower', Stock: 'attach', Grip: 'attach' }, hide: [] },
  asg: { label: "A.S.G — Mythic adaptive gold bullpup", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'ar', gcol: 0xffa030, fcol: 0xffa030, gcol2: 0xffd080, anchor: [-432.0, -112.0], lt: [-215.0, -104.0], muzzle: [0, 0], sight: [-471.0, 118.2], auto: 1, flash: 2.3, mag: 40, rate: 0.085, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Frame: 'upper', Optic: 'upper', GlassTubes: 'upper', Barrels: 'lower', Mag: 'lower', RecoilSlide: 'lower', Trigger: 'lower', Grip: 'attach', Stock: 'attach' }, hide: [] },
  bct: { label: "BEARCAT — Mythic rat-king pistol", base: 'pistol', bd: 1, leg: 1, lfx: 1, env: 0.95, f90: 0.09, lux: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x38ff30, fcol: 0x38ff30, anchor: [-230.0, -62.0], muzzle: [0, 0], sight: [-147.0, 32.0], auto: 0, flash: 1.6, mag: 9, rate: 0.28, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Slide: 'upper', Rats: 'upper', Skull: 'upper', Optic: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Frame: 'lower', Guard: 'lower', Trigger: 'lower', Grip: 'attach', Mag: 'attach' }, hide: [] },
  bdx: { label: "BLACK DEATH — Mythic reaper shoulder launcher", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'launcher', gcol: 0x9a3cff, fcol: 0x9a3cff, anchor: [-748.0, -118.0], lt: [-488.0, -82.0], muzzle: [0, 0], sight: [-600.0, 175.0], auto: 0, flash: 3.4, mag: 1, rate: 1.2, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Tube: 'upper', Hood: 'upper', Skull: 'upper', Frame: 'lower', Trigger: 'lower', Grip: 'lower', Fore: 'lower', RecoilBolt: 'lower', SpinCore: 'lower', Cloth: 'attach', Butt: 'attach' }, hide: [] },
  cpk: { label: "COMPACT KILLER — Mythic astral star-crystal pistol", base: 'pistol', bd: 1, leg: 1, lfx: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x8a40ff, fcol: 0x8a40ff, anchor: [-299, -87], muzzle: [0, 0], sight: [-308, 41], auto: 0, flash: 1.6, mag: 12, rate: 0.26, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Barrel: 'upper', RecoilSlide: 'upper', PlasmaTubes: 'upper', PlasmaGalaxy: 'upper', Frame: 'lower', Trigger: 'lower', Guard: 'lower', SpinCore: 'lower', Crystal: 'lower', Grip: 'attach', Mag: 'attach', Sight: 'attach', GlassSight: 'attach', GlowReticle: 'attach', GlowScreen: 'attach' }, hide: [] },
  dmf: { label: "DAMN FINE — Mythic thunder-engraved bullpup", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.95, f90: 0.09, lux: 1, cls: 'ar', gcol: 0x30f0ff, fcol: 0x30f0ff, anchor: [-536.0, -80.0], lt: [-270.0, -70.0], muzzle: [0, 0], sight: [-491.0, 70.2], auto: 1, flash: 2.2, mag: 30, rate: 0.09, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Barrel: 'upper', Front: 'upper', GlowCyan: 'upper', Optic: 'upper', OpticGlass: 'upper', Receiver: 'lower', Fore: 'lower', Trigger: 'lower', Grip: 'lower', Stock: 'attach', Mag: 'attach' }, hide: [] },
  ddg: { label: "DARK DRAGOON — Mythic void-dragon sniper", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'sniper', gcol: 0x9a66ff, fcol: 0x9a66ff, anchor: [-981.6, -57.6], lt: [-750.0, -30.0], muzzle: [0, 0], sight: [-885.6, 88.8], auto: 0, flash: 3.0, mag: 5, rate: 1.3, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Head: 'upper', Barrel: 'upper', Optic: 'upper', Receiver: 'lower', Trigger: 'lower', Guard: 'lower', RecoilBolt: 'lower', SpinCore: 'lower', Stock: 'attach', Grip: 'attach', Mag: 'attach' }, hide: [] },
  dch: { label: "DEAD CROW HUNTER — Mythic thunderbird bullpup", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'ar', gcol: 0x8a50ff, fcol: 0x8a50ff, gcol2: 0xffd468, rcol: 0xa890ff, anchor: [-590.0, -66.0], lt: [-285.0, -100.0], muzzle: [0, 0], sight: [-542.0, 82.0], auto: 1, flash: 2.3, mag: 30, rate: 0.09, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Barrel: 'upper', Shroud: 'upper', Wing: 'upper', GlowHot: 'upper', RecoilBolt: 'upper', Receiver: 'lower', Trigger: 'lower', Under: 'lower', PlasmaTubes: 'lower', Bird: 'lower', Glow2Eye: 'lower', GlowStar: 'lower', Grip: 'attach', Stock: 'attach', Mag: 'attach', GlowMag: 'attach' }, hide: [] },
  djd: { label: "DRAGONIC JADE — Mythic jade pump shotgun", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.95, f90: 0.09, lux: 1, cls: 'pump', gcol: 0x30ff60, fcol: 0x30ff60, gcol3: 0x30ff60, anchor: [-585.0, -110.0], lt: [-180.0, -70.0], muzzle: [0, 0], sight: [-419.0, 71.0], auto: 0, flash: 2.8, mag: 7, rate: 0.85, mech: 'pump', carry: { Glow3: 'Pump' }, parts: { Pump: 'pump', Trigger: 'trigger' }, groups: { Barrel: 'upper', Shield: 'upper', Cables: 'upper', Optic: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Receiver: 'lower', Rail: 'lower', Pump: 'lower', Glow3: 'lower', Trigger: 'lower', Stock: 'attach', Grip: 'attach' }, hide: [] },
  dyb: { label: "DYNABEAM — Mythic twin-prong arc rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'ar', gcol: 0x30e8f0, gcol2: 0x48b8ff, steady2: 1, fcol: 0x40d8ff, anchor: [-489.7, -125.9], lt: [-205, -92], muzzle: [215, 0], sight: [-328, 125.1], rcol: 0x7fd8ff, auto: 1, flash: 2.4, mag: 32, rate: 0.11, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { ProngUp: 'upper', ProngLo: 'upper', Body: 'upper', Rear: 'lower', Frame: 'lower', Mag: 'lower', Trigger: 'lower', Optic: 'lower', Core: 'attach', Hoses: 'attach', GlowCoils: 'attach', GlowBlue: 'attach', PlasmaHoses: 'attach', PlasmaCore: 'attach', OpticGlass: 'attach', OpticGlassCore: 'attach' }, hide: [] },
  xrr: { label: "EXTREME RADROCKET — Mythic graffiti rocket launcher", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.95, lux: 1, cls: 'launcher', gcol: 0x60ff30, fcol: 0x60ff30, gcol2: 0xffe020, gcol3: 0xff50e0, anchor: [-612, -150], lt: [-329, -152], lh: { c: [-329, -152], ax: [0, -1], r: 18 }, muzzle: [0, 0], sight: [-713.7, 108.0], auto: 0, flash: 3.2, mag: 1, rate: 1.1, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Tube: 'upper', Top: 'upper', Pod: 'upper', GlowCyan: 'upper', Glow2: 'upper', Glow3: 'upper', Side: 'lower', Rear: 'lower', Stock: 'lower', Fore: 'attach', Foregrip: 'attach', Receiver: 'attach', Trigger: 'attach', Grip: 'attach' }, hide: [] },
  eac: { label: "ELECTRIC ACCELERATOR — Mythic engraved arc SMG", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.05, lux: 1, cls: 'smg', gcol: 0x40d8ff, fcol: 0x40d8ff, gcol3: 0xffc870, anchor: [-404, -92], lt: [-285, -112], lh: { c: [-285, -112], ax: [-0.38, -0.925], r: 20.5 }, muzzle: [0, 0], sight: [-353, 70.2], auto: 1, flash: 2.0, mag: 36, rate: 0.07, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Muzzle: 'upper', Shroud: 'upper', Receiver: 'upper', Optic: 'upper', PlasmaFire: 'upper', GlowCyan: 'upper', Glow3: 'upper', OpticGlass: 'upper', Plumbing: 'lower', Frame: 'lower', Trigger: 'lower', Mag: 'lower', Grip: 'attach', Stock: 'attach' }, hide: [] },
  elk: { label: "ENIGMATIC LUCK — Mythic storm-coil SMG", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.95, cls: 'smg', gcol: 0x2ff0e8, fcol: 0x50f4ff, gcol2: 0xc8ffff, anchor: [-250, -52], lt: [-168, -88], muzzle: [0, 0], sight: [-215, 51.4], auto: 1, flash: 1.9, mag: 40, rate: 0.065, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Muzzle: 'upper', Upper: 'upper', Coil: 'upper', RecoilBolt: 'upper', Optic: 'upper', GlowCyan: 'upper', Glow3: 'upper', OpticGlass: 'upper', Lower: 'lower', Trigger: 'lower', Mag: 'lower', Foregrip: 'attach', Stock: 'attach' }, hide: [] },
  fex: { label: "FINED EXPLOSIVES — Mythic Celtic revolver grenade launcher", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'launcher', gcol: 0x30ff70, fcol: 0x30ff70, anchor: [-704.0, -84.0], lt: [-284.0, -88.0], muzzle: [0, 0], sight: [-638.0, 108.8], auto: 0, flash: 3.6, mag: 6, rate: 0.55, mech: 'none', magAx: [1, 0, 0], magW: 0.168, carry: { GlowVentsDrum: 'SpinCore' }, parts: { SpinCore: 'mag', Trigger: 'trigger' }, groups: { Barrel: 'upper', Frame: 'upper', Receiver: 'upper', Optic: 'upper', RecoilBolt: 'upper', SpinCore: 'lower', Rail: 'lower', Trigger: 'lower', Fore: 'lower', Stock: 'attach', Grip: 'attach' }, hide: [] },
  fwk: { label: "FIREWORKS — Mythic solar firework-bomb pump shotgun", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.1, lux: 1, cls: 'pump', gcol: 0xffa020, gcol3: 0xffc040, fcol: 0xffa020, anchor: [-764.0, -124.0], lt: [-285.0, -74.0], muzzle: [0, 0], sight: [-617, 74], auto: 0, flash: 2.8, mag: 6, rate: 0.85, mech: 'pump', parts: { Pump: 'pump', Trigger: 'trigger' }, groups: { Jacket: 'upper', Core: 'upper', PlasmaFire: 'upper', GlowCyan: 'upper', Glow3: 'upper', OpticGlass: 'upper', Recv: 'lower', Trigger: 'lower', Sight: 'lower', Pump: 'lower', Stock: 'attach', Grip: 'attach' }, hide: [] },
  fac: { label: "FLAMING ACCELERATOR — Mythic engraved fire SMG", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.05, lux: 1, cls: 'smg', gcol: 0xffb030, fcol: 0xffb030, gcol3: 0xff7a1c, anchor: [-404, -92], lt: [-285, -112], lh: { c: [-285, -112], ax: [-0.38, -0.925], r: 20.5 }, muzzle: [0, 0], sight: [-353, 70.2], auto: 1, flash: 2.0, mag: 36, rate: 0.07, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Muzzle: 'upper', Shroud: 'upper', Receiver: 'upper', Optic: 'upper', PlasmaFire: 'upper', GlowCyan: 'upper', Glow3: 'upper', OpticGlass: 'upper', Plumbing: 'lower', Frame: 'lower', Trigger: 'lower', Mag: 'lower', Grip: 'attach', Stock: 'attach' }, hide: [] },
  gry: { label: "GOD RAY — Mythic celestial lightning ray rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'ar', gcol: 0x40e8ff, fcol: 0x40e8ff, gcol2: 0x48ff50, rcol: 0x5ee8ff, anchor: [-518.0, -72.0], lt: [-215.0, -72.0], muzzle: [0, 0], sight: [-392.0, 131.0], auto: 1, flash: 2.3, mag: 32, rate: 0.1, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Cover: 'upper', Chamber: 'upper', Front: 'upper', Sight: 'upper', GlowArcs: 'upper', GlowHolo2: 'upper', GlowHot: 'upper', PlasmaCore: 'upper', Glow2Fiber: 'upper', GlassTubes: 'upper', SightGlass: 'upper', Receiver: 'lower', Trigger: 'lower', SpinCore: 'lower', PlasmaDrum: 'lower', RecoilBolt: 'lower', Rear: 'lower', Under: 'attach', Mag: 'attach', PlasmaCell: 'attach', GlowCell: 'attach', GlassCell: 'attach' }, hide: [] },
  gsx: { label: "GODSLAYER GX — Mythic celestial arc sniper", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.05, lux: 1, cls: 'sniper', gcol: 0x5ef0ff, fcol: 0x5ef0ff, anchor: [-802, -80], lt: [-410, -56], muzzle: [0, 0], sight: [-858, 56], auto: 0, flash: 2.8, mag: 5, rate: 1.3, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Muzzle: 'upper', Guard: 'upper', Receiver: 'upper', Plate: 'upper', Hoses: 'upper', Optic: 'upper', PlasmaFire: 'upper', GlowCyan: 'upper', Box: 'lower', Lower: 'lower', Trigger: 'lower', Mag: 'lower', Grip: 'attach', Stock: 'attach' }, hide: [] },
  hlj: { label: "HALLELUJAH — Mythic engraved holy-fire revolver", base: 'pistol', bd: 1, leg: 1, lfx: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0xff9a20, fcol: 0xff9a20, anchor: [-334.0, -52.0], muzzle: [0, 0], sight: [-282.7, 58.5], auto: 0, flash: 2.2, mag: 6, rate: 0.45, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Receiver: 'upper', OpticLens: 'upper', Fore: 'lower', Upper: 'lower', Frame: 'lower', RecoilBolt: 'lower', Trigger: 'lower', Muzzle: 'attach', SpinCore: 'attach', Grip: 'attach' }, hide: [] },
  jjr: { label: "JUMPING JACKRABBIT — Mythic springloaded bullpup", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'ar', gcol: 0x60d8ff, fcol: 0xc080ff, anchor: [-452, -153], lt: [-212, -91], muzzle: [0, 0], sight: [-440, 121], rcol: 0xff4a38, auto: 1, flash: 2.1, mag: 30, rate: 0.085, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Muzzle: 'upper', Handguard: 'upper', Receiver: 'lower', Trigger: 'lower', Mag: 'lower', Grip: 'lower', Stock: 'attach', Optic: 'attach', OpticLens: 'attach', GlowScreen: 'attach' }, hide: [] },
  kgk: { label: "KINGKILLER — Mythic suppressed arcane sniper", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'sniper', gcol: 0x30ff70, fcol: 0x30ff70, anchor: [-1057.0, -101.0], lt: [-864.0, -38.0], muzzle: [0, 0], sight: [-981.0, 77.4], auto: 0, flash: 2.7, mag: 5, rate: 1.25, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Receiver: 'upper', Optic: 'upper', Barrel: 'upper', Muzzle: 'lower', Frame: 'lower', Trigger: 'lower', RecoilBolt: 'lower', Magazine: 'lower', Grip: 'attach', Stock: 'attach' }, hide: [] },
  ltl: { label: "LET THERE BE LIGHT — Mythic star-chart furnace shotgun", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.95, f90: 0.09, lux: 1, cls: 'pump', gcol: 0xff8a1c, fcol: 0xffb030, gcol2: 0xffd060, gcol3: 0x40e8e0, anchor: [-694.0, -146.0], lt: [-280.0, -134.0], muzzle: [0, 0], sight: [-560.0, 61.4], auto: 0, flash: 2.4, mag: 6, rate: 0.8, mech: 'pump', parts: { Slide: 'pump', Trigger: 'trigger' }, groups: { Rail: 'upper', Muzzle: 'upper', Receiver: 'upper', Optic: 'upper', GlowCyan: 'upper', Glow2: 'upper', Glow3: 'upper', OpticGlass: 'upper', Chin: 'lower', Body: 'lower', Slide: 'lower', Tube: 'lower', SpinCore: 'lower', Frame: 'attach', Trigger: 'attach', Grip: 'attach', Stock: 'attach' }, hide: [] },
  lnh: { label: "LIONHUNTER — Mythic engraved marksman rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'marksman', gcol: 0x5a50ff, fcol: 0x5a50ff, anchor: [-1020.8, -96.8], lt: [-756.8, -70.4], muzzle: [0, 0], sight: [-932.8, 65.1], auto: 0, flash: 2.4, mag: 20, rate: 0.32, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Body: 'upper', Receiver: 'upper', Optic: 'upper', Muzzle: 'lower', Frame: 'lower', Magazine: 'lower', Trigger: 'lower', RecoilBolt: 'lower', Grip: 'attach', Stock: 'attach' }, hide: [] },
  lsw: { label: "LITESHOW — Mythic gilded crystal SMG", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.1, lux: 1, cls: 'ar', gcol: 0x50ffd8, gcol3: 0xffdc90, fcol: 0x50ffd8, anchor: [-405, -92], lt: [-246, -118], lh: { c: [-244, -118], ax: [-0.29, -0.957], r: 23 }, muzzle: [0, 0], sight: [-365, 74], auto: 1, flash: 1.9, mag: 40, rate: 0.07, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Barrel: 'upper', Shell: 'upper', Tube: 'upper', Crystal: 'upper', PlasmaFire: 'upper', GlowCyan: 'upper', Glow3: 'upper', OpticGlass: 'upper', Recv: 'lower', Trigger: 'lower', Mag: 'lower', Sight: 'lower', Fore: 'lower', Stock: 'attach', Grip: 'attach' }, hide: [] },
  mgc: { label: "MAGMA CANNON — Mythic volcanic pump shotgun", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.95, f90: 0.09, lux: 1, cls: 'pump', gcol: 0xffa626, fcol: 0xff7a18, gcol2: 0xff4a08, gcol3: 0xd02404, anchor: [-722.0, -146.0], lt: [-318.0, -138.0], muzzle: [0, 0], sight: [-645.0, 53.5], auto: 0, flash: 2.6, mag: 5, rate: 0.85, mech: 'pump', parts: { Slide: 'pump', Trigger: 'trigger' }, groups: { Rail: 'upper', Muzzle: 'upper', Receiver: 'upper', GlowCyan: 'upper', Glow2: 'upper', Glow3: 'upper', Chin: 'lower', Body: 'lower', Slide: 'lower', Tube: 'lower', SpinCore: 'lower', Frame: 'attach', Trigger: 'attach', Grip: 'attach', Stock: 'attach' }, hide: [] },
  mdw: { label: "MEDAL OF WAR — Mythic camo bullpup carbine", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'ar', gcol: 0x30ff60, fcol: 0x30ff60, anchor: [-540.6, -135.2], lt: [-227.9, -55.7], muzzle: [0, 0], sight: [-530.0, 61.0], auto: 1, flash: 2.2, mag: 30, rate: 0.09, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Body: 'upper', Receiver: 'upper', Optic: 'upper', Muzzle: 'lower', Frame: 'lower', Magazine: 'lower', Trigger: 'lower', RecoilBolt: 'lower', Grip: 'attach', Stock: 'attach' }, hide: [] },
  mgd: { label: "MEGA DEATH — Mythic void-stream bullpup projector", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'ar', gcol: 0xa040ff, fcol: 0xa040ff, anchor: [-733.5, -126.0], lt: [-560.0, -140.0], muzzle: [0, 0], sight: [-595.0, 132.0], auto: 1, flash: 2.6, mag: 24, rate: 0.11, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Body: 'upper', Receiver: 'upper', Optic: 'upper', OpticGlass: 'upper', SpinCore: 'upper', GlassTubes: 'upper', Muzzle: 'lower', Frame: 'lower', Sleeve: 'lower', Trigger: 'lower', Magazine: 'lower', Grip: 'attach', Stock: 'attach' }, hide: [] },
  msd: { label: "MONSTEROUS DESTROYER — Mythic dragon-scale shoulder launcher", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'launcher', gcol: 0x30e8ff, fcol: 0x30e8ff, anchor: [-793.0, -119.0], lt: [-521.0, -133.0], muzzle: [0, 0], sight: [-618.0, 123.0], auto: 0, flash: 3.6, mag: 1, rate: 1.25, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Tube: 'upper', Shroud: 'upper', Receiver: 'upper', Optic: 'upper', Rail: 'lower', Frame: 'lower', Trigger: 'lower', Fore: 'lower', RecoilBolt: 'lower', SpinCore: 'lower', Grip: 'attach', Exhaust: 'attach' }, hide: [] },
  plt: { label: "PLUNDERER'S TREASURE — Mythic engraved gold pirate SMG", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'smg', gcol: 0xffa040, fcol: 0xffa040, anchor: [-282.0, -66.0], lt: [-141.0, -93.0], muzzle: [0, 0], sight: [-250.0, 93.0], auto: 1, flash: 1.9, mag: 32, rate: 0.075, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Handguard: 'upper', Optic: 'upper', Muzzle: 'upper', Pipes: 'upper', GlowHot: 'upper', Receiver: 'lower', Frame: 'lower', Trigger: 'lower', Mag: 'lower', SpinHelm: 'lower', GlowHelm: 'lower', RecoilBolt: 'lower', Stock: 'attach', Fore: 'attach' }, hide: [] },
  pbl: { label: "PORTABLE BLACK LAUNCHER — Mythic honeycomb black hole launcher", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.0, f90: 0.09, lux: 1, cls: 'launcher', gcol: 0x9a3cff, fcol: 0xa040ff, gcol2: 0xe0c0ff, gcol3: 0x5a14d8, anchor: [-474.0, -138.0], lt: [-184.0, -180.0], lh: { c: [-184, -180], ax: [0.62, -0.785], r: 16 }, muzzle: [0, 0], sight: [-440.0, 149.0], auto: 0, flash: 3.6, mag: 1, rate: 1.3, mech: 'none', magAx: [0, 0, -1], magH: 0.05, parts: { Cell: 'mag', Trigger: 'trigger' }, groups: { Orb: 'upper', Gold: 'upper', Switch: 'upper', GlowCyan: 'upper', Glow2: 'upper', Glow3: 'upper', OpticGlass: 'upper', Neck: 'lower', Collar: 'lower', Bell: 'lower', Tail: 'lower', Rail: 'lower', Scope: 'lower', Cage: 'attach', Handle: 'attach', Loop: 'attach', Foregrip: 'attach', Struts: 'attach', Cell: 'attach', Plate: 'attach', Grip: 'attach', Trigger: 'attach' }, hide: [] },
  rmp: { label: "RAMPARTER — Mythic engraved gold coil sniper", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'sniper', gcol: 0xff5a18, fcol: 0xff5a18, anchor: [-1096.5, -63.8], lt: [-646.0, -79.0], muzzle: [0, 0], sight: [-998.8, 153.0], auto: 0, flash: 3.0, mag: 5, rate: 1.3, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Shroud: 'upper', Receiver: 'upper', Optic: 'upper', Coils: 'upper', Frame: 'lower', Grip: 'lower', Trigger: 'lower', Magazine: 'lower', Plates: 'lower', Rear: 'lower', RecoilBolt: 'lower', LowRail: 'lower', Stock: 'attach', Muzzle: 'attach', Barrel: 'attach' }, hide: [] },
  rhg: { label: "RED HOT GUN — Mythic crimson sun-core rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'ar', gcol: 0xff6010, fcol: 0xff6010, anchor: [-756.0, -57.6], lt: [-432.0, -79.2], muzzle: [0, 0], sight: [-709.9, 89.3], auto: 1, flash: 2.2, mag: 30, rate: 0.085, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Receiver: 'upper', Rail: 'upper', Optic: 'upper', Rear: 'upper', Frame: 'lower', Grip: 'lower', Trigger: 'lower', Magazine: 'lower', Fore: 'lower', RecoilBolt: 'lower', Stock: 'attach', Muzzle: 'attach', Sleeve: 'attach', Under: 'attach' }, hide: [] },
  smr: { label: "SAINT MARCHING — Mythic rune-forged crossbow hand cannon", base: 'pistol', bd: 1, leg: 1, lfx: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0xffa030, fcol: 0xffa030, anchor: [-418.5, -63.0], muzzle: [0, 0], sight: [-315.0, 36.9], auto: 0, flash: 2.4, mag: 6, rate: 0.5, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Receiver: 'upper', Rear: 'upper', Window: 'upper', Frame: 'lower', Grip: 'lower', Trigger: 'lower', SpinCore: 'lower', RecoilBolt: 'lower', Bow: 'attach' }, hide: [] },
  sep: { label: "SIMON'S EARTH PIERCING LAUNCHER — Mythic drill-rocket drum launcher", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'launcher', gcol: 0xff7a18, fcol: 0xff7a18, anchor: [-757.5, -82.5], lt: [-390.0, -60.0], muzzle: [0, 0], sight: [-697.5, 165.0], auto: 0, flash: 3.4, mag: 6, rate: 0.9, mech: 'none', magAx: [1, 0, 0], magW: 0.258, carry: { GlowVentsDrum: 'SpinCore' }, parts: { SpinCore: 'mag', Trigger: 'trigger' }, groups: { Receiver: 'upper', Housing: 'upper', Frame: 'lower', Grip: 'lower', Trigger: 'lower', SpinCore: 'lower', RecoilBolt: 'lower', Stock: 'attach' }, hide: [] },
  smw: { label: "SOMETHING WONDERFUL — Mythic suppressed contract pistol", base: 'pistol', bd: 1, leg: 1, lfx: 1, cls: 'sidearm', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x6a38ff, fcol: 0x6a38ff, anchor: [-441.0, -75.6], muzzle: [0, 0], sight: [-424.4, 55.1], auto: 0, flash: 1.7, mag: 14, rate: 0.16, mech: 'none', parts: { Trigger: 'trigger', Magazine: 'mag' }, groups: { Receiver: 'upper', OpticLens: 'upper', Optic: 'upper', RecoilBolt: 'upper', Frame: 'upper', Grip: 'lower', Trigger: 'lower', Magazine: 'lower', Blade: 'lower', Muzzle: 'attach' }, hide: [] },
  sdr: { label: "SOULDRAINER — Mythic soul-fire revolver", base: 'pistol', bd: 1, leg: 1, lfx: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x18e080, fcol: 0x18e080, anchor: [-340.2, -19.0], muzzle: [0, 0], sight: [-293.2, 93.8], auto: 0, flash: 2.4, mag: 6, rate: 0.45, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Receiver: 'upper', OpticLens: 'upper', Optic: 'upper', RecoilBolt: 'upper', Frame: 'lower', Grip: 'lower', Trigger: 'lower', SpinCore: 'lower', Muzzle: 'attach', Fore: 'attach', SidePlate: 'attach' }, hide: [] },
  spd: { label: "SPEEDSTER — Mythic lightning machine pistol", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'smg', gcol: 0x18d4ec, fcol: 0x18d4ec, anchor: [-475.6, -43.2], lt: [-353.3, -80.0], muzzle: [0, 0], sight: [-450.8, 73.1], auto: 1, flash: 2.1, mag: 36, rate: 0.066, mech: 'none', parts: { Trigger: 'trigger', Magazine: 'mag' }, groups: { Receiver: 'upper', OpticLens: 'upper', Optic: 'upper', RecoilBolt: 'upper', Frame: 'lower', Grip: 'lower', Trigger: 'lower', Magazine: 'lower', Fore: 'lower', Stock: 'lower', Muzzle: 'attach' }, hide: [] },
  sgn: { label: "SUNGUN — Mythic caged-sun hand cannon", base: 'pistol', bd: 1, leg: 1, lfx: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0xff7a14, fcol: 0xff7a14, gcol2: 0xffd070, anchor: [-404.0, -46.0], muzzle: [0, 0], sight: [-341.7, 64.0], auto: 0, flash: 2.3, mag: 8, rate: 0.42, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Receiver: 'upper', OpticLens: 'upper', Optic: 'upper', RecoilBolt: 'upper', SunCore: 'upper', SpinCore: 'upper', Frame: 'upper', Grip: 'upper', Trigger: 'upper', Upper: 'lower', Muzzle: 'attach', Fore: 'attach' }, hide: [] },
  obr: { label: "ONE BARREL — Mythic single-shot breech revolver", base: 'pistol', bd: 1, leg: 1, lfx: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0xff8a2a, fcol: 0xff8a2a, anchor: [-298.0, -55.0], muzzle: [0, 0], sight: [-252.0, 30.0], auto: 0, flash: 1.4, mag: 1, rate: 0.9, mech: 'none', parts: { SpinCyl: 'cylinder', Mag: 'mag', Trigger: 'trigger' }, groups: { Barrels: 'upper', Frame: 'upper', RecoilHammer: 'upper', SpinCyl: 'lower', Mag: 'lower', Trigger: 'lower', Grip: 'attach' }, hide: [] },
  tmu: { label: "TIMES UP — Mythic chrono sidearm", base: 'pistol', bd: 1, leg: 1, lfx: 1, env: 0.85, f90: 0.09, pearl: 1, lux: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x22e8e0, fcol: 0x36f0ff, gcol2: 0xc4fffa, anchor: [-326.0, -112.0], muzzle: [0, 2], sight: [-392.0, 28.0], auto: 0, flash: 1.5, mag: 12, rate: 0.22, mech: 'none', magAx: [-0.33, 0, -0.94], magH: 0.05, carry: { GlowClock: 'RecoilSlide', Glow2Clock: 'RecoilSlide', OpticLensClock: 'RecoilSlide' }, parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Shell: 'upper', Engrave: 'upper', SpinCogAL: 'upper', SpinCogAR: 'upper', SpinCogBL: 'upper', SpinCogBR: 'upper', SpinCogCL: 'upper', SpinCogCR: 'upper', GlowCyan: 'upper', Glow2: 'upper', OpticGlass: 'upper', GlowClock: 'upper', Glow2Clock: 'upper', OpticLensClock: 'upper', Core: 'lower', Rail: 'lower', Mounts: 'lower', Light: 'lower', Loop: 'lower', Receiver: 'attach', RecoilSlide: 'attach', Grip: 'attach', Heel: 'attach', Mag: 'attach', Trigger: 'attach', Guard: 'attach' }, hide: [] },
  mbz: { label: "MOAR BOOLETZ — Mythic drum-fed auto shotgun", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'pump', gcol: 0xffa030, fcol: 0xffa030, anchor: [-693.0, -97.0], lt: [-397.0, -155.0], muzzle: [0, 0], sight: [-703.0, 63.0], auto: 1, flash: 2.6, mag: 32, rate: 0.2, mech: 'pump', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Barrels: 'upper', Handguard: 'upper', Receiver: 'upper', RecoilBolt: 'upper', Optic: 'upper', Clockwork: 'upper', Lower: 'lower', Mag: 'lower', SpinDrum: 'lower', Trigger: 'lower', Stock: 'attach' }, hide: [] },
  vld: { label: "VILE LEAD — Mythic viper belt-fed LMG", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'lmg', gcol: 0x30ff86, fcol: 0x30ff86, anchor: [-847.0, -106.0], lt: [-498.0, -98.0], muzzle: [0, 0], sight: [-672.0, 108.0], auto: 1, flash: 1.8, mag: 120, rate: 0.08, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Barrels: 'upper', Handguard: 'upper', Receiver: 'upper', RecoilBolt: 'upper', Optic: 'upper', Lower: 'lower', Mag: 'lower', SpinDrum: 'lower', Trigger: 'lower', Stock: 'attach' }, hide: [] },
  nhk: { label: "NIGHTHAWK — Mythic scoped .50 revolver", base: 'pistol', bd: 1, leg: 1, lfx: 1, env: 1.05, lux: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x38e0e8, gcol2: 0xc8fcff, gcol3: 0xff2030, fcol: 0x9ae8ff, anchor: [-366.0, -56.0], muzzle: [0, 0], sight: [-383.0, 43.2], auto: 0, flash: 1.8, mag: 6, rate: 0.55, mech: 'none', parts: { Trigger: 'trigger', Hammer: 'aux', Cylinder: 'cylinder' }, groups: { Barrel: 'upper', Under: 'upper', GlowCyan: 'upper', Glow2: 'upper', Glow3: 'upper', OpticGlass: 'upper', Clamp: 'lower', Controls: 'lower', Frame: 'lower', Trigger: 'lower', Hammer: 'lower', Grip: 'lower', Scope: 'attach', Cylinder: 'attach' }, hide: [] },
  cif: { label: "COMES IN THE FAMILY — Mythic gothic hand cannon", base: 'pistol', bd: 1, leg: 1, lfx: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0xff2a2a, fcol: 0xff2a2a, rk: 'swing', anchor: [-331.5, -48.0], muzzle: [0, 0], sight: [-304.5, 28.8], auto: 0, flash: 1.6, mag: 6, rate: 0.5, mech: 'none', parts: { SpinCyl: 'cylinder', Mag: 'mag', Trigger: 'trigger', Crane: 'crane' }, groups: { Barrels: 'upper', Frame: 'upper', RecoilHammer: 'upper', Optic: 'upper', SpinCyl: 'lower', Mag: 'lower', Trigger: 'lower', Crane: 'lower', Grip: 'attach' }, hide: [] },
  csw: { label: "CANT STOP WINNING — Mythic slot-machine hand cannon", base: 'pistol', bd: 1, leg: 1, lfx: 1, env: 1.1, lux: 1, gcol: 0xffc040, gcol3: 0xff3020, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, anchor: [-302.0, -56.0], muzzle: [0, 0], sight: [-272.0, 54.6], auto: 0, flash: 1.6, mag: 6, rate: 0.5, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, carry: { GlowNY1: 'Reel1', GlowNR1: 'Reel1', GlowNG1: 'Reel1', GlowNB1: 'Reel1', GlowNY2: 'Reel2', GlowNR2: 'Reel2', GlowNG2: 'Reel2', GlowNB2: 'Reel2', GlowNY3: 'Reel3', GlowNR3: 'Reel3', GlowNG3: 'Reel3', GlowNB3: 'Reel3' }, groups: { Barrel: 'upper', Hood: 'upper', Glow3: 'upper', GlowNY1: 'upper', GlowNR1: 'upper', GlowNG1: 'upper', GlowNB1: 'upper', GlowNY2: 'upper', GlowNR2: 'upper', GlowNG2: 'upper', GlowNB2: 'upper', GlowNY3: 'upper', GlowNR3: 'upper', GlowNG3: 'upper', GlowNB3: 'upper', RecoilHammer: 'lower', Block: 'lower', Reel1: 'lower', Reel2: 'lower', Reel3: 'lower', Mag: 'lower', Trigger: 'lower', Chassis: 'lower', Grip: 'attach' }, hide: [] },
  ckm: { label: "CACKLING KAMALA — Mythic hyena-skull heavy machine gun", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'lmg', anchor: [-878.0, -119.0], lt: [-448.0, -87.0], muzzle: [0, 0], sight: [-746.0, 91.0], auto: 1, flash: 1.8, mag: 100, rate: 0.075, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Barrels: 'upper', Skull: 'upper', Handguard: 'upper', Receiver: 'upper', RecoilJaw: 'upper', Optic: 'upper', Lower: 'lower', Mag: 'lower', SpinDrum: 'lower', Trigger: 'lower', Stock: 'attach' }, hide: [] },
  mlw: { label: "MALWARE — Mythic cyber-virus submachine gun", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'smg', gcol: 0x18ff6d, fcol: 0x18ff6d, anchor: [-426.0, -50.0], lt: [-258.0, -78.0], muzzle: [0, 0], sight: [-357.0, 84.0], auto: 1, flash: 1.4, mag: 36, rate: 0.065, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Muzzle: 'upper', SpinCage: 'upper', Shroud: 'upper', Receiver: 'upper', Optic: 'upper', RecoilHandle: 'upper', Lower: 'lower', Mag: 'lower', Trigger: 'lower', Stock: 'attach' }, hide: [] },
  gbl: { label: "GUNBLADE — Mythic sidearm / energy longsword hybrid", base: 'pistol', bd: 1, leg: 1, lfx: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x38e2ff, fcol: 0x38e2ff, anchor: [-197.5, -62.0], muzzle: [0, 0], sight: [-197.5, 12.3], auto: 0, flash: 1.6, mag: 12, rate: 0.3, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Barrels: 'upper', Shroud: 'upper', RecoilSlide: 'upper', RecoilHammer: 'upper', Linkage: 'upper', Frame: 'lower', Housing: 'lower', Trigger: 'lower', Mag: 'lower', Grip: 'attach', Blade: 'attach' }, hide: [] },
  cqc: { label: "CLOSE QUARTERS — Mythic revolving hand shotgun", base: 'shotgun', pistolClass: 1, bd: 1, leg: 1, lfx: 1, env: 1.05, lux: 1, cls: 'hcannon', gcol: 0xffa040, fcol: 0xffa030, anchor: [-372, -68], lt: [-100, -66], muzzle: [0, 0], sight: [-327.5, 27.8], auto: 0, flash: 2.0, mag: 8, rate: 0.55, rk: 'shells', mech: 'pump', parts: { RecoilPump: 'pump', Trigger: 'trigger' }, groups: { Muzzle: 'upper', Housing: 'upper', Spine: 'upper', PlasmaFire: 'upper', GlowCyan: 'upper', Frame: 'lower', Shotgun: 'lower', RecoilPump: 'lower', SpinCylinder: 'lower', RecoilHammer: 'lower', Trigger: 'lower', Grip: 'attach' }, hide: [] },
  bmx: { label: "BLOODY MASSACRE — bayonet hand cannon", base: 'pistol', bd: 1, leg: 1, lfx: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0xff1a24, fcol: 0xff1a24, anchor: [-350, -60], muzzle: [20, -1.5], sight: [-255, 68.8], auto: 0, flash: 1.8, mag: 6, rate: 0.6, mech: 'none', parts: { Trigger: 'trigger', Cylinder: 'cylinder' }, groups: { Shroud: 'upper', Rail: 'upper', Crown: 'upper', Knife: 'upper', Veins: 'upper', Frame: 'lower', Grip: 'lower', Trigger: 'lower', Cylinder: 'attach', Optic: 'attach', OpticGlass: 'attach', PlasmaVeins: 'attach', PlasmaRing: 'attach' }, carry: { PlasmaRing: 'Cylinder' }, hide: [] },
  bzg: { label: "BLAZING GATLER — Mythic hot-lead gatling", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'lmg', gcol: 0xff6a14, fcol: 0xff6a14, anchor: [-753.0, -104.0], lt: [-609.0, -113.0], muzzle: [0, 0], sight: [-788.0, 151.0], auto: 1, flash: 2.0, mag: 120, rate: 0.045, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { SpinBarrels: 'upper', Receiver: 'upper', SpinCore: 'upper', Optic: 'upper', Lower: 'lower', Fore: 'lower', Trigger: 'lower', Mag: 'lower', Stock: 'attach' }, hide: [] },
  srk: { label: "SHOOTIN RAWKET — Mythic micro-rocket revolver rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'marksman', gcol: 0xff7a1c, fcol: 0xff7a1c, anchor: [-787.0, -41.0], lt: [-356.0, -64.0], muzzle: [0, 0], sight: [-624.0, 69.0], auto: 0, flash: 2.2, mag: 6, rate: 0.5, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Barrel: 'upper', Shroud: 'upper', Bridge: 'upper', RecoilHammer: 'upper', GlowPorts: 'upper', GlowFiber: 'upper', Receiver: 'lower', Body: 'lower', Trigger: 'lower', Mag: 'lower', SpinDrum: 'lower', GlassDrum: 'lower', Fore: 'attach', Loop: 'attach', Stock: 'attach' }, hide: [] },
  bok: { label: "BEAM OF KELPA-67 — Mythic planetary-core beam rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'pulse', gcol: 0x50f0ff, fcol: 0x50f0ff, anchor: [-704.0, -107.0], lt: [-330.0, -73.0], muzzle: [0, 0], sight: [-697.0, 86.0], auto: 1, flash: 2.4, mag: 30, rate: 0.1, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Shroud: 'upper', Receiver: 'upper', Cage: 'upper', RecoilSleeve: 'upper', SpinRingRev: 'upper', Lower: 'lower', Trigger: 'lower', Mag: 'lower', Stock: 'attach' }, hide: [] },
  abc: { label: "ABSOLUTE COLD — Mythic cryo sniper", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'sniper', gcol: 0x7ff4ff, fcol: 0x7ff4ff, anchor: [-994.0, -130.0], lt: [-627.0, -85.0], muzzle: [0, 0], sight: [-904.0, 117.0], auto: 0, flash: 2.6, mag: 5, rate: 1.3, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Barrel: 'upper', Receiver: 'upper', Optic: 'upper', SpinCollar: 'upper', RecoilBolt: 'upper', Lower: 'lower', Trigger: 'lower', Mag: 'lower', Stock: 'attach' }, hide: [] },
  wnf: { label: "WONDERFOUL — A04-5 suppressed SMG", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.0, cls: 'smg', gcol: 0xffa040, fcol: 0xffb060, gcol2: 0xc87828, anchor: [-418.5, -52], lt: [-336, -88], muzzle: [0, 0], sight: [-355, 58.8], auto: 1, flash: 0.4, mag: 40, rate: 0.07, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Can: 'upper', Upper: 'upper', Optic: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Lower: 'lower', Trigger: 'lower', Mag: 'lower', Foregrip: 'attach', Stock: 'attach' }, hide: [] },
  vk3: { label: "VALKYRIE-32 — Valkyr Foundry heavy revolver", base: 'pistol', bd: 1, leg: 1, lfx: 1, env: 0.85, cls: 'hcannon', ltf: [-0.024, 0.2701, -0.032], pistolClass: 1, gcol: 0x30e8e0, fcol: 0x30e8e0, gcol2: 0xd8b060, anchor: [-436, -108], muzzle: [0, 0], sight: [-376, 42.6], auto: 0, flash: 2.0, mag: 6, rate: 0.55, mech: 'none', parts: { Drum: 'cylinder', Trigger: 'trigger' }, groups: { Barrel: 'upper', Shroud: 'upper', Under: 'upper', GlowCyan: 'upper', Frame: 'lower', Guard: 'lower', Trigger: 'lower', Grip: 'lower', Drum: 'attach', Torch: 'attach', Glow3: 'attach' }, hide: [] },
  upc: { label: "UPPER CLASS — plasma drum grenade launcher", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'launcher', gcol: 0xa060ff, fcol: 0xa060ff, gcol2: 0x5028c0, anchor: [-655, -92], lt: [-182, -118], muzzle: [0, 0], sight: [-459, 108], auto: 0, flash: 2.4, mag: 8, rate: 0.5, mech: 'none', magAx: [1, 0, 0], magW: 0.153, parts: { Drum: 'mag', Trigger: 'trigger' }, groups: { Barrel: 'upper', Shroud: 'upper', Receiver: 'upper', GlowCyan: 'upper', Frame: 'lower', Trigger: 'lower', Stock: 'lower', Yoke: 'lower', Drum: 'attach', Handle: 'attach', Optic: 'attach', Glow3: 'attach' }, hide: [] },
  ttr: { label: "TOTALLY TUBULAR ROCKET — First Timer JR-02", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.95, f90: 0.09, cls: 'launcher', gcol: 0x8acc30, fcol: 0x8acc30, gcol2: 0xf07018, gcol3: 0xb4ff60, anchor: [-535, -140], lt: [-185, -135], muzzle: [0, 0], sight: [-527, 75], auto: 0, flash: 2.6, mag: 1, rate: 0.8, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Barrel: 'upper', Shroud: 'upper', FrostTube: 'upper', GlowCyan: 'upper', Body: 'lower', Grip: 'lower', Trigger: 'lower', Stock: 'lower', Receiver: 'attach', FrostBody: 'attach', Optic: 'attach' }, hide: [] },
  tok: { label: "THE ONE THAT KNOCKS — Voidhawk Model IV", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.95, f90: 0.1, cls: 'launcher', gcol: 0xa050ff, fcol: 0xa050ff, gcol2: 0xc8a058, gcol3: 0xd49cff, anchor: [-470, -155], lt: [-176, -176], ltf: [0.022, 0, 0], muzzle: [0, 0], sight: [-608, 131], auto: 0, flash: 3.2, mag: 1, rate: 0.8, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Tube: 'upper', Shroud: 'upper', Chamber: 'upper', GlowCyan: 'upper', Frame: 'lower', Trigger: 'lower', Stock: 'lower', Fore: 'lower', Top: 'lower', Rear: 'attach', Case: 'attach', Optic: 'attach', Glow3: 'attach', OpticGlass: 'attach' }, hide: [] },
  tgm: { label: "TARGETMASTER — Voidfall Mark IX", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.0, cls: 'ar', gcol: 0xa050ff, fcol: 0xa050ff, gcol2: 0xc080ff, anchor: [-506, -110], lt: [-300, -80], muzzle: [0, 0], sight: [-447, 63.5], auto: 1, flash: 2.2, mag: 30, rate: 0.1, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Barrel: 'upper', Lamp: 'upper', Shell: 'upper', SideRail: 'upper', Core: 'upper', TopRail: 'upper', GlowCyan: 'upper', Glow2: 'upper', Receiver: 'lower', Optic: 'lower', Chassis: 'lower', Trigger: 'lower', Mag: 'lower', OpticGlass: 'lower', Frame: 'attach', Foregrip: 'attach', Grip: 'attach', Stock: 'attach', Butt: 'attach' }, hide: [] },
  sam: { label: "SMALL AND MIGHTY — Voidhawk crystal pistol", base: 'pistol', bd: 1, leg: 1, lfx: 1, env: 0.95, f90: 0.1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x9a50ff, fcol: 0x9a50ff, gcol2: 0xbd9a5a, gcol3: 0x30f0ee, anchor: [-236, -68], muzzle: [0, 0], sight: [-187.1, 36.5], auto: 0, flash: 1.8, mag: 8, rate: 0.7, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Comp: 'upper', Slide: 'upper', GlowCyan: 'upper', Frame: 'lower', Trigger: 'lower', Grip: 'lower', Optic: 'attach', Glow3: 'attach', OpticGlass: 'attach' }, hide: [] },
  skm: { label: "SKYMASTER — Aetherborn launcher", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.25, cls: 'launcher', gcol: 0x30f4f0, fcol: 0x30f4f0, gcol2: 0x40e8e0, anchor: [-560, -142], lt: [-304, -128], muzzle: [0, 0], sight: [-754, 60], auto: 0, flash: 3.0, mag: 1, rate: 0.8, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Muzzle: 'upper', Tube: 'upper', SideRail: 'upper', Keel: 'upper', Coupler: 'upper', Screen: 'upper', Spine: 'lower', Body: 'lower', Hoops: 'lower', GlowCyan: 'lower', OpticGlass: 'lower', Foregrip: 'attach', Grip: 'attach', Trigger: 'attach', Scope: 'attach' }, hide: [] },
  sho: { label: "SHINING ONE — Aurora Vanguard-7", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.95, f90: 0.09, irid: 1, cls: 'ar', gcol: 0x5cecff, fcol: 0x70f0ff, gcol2: 0xd2bd90, gcol3: 0xa47cff, anchor: [-574, -81], lt: [-214, -44], muzzle: [0, 0], sight: [-573, 62.6], auto: 1, flash: 1.6, mag: 30, rate: 10, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Front: 'upper', Shroud: 'upper', GlowCyan: 'upper', Glow3: 'upper', Lower: 'lower', Trigger: 'lower', Mag: 'lower', Grip: 'lower', Stock: 'attach' }, hide: [] },
  rfd: { label: "ROOKIE'S FIRST DEFENDER — Crime-Killer HK-44", base: 'pistol', bd: 1, leg: 1, lfx: 1, cls: 'hcannon', env: 0.95, f90: 0.1, ltf: [-0.0130, 0.2701, -0.0491], pistolClass: 1, gcol: 0x30e8f8, fcol: 0x30e8f8, gcol2: 0x1e2a48, gcol3: 0xff5050, anchor: [-220, -65], muzzle: [0, 0], sight: [-217, 17.5], auto: 0, flash: 1.4, mag: 12, rate: 0.5, mech: 'none', parts: { Trigger: 'trigger', Magazine: 'mag' }, groups: { Slide: 'upper', Cell: 'upper', GlowCyan: 'upper', Glow3: 'upper', Frame: 'lower', Trigger: 'lower', Light: 'lower', Grip: 'attach', Magazine: 'attach' }, hide: [] },
  rk3: { label: "ROCKET III — Celestial Forge launcher", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.95, f90: 0.1, cls: 'launcher', gcol: 0xa050ff, fcol: 0xa050ff, gcol2: 0x9a96b8, gcol3: 0x30f0e0, anchor: [-625, -165], lt: [-350, -150], ltf: [0.022, 0, 0], muzzle: [0, 0], sight: [-680, 146], auto: 0, flash: 3.0, mag: 1, rate: 0.8, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Tube: 'upper', Top: 'upper', GlowCyan: 'upper', Glow3: 'upper', Lower: 'lower', Trigger: 'lower', Module: 'lower', Grips: 'lower', Rear: 'attach', Optic: 'attach' }, hide: [] },
  rew: { label: "READ EM N WEEP — Aegis-6 energy revolver", base: 'pistol', bd: 1, leg: 1, lfx: 1, env: 0.95, f90: 0.1, cls: 'hcannon', ltf: [-0.0130, 0.2701, -0.0491], pistolClass: 1, gcol: 0x30f0e8, fcol: 0x30f0e8, gcol2: 0x5a3a8a, anchor: [-357, -92], muzzle: [0, 0], sight: [-262, 40], auto: 0, flash: 0.7, mag: 6, rate: 0.9, mech: 'none', parts: { Hammer: 'aux', Cylinder: 'cylinder', Trigger: 'trigger' }, groups: { Barrel: 'upper', GlowCyan: 'upper', Frame: 'lower', Trigger: 'lower', Hammer: 'lower', Grip: 'lower', Cylinder: 'attach', Optic: 'attach', OpticGlass: 'attach' }, hide: [] },
  rat: { label: "RATGUN — engraved rat-pack pistol", base: 'pistol', bd: 1, leg: 1, lfx: 1, env: 0.95, f90: 0.1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x30f0ff, fcol: 0x30f0ff, gcol2: 0xa88a58, anchor: [-288, -80], muzzle: [13, 0], sight: [-265, 57], auto: 0, flash: 0.7, mag: 8, rate: 1.0, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Slide: 'upper', Rats: 'upper', Skull: 'upper', GlowCyan: 'upper', Frame: 'lower', Guard: 'lower', Trigger: 'lower', Muzzle: 'lower', Grip: 'attach', Optic: 'attach', OpticGlass: 'attach' }, hide: [] },
  rsh: { label: "RADICAL SHOTTY — JR-01 First Timer", base: 'shotgun', bd: 1, leg: 1, lfx: 1, cls: 'pump', env: 0.95, f90: 0.09, gcol: 0xb4ff60, fcol: 0x40f0ff, gcol2: 0x8acc28, anchor: [-583, -85], lt: [-300, -92], muzzle: [0, 0], sight: [-498, 41], auto: 0, flash: 1.8, mag: 6, rate: 1.4, mech: 'pump', carry: { FrostPump: 'Pump' }, parts: { Pump: 'pump', Trigger: 'trigger' }, groups: { Barrel: 'upper', Shroud: 'upper', Pump: 'upper', GlowCyan: 'upper', Receiver: 'lower', Lower: 'lower', Trigger: 'lower', Stock: 'attach', FrostCase: 'attach', FrostPump: 'attach' }, hide: [] },
  pru: { label: "PROPER USE — Vulcan IV launcher", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.15, pearl: 1, cls: 'launcher', gcol: 0xa84cff, fcol: 0xb060ff, gcol2: 0xb060ff, anchor: [-733, -158], lt: [-402, -160], muzzle: [0, 0], sight: [-655, 118.6], auto: 0, flash: 2.8, mag: 1, rate: 0.8, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Muzzle: 'upper', Tube: 'upper', Barrel: 'upper', Cover: 'upper', Rail: 'lower', Sight: 'lower', Struts: 'lower', Keel: 'lower', GlowCyan: 'lower', Trigger: 'lower', Foregrip: 'attach', Box: 'attach', Receiver: 'attach', Spine: 'attach', Grip: 'attach', OpticGlass: 'attach' }, hide: [] },
  phm: { label: "PREMUIM HAMMER — Solaris-G7 hand cannon", base: 'pistol', bd: 1, leg: 1, lfx: 1, env: 0.85, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0xa040ff, fcol: 0xb060ff, gcol2: 0xb050ff, steady2: 1, anchor: [-494.5, -32.0], muzzle: [4, 0], sight: [-441, 66.6], auto: 0, flash: 1.6, mag: 6, rate: 2, mech: 'revolver', chambers: 8, parts: { Cylinder: 'cylinder', Trigger: 'trigger' }, carry: { Glow2: 'Cylinder' }, groups: { Shroud: 'upper', Rib: 'upper', Cheek: 'upper', Lower: 'lower', Coil: 'lower', Frame: 'lower', GlowCyan: 'lower', Cylinder: 'attach', Trigger: 'attach', Grip: 'attach', Glow2: 'attach' }, hide: [] },
  prd: { magGR: 0.14, label: "PRECISION DEFINED — holo-screen plasma marksman", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.7, cls: 'marksman', gcol: 0x9040ff, fcol: 0xa050ff, gcol2: 0xb070ff, gcol3: 0xb888ff, shell: 0x9a70f0, anchor: [-775, -84], lt: [-420, -55], muzzle: [0, 0], sight: [-588, 137], auto: 0, flash: 1.4, mag: 10, rate: 2.5, mech: 'none', parts: { Trigger: 'trigger', Magazine: 'mag' }, carry: { Glow2: 'Magazine' }, groups: { Suppressor: 'upper', Barrel: 'upper', Handguard: 'upper', Pod: 'upper', Fore: 'upper', Bipod: 'upper', GlowCyan: 'upper', Housing: 'lower', Upper: 'lower', Optic: 'lower', Bolt: 'lower', Glow3: 'lower', OpticGlass: 'lower', GlassTubes: 'lower', Frame: 'attach', Stock: 'attach', Magazine: 'attach', Trigger: 'attach', Glow2: 'attach' }, hide: [] },
  pdw: { label: "PORTABLE DEFENSE WEAPON — plasma core pistol", base: 'pistol', bd: 1, leg: 1, lfx: 1, env: 0.82, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0xa860ff, fcol: 0xb070ff, gcol2: 0x60ff90, gcol3: 0xb888ff, shell: 0x9a70f0, anchor: [-262, -92], muzzle: [0, 0], sight: [-272, 33], auto: 0, flash: 1.0, mag: 14, rate: 4, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Shroud: 'upper', Barrel: 'upper', Rail: 'upper', GlowCyan: 'upper', Glow3: 'upper', Glow3b: 'upper', Receiver: 'lower', Core: 'lower', Glow2: 'lower', GlassTubes: 'lower', Frame: 'attach', Grip: 'attach', Trigger: 'attach' }, hide: [] },
  ptb: { label: "POINT BLANK — Crimson Vanguard pump shotgun", base: 'shotgun', bd: 1, leg: 1, lfx: 1, env: 0.95, cls: 'pump', gcol: 0x30f0e0, fcol: 0x30f0e0, gcol2: 0x9a50ff, gcol3: 0x30f0e0, anchor: [-536, -120], lt: [-190, -88], muzzle: [0, 0], sight: [-546, 58], auto: 0, flash: 1.8, mag: 6, rate: 1.4, mech: 'pump', carry: { Glow3: 'Pump' }, parts: { Pump: 'pump', Trigger: 'trigger' }, groups: { Slide: 'upper', Shroud: 'upper', Tube: 'upper', GlowCyan: 'upper', Receiver: 'lower', Frame: 'lower', Optic: 'lower', Pump: 'lower', Glow3: 'lower', Glow2: 'lower', OpticGlass: 'lower', Grip: 'attach', Trigger: 'attach', Stock: 'attach' }, hide: [] },
  ptl: { label: "PLATINUM LASER — Voidstrider bullpup laser", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.82, cls: 'ar', gcol: 0xb060ff, fcol: 0xb060ff, gcol2: 0x50f4f8, gcol3: 0xc070ff, shell: 0xb890ff, shellA: 0.22, anchor: [-655, -215], lt: [-330, -135], muzzle: [0, 0], sight: [-655, 83], auto: 1, flash: 1.6, mag: 30, rate: 9, mech: 'none', carry: { GlassTubes: 'Magazine', Glow3: 'Magazine' }, parts: { Magazine: 'mag', Trigger: 'trigger' }, groups: { Front: 'upper', Nose: 'upper', Barrel: 'upper', Torch: 'upper', Frame: 'upper', Receiver: 'lower', Cables: 'lower', Stock: 'lower', Optic: 'lower', GlowCyan: 'lower', Glow2: 'lower', OpticGlass: 'lower', Magazine: 'attach', Grip: 'attach', Trigger: 'attach', GlassTubes: 'attach', Glow3: 'attach' }, hide: [] },
  pkp: { label: "PACKIN PISTUL — winged energy pistol", base: 'pistol', pistolClass: 1, bd: 1, leg: 1, lfx: 1, env: 0.72, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], gcol: 0x30f0e0, fcol: 0x30f0e0, anchor: [-235, -85], muzzle: [0, 0], sight: [-268, 49.5], auto: 0, flash: .9, mag: 12, rate: 3, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Muzzle: 'upper', Collar: 'upper', Slide: 'upper', Pods: 'upper', Shell: 'lower', Plate: 'lower', GlowCyan: 'lower', Frame: 'attach', Trigger: 'attach', Grip: 'attach' }, hide: [] },
  otb: { label: "ONE OF THE BEST — void pump shotgun", base: 'shotgun', bd: 1, leg: 1, lfx: 1, env: 0.8, cls: 'pump', gcol: 0xa044ff, fcol: 0xb060ff, gcol2: 0x50f4f8, gcol3: 0xe6bcff, anchor: [-640, -110], lt: [-230, -95], muzzle: [0, 0], sight: [-525, 55], auto: 0, flash: 1.8, mag: 8, rate: 1.4, mech: 'pump', parts: { Pump: 'pump', Trigger: 'trigger' }, groups: { Barrel: 'upper', Shroud: 'upper', Rib: 'upper', Cover: 'upper', OpticGlass: 'upper', Magtube: 'lower', Collar: 'lower', Receiver: 'lower', Lower: 'lower', Trigger: 'lower', Optic: 'lower', GlowCyan: 'lower', Glow2: 'lower', Glow3: 'lower', Pump: 'attach', Grip: 'attach' }, hide: [] },
  nmg: { label: "NO MANS GUN — gryphon PDW", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.85, cls: 'smg', gcol: 0x30f0e0, fcol: 0x30f0e0, gcol2: 0xc8a868, anchor: [-413, -108], lt: [-116, -48], muzzle: [0, 0], sight: [-362, 83.8], auto: 1, flash: 1.0, mag: 36, rate: 12, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Barrel: 'upper', Rail: 'upper', Block: 'upper', Upper: 'upper', Sights: 'upper', Panel: 'lower', Nose: 'lower', Frame: 'lower', Trigger: 'lower', Rear: 'lower', GlowCyan: 'lower', Hinge: 'attach', Stock: 'attach', Grip: 'attach', Mag: 'attach' }, hide: [] },
  nob: { label: "NIGHT OPS BLASTER RIFLE — JR-03 bullpup blaster", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.6, cls: 'ar', gcol: 0x30a8ff, fcol: 0x48b8ff, gcol2: 0x40ff70, gcol3: 0xffb020, shell: 0x1f8cff, shellA: 0.26, anchor: [-577, -172], lt: [-255, -94], muzzle: [1, 0], sight: [-565, 74], auto: 0.09, flash: 0.9, mag: 30, rate: 0.09, mech: 'none', parts: { Trigger: 'trigger', Magazine: 'mag' }, groups: { Shroud: 'upper', Barrel: 'upper', Cover: 'upper', Gearbox: 'upper', Sight: 'upper', GlowCyan: 'upper', Glow2: 'upper', Glow3: 'upper', GlassTubes: 'upper', OpticGlass: 'upper', Frame: 'lower', Foregrip: 'lower', Grip: 'lower', Trigger: 'lower', Magazine: 'lower', Housing: 'attach', Tube: 'attach', Stock: 'attach' }, hide: [] },
  mmv: { label: "MARKSMAN'S MOST VALUABLE — crimson DMR", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.1, cls: 'marksman', gcol: 0xa060ff, fcol: 0xa060ff, gcol2: 0x30e8f0, anchor: [-828, -82], lt: [-560, -50], muzzle: [0, 0], sight: [-787, 86], auto: 0, flash: 2.0, mag: 10, rate: 4, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, carry: { Glow2: 'Mag', GlassTubes: 'Mag' }, groups: { Suppressor: 'upper', Barrel: 'upper', Shroud: 'upper', Rail: 'upper', Scope: 'upper', OpticGlass: 'upper', Chassis: 'lower', Receiver: 'lower', Action: 'lower', Lines: 'lower', Guard: 'lower', Trigger: 'lower', GlowCyan: 'lower', GlowAlt: 'lower', Glow2: 'lower', GlassTubes: 'lower', Stock: 'attach', Grip: 'attach', Mag: 'attach' }, hide: [] },
  mtd: { label: "MARCHING TO DAETH — chrono SMG", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.15, cls: 'smg', gcol: 0x30f0e0, fcol: 0x30f0e0, gcol2: 0x50f4f8, anchor: [-350, -60], lt: [-150, -72], muzzle: [0, 0], sight: [-295, 65.6], auto: 1, flash: 0.9, mag: 40, rate: 13, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, carry: { Glow2: 'Mag', GlassTubes: 'Mag' }, groups: { Muzzle: 'upper', Block: 'upper', Upper: 'upper', Sights: 'upper', Torch: 'upper', Works: 'upper', Receiver: 'lower', Plate: 'lower', Guard: 'lower', Trigger: 'lower', Grip: 'lower', Foregrip: 'lower', GlowCyan: 'lower', Glow2: 'lower', GlassTubes: 'lower', Mag: 'attach', Stock: 'attach' }, hide: [] },
  mgj: { label: "MAGNETIC JOY — drum pump shotgun", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.0, cls: 'pump', gcol: 0x30f0e0, fcol: 0x30f0e0, gcol2: 0xd8a890, anchor: [-718, -88], lt: [-280, -62], muzzle: [0, 0], sight: [-617, 55], auto: 0, flash: 1.6, mag: 20, rate: 2, mech: 'pump', parts: { Pump: 'pump', Drum: 'mag', Trigger: 'trigger' }, pumpT: 0.075, carry: { Glow2: 'Drum' }, magW: 0.15, magH: 0.16, groups: { Brake: 'upper', Barrel: 'upper', Receiver: 'upper', Shell: 'upper', Sights: 'upper', Pump: 'lower', Drum: 'lower', Mount: 'lower', Grip: 'lower', Guard: 'lower', Trigger: 'lower', GlowCyan: 'lower', Glow2: 'lower', Stock: 'attach', Cheek: 'attach' }, hide: [] },
  mgm: { label: "MAGIC MISSILE — arcane shoulder rocket launcher", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.0, cls: 'launcher', gcol: 0x9a4aff, fcol: 0x9a4aff, gcol2: 0xd8b860, anchor: [-466, -122], lt: [-226, -106], muzzle: [0, -5], sight: [-360, 70], auto: 0, flash: 2.0, mag: 4, rate: 0.9, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Blade: 'upper', Fin: 'upper', Front: 'upper', Shield: 'upper', GlowCyan: 'upper', Glow2: 'upper', Keel: 'lower', Grip: 'lower', Trigger: 'lower', Fore: 'lower', Body: 'attach', Chamber: 'attach', Collar: 'attach', Tube: 'attach' }, hide: [] },
  lkc: { label: "LEKTRIC C1T1 — star reactor arc rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.0, cls: 'ar', gcol: 0x2ef0ea, fcol: 0x30f0e0, gcol2: 0x0c9ca0, anchor: [-672, -62], lt: [-330, -80], muzzle: [0, -1], sight: [-492, 122], auto: 1, flash: 1.2, mag: 28, rate: 9, mech: 'none', parts: { Trigger: 'trigger', Magazine: 'mag' }, groups: { Silver: 'upper', Cowl: 'upper', Claws: 'upper', Emitter: 'upper', Optic: 'upper', GlowCyan: 'upper', Glow2: 'upper', OpticGlass: 'upper', Receiver: 'lower', Reactor: 'lower', Foregrip: 'lower', Frame: 'lower', Trigger: 'lower', Stock: 'attach', Magazine: 'attach' }, hide: [] },
  lbt: { label: "LASER BLASTA — pearl coil laser rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.0, cls: 'ar', gcol: 0x2af0d4, fcol: 0x30f0d0, gcol2: 0x12a894, anchor: [-778, -92], lt: [-300, -71], muzzle: [0, -1], sight: [-667.3, 98], auto: 1, flash: 1.2, mag: 24, rate: 8, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Barrel: 'upper', Rails: 'upper', Receiver: 'upper', GlowCyan: 'upper', Glow2: 'upper', OpticGlass: 'upper', Hull: 'lower', Lower: 'lower', Trigger: 'lower', Grip: 'lower', Leg: 'lower', Foot: 'lower', Hood: 'attach', Shell: 'attach', Stock: 'attach', Butt: 'attach', Sight: 'attach' }, hide: [] },
  kgp: { label: "KINGSMAN PORTABLE — void over-under cannon", base: 'pistol', bd: 1, leg: 1, lfx: 1, env: 1.0, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0xb060ff, fcol: 0x9a4aff, gcol2: 0x30f0e0, gcol3: 0xb060ff, anchor: [-624, -88], muzzle: [0, 0], sight: [-489, 100], auto: 0, flash: 1.5, mag: 6, rate: 0.5, mech: 'none', carry: { Glow3: 'Cylinder' }, parts: { Trigger: 'trigger', Hammer: 'aux', Cylinder: 'cylinder' }, groups: { Tube: 'upper', Slab: 'upper', Rail: 'upper', Under: 'upper', Optic: 'upper', GlowCyan: 'upper', Glow2: 'upper', Glow3: 'upper', OpticGlass: 'upper', Frame: 'lower', Trigger: 'lower', Hammer: 'lower', Grip: 'lower', Cylinder: 'attach', Canister: 'attach' }, hide: [] },
  jsm: { label: "JERUSULEM — chameleon skeletal PDW", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.95, cls: 'smg', gcol: 0x30f0e0, fcol: 0x30f0e0, gcol2: 0xc8a058, anchor: [-364, -84], lt: [-200, -112], muzzle: [0, 0], sight: [-330, 96], auto: 1, flash: 0.9, mag: 30, rate: 13, mech: 'none', parts: { Trigger: 'trigger', Magazine: 'mag' }, groups: { Barrel: 'upper', Front: 'upper', Shell: 'upper', Core: 'upper', Sight: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', Frame: 'lower', Grip: 'lower', Insert: 'lower', Trigger: 'lower', Magazine: 'lower', Pad: 'attach' }, hide: [] },
  jkg: { label: "JACKKER GUN — navy & gold carbine", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.95, cls: 'ar', gcol: 0x30e8e0, fcol: 0x30e8e0, gcol2: 0x108c94, anchor: [-582, -88], lt: [-255, -44], muzzle: [0, 0], sight: [-599, 82], auto: 1, flash: 1.0, mag: 30, rate: 10, mech: 'none', parts: { Trigger: 'trigger', Magazine: 'mag' }, groups: { Barrel: 'upper', Gas: 'upper', Rails: 'upper', Handguard: 'upper', GlowCyan: 'upper', Glow2: 'upper', OpticGlass: 'upper', Optic: 'upper', Receiver: 'lower', Lower: 'lower', Grip: 'lower', Trigger: 'lower', Magazine: 'lower', Endplate: 'attach', Stock: 'attach' }, hide: [] },
  imc: { label: "IMPROVISED COUNTERMEASURES — cobalt crystal SMG", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.95, cls: 'smg', gcol: 0x38ecdc, fcol: 0x38ecdc, gcol2: 0xb060ff, anchor: [-388, -112], lt: [-262, -112], muzzle: [0, 0], sight: [-337, 81], auto: 1, flash: 0.8, mag: 32, rate: 0.085, mech: 'none', parts: { Trigger: 'trigger', Magazine: 'mag' }, groups: { Barrel: 'upper', Frame: 'upper', Body: 'upper', GlowCyan: 'upper', Glow2: 'upper', OpticGlass: 'upper', Sight: 'upper', Receiver: 'lower', Grip: 'lower', Lower: 'lower', Trigger: 'lower', Magazine: 'lower', Stock: 'attach', Pod: 'attach', Foregrip: 'attach' }, hide: [] },
  hgg: { label: "HIGH GRADE GRADUATE — teal & violet bullpup marksman", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.0, cls: 'marksman', gcol: 0x30f0d8, fcol: 0x30f0d8, gcol2: 0x30f060, anchor: [-588, -76], lt: [-240, -30], muzzle: [0, 0], sight: [-566, 58], auto: 0, flash: 1.4, mag: 12, rate: 0.3, mech: 'none', parts: { Trigger: 'trigger', Magazine: 'mag' }, groups: { Barrel: 'upper', Guard: 'upper', Core: 'upper', GlowCyan: 'upper', Glow2: 'upper', OpticGlass: 'upper', Scope: 'upper', Receiver: 'lower', Grip: 'lower', Lower: 'lower', Trigger: 'lower', Magazine: 'lower', Stock: 'attach', Cheek: 'attach' }, hide: [] },
  gti: { label: "GIGANTIC IRON — blued long hand cannon", base: 'pistol', bd: 1, leg: 1, lfx: 1, env: 1.0, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x30f0e0, fcol: 0x30f0e0, gcol2: 0x40fff0, gcol3: 0x30f0e0, anchor: [-372, -72], muzzle: [0, 0], sight: [-304, 66.5], auto: 0, flash: 1.5, mag: 6, rate: 0.5, mech: 'none', carry: { Glow3: 'Cylinder' }, parts: { Trigger: 'trigger', Hammer: 'aux', Cylinder: 'cylinder' }, groups: { Barrel: 'upper', Rail: 'upper', Shroud: 'upper', GlowCyan: 'upper', Glow2: 'upper', OpticGlass: 'upper', Sight: 'upper', Chin: 'lower', Crane: 'lower', Frame: 'lower', Trigger: 'lower', Hammer: 'lower', Cylinder: 'attach', Glow3: 'attach', Grip: 'attach', Base: 'attach' }, hide: [] },
  gdn: { label: "GENEROUS DONATOR — violet & gold void revolver", base: 'pistol', bd: 1, leg: 1, lfx: 1, env: 1.0, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x9a40ff, fcol: 0xa040ff, gcol2: 0x30f0e0, gcol3: 0xe070ff, shell: 0x8a60ff, shellA: 0.2, anchor: [-361, -86], muzzle: [0, 0], sight: [-267, 34.4], auto: 0, flash: 1.4, mag: 6, rate: 0.45, mech: 'none', carry: { GlassTubes: 'Cylinder', Glow3: 'Cylinder' }, parts: { Trigger: 'trigger', Hammer: 'aux', Cylinder: 'cylinder' }, groups: { Barrel: 'upper', Shroud: 'upper', Lug: 'upper', GlowCyan: 'upper', Glow2: 'upper', OpticGlass: 'upper', GlassTubes: 'upper', Sight: 'upper', Frame: 'lower', Backplate: 'lower', Lower: 'lower', Trigger: 'lower', Hammer: 'lower', Crane: 'lower', Cylinder: 'attach', Glow3: 'attach', Grip: 'attach' }, hide: [] },
  fou: { label: "FINEST OF USES — pearl & rose-gold energy rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.0, cls: 'ar', gcol: 0x40f0ff, fcol: 0x40f0ff, gcol2: 0xc8968a, shell: 0xb8a0f0, shellA: 0.24, anchor: [-592, -108], lt: [-270, -76], muzzle: [0, 0], sight: [-491, 95.0], auto: 1, flash: 0.8, mag: 30, rate: 0.09, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Barrel: 'upper', Hood: 'upper', Nose: 'upper', Blade: 'upper', Rail: 'upper', GlowCyan: 'upper', OpticGlass: 'upper', GlassTubes: 'upper', Receiver: 'lower', Frame: 'lower', Trigger: 'lower', Foregrip: 'lower', Sight: 'lower', Mag: 'attach', Stock: 'attach' }, hide: [] },
  ftl: { label: "FINE TOOLED — engraved teal & brass SMG", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.95, cls: 'smg', gcol: 0x40f0e8, fcol: 0x30f0ff, gcol2: 0x80ffe0, shell: 0x9fe8e4, shellA: 0.2, ltf: [-0.010, 0, 0], anchor: [-342, -120], lt: [-172, -112], muzzle: [0, 0], sight: [-272, 90.8], auto: 1, flash: 0.5, mag: 32, rate: 0.07, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Barrel: 'upper', Shroud: 'upper', Rail: 'upper', Receiver: 'upper', GlowCyan: 'upper', Glow2: 'upper', OpticGlass: 'upper', GlassTubes: 'upper', Pod: 'lower', Scope: 'lower', Foregrip: 'lower', Trigger: 'lower', Guard: 'lower', Grip: 'attach', Mag: 'attach', Stock: 'attach', Strap: 'attach' }, hide: [] },
  fcb: { label: "FACE BLASTER — plasma pump shotgun", base: 'shotgun', bd: 1, leg: 1, lfx: 1, env: 0.6, cls: 'pump', gcol: 0x7a2cff, fcol: 0x9a40ff, gcol2: 0xeab0ff, gcol3: 0xffa030, anchor: [-655, -115], lt: [-190, -86], muzzle: [2, 0], sight: [-596, 39.8], auto: 0, flash: 2.4, mag: 6, rate: 1.0, mech: 'pump', pumpT: 0.05, parts: { Trigger: 'trigger', Pump: 'pump' }, groups: { Shroud: 'upper', Barrel: 'upper', Upper: 'upper', Sight: 'upper', GlowCyan: 'upper', Glow2: 'upper', Glow3: 'upper', Lower: 'lower', Bolt: 'lower', Grip: 'lower', Trigger: 'lower', Pump: 'lower', MagTube: 'lower', Collar: 'attach', Stock: 'attach' }, hide: [] },
  dkh: { label: "DUCK HUNTA — rope-lashed twin-bore hunting rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.7, cls: 'sniper', gcol: 0xff4020, fcol: 0xff4020, gcol2: 0xffa060, anchor: [-1112, -96], lt: [-770, -70], muzzle: [0, 0], sight: [-1048, 106.6], auto: 0, flash: 1.6, mag: 5, rate: 1.1, mech: 'none', parts: { Trigger: 'trigger', Bolt: 'bolt', Mag: 'mag' }, groups: { Barrel: 'upper', Wood: 'upper', Trinkets: 'upper', Scope: 'upper', GlowCyan: 'upper', Receiver: 'lower', Bolt: 'lower', Trigger: 'lower', Grip: 'lower', Mag: 'lower', Wraps: 'attach', Stock: 'attach' }, hide: [] },
  ddo: { label: "DIDDLY DOO — violet-coil bullpup plasma rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.6, cls: 'ar', gcol: 0x8a30ff, fcol: 0xa040ff, gcol2: 0xe0a8ff, anchor: [-645, -112], lt: [-300, -41], muzzle: [1, 0], sight: [-625, 89], auto: 1, flash: 1.2, mag: 30, rate: 0.095, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Barrel: 'upper', Shell: 'upper', Reactor: 'upper', Sight: 'upper', GlowCyan: 'upper', Glow2: 'upper', Receiver: 'lower', Coil: 'lower', Foregrip: 'lower', Guard: 'lower', Trigger: 'lower', Grip: 'lower', Carbon: 'attach', Mag: 'attach', Stock: 'attach' }, hide: [] },
  dgm: { label: "DAD GUM — pearl & bronze plasma hand cannon", base: 'pistol', bd: 1, leg: 1, lfx: 1, env: 0.6, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x9a40ff, fcol: 0xa040ff, gcol2: 0xecd8ff, anchor: [-388, -62], muzzle: [1, 0], sight: [-343, 46.2], auto: 0, flash: 2.2, mag: 6, rate: 0.42, mech: 'none', parts: { Trigger: 'trigger', Hammer: 'aux' }, groups: { Barrel: 'upper', Shroud: 'upper', Rib: 'upper', Sights: 'upper', GlowCyan: 'upper', Glow2: 'upper', Frame: 'lower', Guard: 'lower', Trigger: 'lower', Hammer: 'lower', Grip: 'lower', Cylinder: 'attach', CoilBox: 'attach' }, hide: [] },
  cnb: { label: "CANNONBLASTER — violet-gold plasma chamber shotgun", base: 'shotgun', bd: 1, leg: 1, lfx: 1, env: 0.6, cls: 'pump', gcol: 0x08d8d4, fcol: 0x30f0e8, gcol2: 0x70fff6, anchor: [-690, -140], lt: [-290, -118], muzzle: [2, 0], sight: [-572, 36], auto: 0, flash: 2.8, mag: 6, rate: 1.2, mech: 'pump', pumpT: 0.05, parts: { Trigger: 'trigger', Pump: 'pump' }, groups: { Housing: 'upper', Body: 'upper', GlowCyan: 'upper', Glow2: 'upper', Receiver: 'lower', Grip: 'lower', Trigger: 'lower', Pump: 'lower', Shells: 'lower', Chamber: 'attach', Stock: 'attach' }, hide: [] },
  brb: { label: "BREACHER BLASTER — violet-core engraved pump shotgun", base: 'shotgun', bd: 1, leg: 1, lfx: 1, env: 0.6, cls: 'pump', gcol: 0x7a18f0, fcol: 0xb050ff, gcol2: 0xd88cff, anchor: [-640, -100], lt: [-250, -62], muzzle: [0, 0], sight: [-613, 33], auto: 0, flash: 2.6, mag: 8, rate: 1.0, mech: 'pump', pumpT: 0.036, parts: { Trigger: 'trigger', Pump: 'pump' }, groups: { Muzzle: 'upper', Shroud: 'upper', Body: 'upper', GlowCyan: 'upper', Glow2: 'upper', Receiver: 'lower', Grip: 'lower', Trigger: 'lower', Pump: 'lower', MagTube: 'attach', Stock: 'attach', GlassTubes: 'attach' }, hide: [] },
  bdl: { label: "BOOMDILE — croc-jaw scrap grenade launcher", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'launcher', gcol: 0xff7a20, fcol: 0xff7a20, gcol2: 0x7aff50, env: 0.5, magAx: [0, 0, -1], magH: 0.117, anchor: [-746, -128], lt: [-262, -150], muzzle: [22, 0], sight: [-636, 142], auto: 0, flash: 0.9, mag: 7, rate: 0.75, mech: 'none', parts: { Trigger: 'trigger', Drum: 'mag' }, groups: { Muzzle: 'upper', Body: 'upper', Shroud: 'upper', GlowCyan: 'upper', GlowAlt: 'upper', Rope: 'lower', Straps: 'lower', Tags: 'lower', Caps: 'lower', Forend: 'lower', Grip: 'lower', Trigger: 'lower', Drum: 'attach', Rear: 'attach', Stock: 'attach', Sight: 'attach', OpticGlass: 'attach' }, hide: [] },
  bkc: { label: "BLACK CLANKER — cyan-drum combat shotgun", base: 'shotgun', bd: 1, leg: 1, lfx: 1, cls: 'pump', gcol: 0x30f0e0, fcol: 0x30f0e0, gcol2: 0x40d8ff, env: 0.7, rk: 'shells', anchor: [-657.3, -126.7], lt: [-328.9, -85.0], muzzle: [0, 0], sight: [-583, 54], auto: 0, flash: 1.0, mag: 12, rate: 1.1, mech: 'pump', parts: { Trigger: 'trigger', Pump: 'pump', Drum: 'cylinder' }, carry: { GlowAlt: 'Drum', GlassTubes: 'Drum' }, groups: { Shroud: 'upper', Barrel: 'upper', Cowl: 'upper', FSight: 'upper', GlowCyan: 'upper', GlowAlt: 'upper', Tube: 'lower', Pump: 'lower', Receiver: 'lower', Drum: 'lower', Trigger: 'lower', Optic: 'attach', Grip: 'attach', Stock: 'attach', OpticGlass: 'attach', GlassTubes: 'attach' }, hide: [] },
  bab: { label: "BIG AZZ BUSTA! — engraved royal-blue rocket launcher", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'launcher', gcol: 0xff9a30, fcol: 0xff9a30, gcol2: 0xff6a20, anchor: [-585.3, -156.7], lt: [-317, -135], muzzle: [0, 0], sight: [-455, 70], auto: 0, flash: 1.0, mag: 1, rate: 0.9, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Muzzle: 'upper', Tube: 'upper', Sleeve: 'upper', Handle: 'upper', GlowCyan: 'upper', GlowAlt: 'upper', Scope: 'lower', Rail: 'lower', Receiver: 'lower', Grip: 'lower', Trigger: 'lower', Foregrip: 'lower', Breech: 'attach' }, hide: [] },
  bcb: { label: "BEARCAT BLOWER — panther-head grenade launcher", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'launcher', gcol: 0xffb030, fcol: 0xffb030, gcol2: 0xffe070, rcol: 0xffc248, anchor: [-581.2, -108.2], magAx: [0, 0, -1], magH: 0.12, lt: [-197.8, -130], muzzle: [29, 0], sight: [-208, 98], auto: 0, flash: 1.0, mag: 4, rate: 0.75, mech: 'none', parts: { Drum: 'mag', Trigger: 'trigger' }, groups: { Head: 'upper', Jaw: 'upper', Muzzle: 'upper', Wings: 'upper', Hood: 'upper', GlowCyan: 'upper', GlowAlt: 'upper', Body: 'lower', Core: 'lower', Bar: 'lower', Rail: 'lower', Rolls: 'lower', Sight: 'lower', OpticGlass: 'lower', Drum: 'attach', Latch: 'attach', Receiver: 'attach', Fore: 'attach', Stock: 'attach', Grip: 'attach', Trigger: 'attach' }, hide: [] },
  ana: { label: "ANACONDREAD — void-coil pump shotgun", base: 'shotgun', bd: 1, leg: 1, lfx: 1, cls: 'pump', gcol: 0xa236ff, fcol: 0xa040ff, gcol2: 0xe2a4ff, rk: 'shells', rcol: 0xe2a4ff, anchor: [-664.8, -125.5], lt: [-200.6, -84.6], muzzle: [8, 0], sight: [-452.1, 72.4], auto: 0, flash: 0.75, mag: 6, rate: 0.85, mech: 'pump', parts: { Trigger: 'trigger', Pump: 'pump' }, groups: { Brake: 'upper', Nose: 'upper', Collar: 'upper', Shroud: 'upper', Core: 'upper', Pump: 'upper', GlowCyan: 'upper', GlowAlt: 'upper', Tube: 'lower', Receiver: 'lower', Gems: 'lower', Rail: 'lower', Optic: 'lower', Trigger: 'lower', Lower: 'lower', OpticGlass: 'lower', Stock: 'attach', Butt: 'attach', Grip: 'attach' }, hide: [] },
  asr: { label: "A.S.R — auto-aim storm sniper ray", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'sniper', gcol: 0x40c8ff, fcol: 0x40c8ff, gcol2: 0xff3030, rcol: 0xff3a3a, anchor: [-922.9, -101.1], lt: [-446.3, -68.0], muzzle: [3.8, 0], sight: [-548.0, 64.7], auto: 0, flash: 0.85, mag: 5, rate: 1.15, mech: 'bolt', parts: { Mag: 'mag', Trigger: 'trigger', Bolt: 'bolt' }, groups: { Brake: 'upper', Barrel: 'upper', Cap: 'upper', Handguard: 'upper', GlowCyan: 'upper', GlowAlt: 'upper', OpticGlass: 'upper', Strap: 'lower', Receiver: 'lower', Bolt: 'lower', Mag: 'lower', Trigger: 'lower', Frame: 'attach', Stock: 'attach', Scope: 'attach', Cell: 'attach' }, hide: [] },
  art: { label: "ARTHUR'S BLADE — mossy stone relic revolver", base: 'pistol', bd: 1, leg: 1, lfx: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x8ad4ff, fcol: 0x8ad4ff, gcol2: 0xffc458, rcol: 0x8ad4ff, anchor: [-298.3, -77.4], muzzle: [24, 0], sight: [-137.0, 57.0], auto: 0, flash: 0.5, mag: 6, rate: 0.5, mech: 'revolver', chambers: 6, parts: { Trigger: 'trigger', Cylinder: 'cylinder', Hammer: 'aux' }, groups: { Muzzle: 'upper', Daggers: 'upper', Body: 'upper', Rail: 'upper', Guard: 'upper', Sightf: 'upper', GlowCyan: 'upper', GlowAlt: 'upper', Clamp: 'lower', Scope: 'lower', Ring: 'lower', Strap: 'lower', Offhand: 'lower', Frame: 'lower', Trigger: 'lower', OpticGlass: 'lower', Cylinder: 'attach', Hammer: 'attach', Grip: 'attach' }, hide: [] },
  vov: { label: "VICTORY OF VICTORIES — LED racing-stripe hand cannon", base: 'pistol', bd: 1, leg: 1, lfx: 1, env: 0.95, f90: 0.1, cls: 'hcannon', wrap: 1, ltf: [-0.0254, 0.3368, -0.0308], pistolClass: 1, gcol: 0xff78e6, fcol: 0xff40c0, gcol2: 0xff60d0, gcol3: 0x8c2c88, anchor: [-326, -66], muzzle: [0, 0], sight: [-243, 54.4], auto: 0, flash: 0.5, mag: 6, rate: 0.5, mech: 'none', parts: { Trigger: 'trigger', Cylinder: 'cylinder' }, groups: { Slide: 'upper', Body: 'upper', GlowCyan: 'upper', Glow3: 'upper', Guard: 'lower', Grip: 'lower', Trigger: 'lower', Frame: 'lower', Hammer: 'lower', Barrel: 'attach', Cylinder: 'attach', Optic: 'attach', OpticGlass: 'attach' }, hide: [] },
  sgf: { label: "SPECIAL GIFT — floral void rocket sidearm", base: 'pistol', bd: 1, leg: 1, lfx: 1, env: 0.95, cls: 'launcher', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0xb080ff, fcol: 0x9a40ff, gcol2: 0xff8a40, gcol3: 0x5a20c0, anchor: [-404, -56], muzzle: [0, 0], sight: [-153, 88], auto: 0, flash: 1.0, mag: 3, rate: 0.9, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Body: 'upper', Sight: 'upper', GlowCyan: 'upper', Glow3: 'upper', OpticGlass: 'upper', Lower: 'lower', Grip: 'lower', Trigger: 'lower', Hood: 'attach', Core: 'attach' }, hide: [] },
  snp: { label: "SN1PR-EXE — coil-pack carbon sniper", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.2, carb: 1, cls: 'sniper', gcol: 0xffc070, fcol: 0xff9a20, gcol2: 0xb040ff, gcol3: 0xff7a18, anchor: [-1107, -52], lt: [-770, -62], muzzle: [-6, 0], sight: [-978, 84], auto: 0, flash: 0.85, mag: 5, rate: 1.15, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Shroud: 'upper', Barrel: 'upper', Scope: 'upper', GlowCyan: 'upper', Glow3: 'upper', OpticGlass: 'upper', Frame: 'lower', Mag: 'lower', Stock: 'lower', Grip: 'lower', Trigger: 'lower', Body: 'attach', Coils: 'attach', Canister: 'attach' }, hide: [] },
  sht: { label: "SHTGN-EXE — strapped-cell carbon pump shotgun", base: 'shotgun', bd: 1, leg: 1, lfx: 1, env: 1.1, carb: 1, cls: 'pump', gcol: 0xffb850, fcol: 0xffa020, gcol2: 0xffd040, gcol3: 0xff7a18, anchor: [-678, -88], lt: [-306, -88], muzzle: [-50, 0], sight: [-537, 70], auto: 0, flash: 0.75, mag: 6, rate: 0.85, mech: 'pump', parts: { Trigger: 'trigger', Forend: 'pump' }, groups: { Hood: 'upper', Barrel: 'upper', Straps: 'upper', GlowCyan: 'upper', Glow3: 'upper', OpticGlass: 'upper', Receiver: 'lower', Stock: 'lower', Grip: 'lower', Trigger: 'lower', Cells: 'attach', Forend: 'attach', Under: 'attach' }, hide: [] },
  stn: { label: "SATANUS — crimson energy-weave revolver", base: 'pistol', bd: 1, leg: 1, lfx: 1, env: 0.95, f90: 0.08, cls: 'hcannon', wrap: 1, ltf: [-0.0254, 0.3868, -0.0466], pistolClass: 1, gcol: 0xa8fff4, fcol: 0x40f0ff, gcol2: 0xff3080, gcol3: 0xd070ff, anchor: [-376, -82], muzzle: [0, 0], sight: [-328, 39.2], auto: 0, flash: 0.5, mag: 6, rate: 0.5, mech: 'none', parts: { Trigger: 'trigger', Cylinder: 'cylinder' }, groups: { Slide: 'upper', Cover: 'upper', GlowCyan: 'upper', Glow3: 'upper', Lug: 'lower', Grip: 'lower', Trigger: 'lower', Frame: 'attach', Cylinder: 'attach', Muzzle: 'attach' }, hide: [] },
  abd: { label: "ABBADON — void-core sniper", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'sniper', gcol: 0xc050ff, fcol: 0xc050ff, rk: 'rear', rcol: 0xcf6cff, anchor: [-820.4, -128.0], lt: [-484.8, -73.9], muzzle: [-6, 0], sight: [-776.0, 83.0], auto: 0, flash: 0.8, mag: 5, rate: 1.1, mech: 'bolt', parts: { Mag: 'mag', Trigger: 'trigger', Bolt: 'bolt' }, groups: { Barrel: 'upper', Shroud: 'upper', Pod: 'upper', Handguard: 'upper', Underrail: 'upper', Toprail: 'upper', GlowCyan: 'upper', Core: 'lower', Receiver: 'lower', Scope: 'lower', Bolt: 'lower', Trigger: 'lower', Magwell: 'attach', Frame: 'attach', Stock: 'attach', Butt: 'attach', Mag: 'attach' }, hide: [] },
  azz: { label: "AZAZEL — void heavy grenade launcher", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'launcher', gcol: 0xb048ff, fcol: 0xb048ff, rcol: 0xb43cff, gcol2: 0xff3ca0, anchor: [-918, -125.3], magAx: [0, 0, -1], magH: 0.13, lt: [-556, -120.8], muzzle: [-3, 2], sight: [-730.5, 99.4], auto: 0, flash: 1.0, mag: 12, rate: 0.75, mech: 'bolt', parts: { Drum: 'mag', Trigger: 'trigger', Bolt: 'bolt' }, groups: { Muzzle: 'upper', Housing: 'upper', Cover: 'upper', Panel: 'upper', Core: 'upper', Lattice: 'upper', Ram: 'upper', GlowCyan: 'upper', GlowAlt: 'upper', Rail: 'lower', Fore: 'lower', Cell: 'lower', Receiver: 'lower', Toprail: 'lower', Sight: 'lower', OpticGlass: 'lower', Drum: 'attach', Stock: 'attach', Grip: 'attach', Trigger: 'attach', Bolt: 'attach' }, hide: [] },
  bel: { label: "BELIAL — energy-lattice pump shotgun", base: 'shotgun', bd: 1, leg: 1, lfx: 1, env: 0.62, cls: 'pump', gcol: 0x52f0ec, fcol: 0xff4cc4, gcol2: 0xff4cc4, rk: 'shells', anchor: [-638.6, -125.9], lt: [-262, -92], muzzle: [6, 0], sight: [-760, 49.5], auto: 0, flash: 0.75, mag: 6, rate: 0.85, mech: 'pump', parts: { Pump: 'pump', Trigger: 'trigger' }, groups: { Muzzle: 'upper', Rail: 'upper', Shroud: 'upper', GlowCyan: 'upper', GlowAlt: 'upper', Core: 'lower', Receiver: 'lower', Pump: 'attach', Grip: 'attach', Trigger: 'attach', Stock: 'attach' }, hide: [] },
  bls: { label: "DA BLASTOO — scrap-built box blaster", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'carbine', gcol: 0x40f0e0, fcol: 0x40f0e0, gcol2: 0xff8a3a, env: 0.62, anchor: [-705, -168], lt: [-300, -113], muzzle: [0, -2], sight: [-514, 65], auto: 0.12, flash: 0.6, mag: 24, rate: 0.12, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Muzzle: 'upper', Nose: 'upper', Body: 'upper', GlowCyan: 'upper', GlowAlt: 'upper', Rope: 'lower', Tags: 'lower', Wires: 'lower', Receiver: 'lower', Caps: 'lower', Trigger: 'lower', Mag: 'attach', Coil: 'attach', Grip: 'attach', Stock: 'attach', Butt: 'attach', Emitter: 'attach' }, hide: [] },
  hol: { label: "HAND OF THE LAW — HL-44 peacekeeper revolver", base: 'pistol', bd: 1, leg: 1, lfx: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x40d8ff, fcol: 0x40d8ff, gcol2: 0xff2a2a, anchor: [-350, -20], muzzle: [0, 0], sight: [-300, 55.6], auto: 0, flash: 0.5, mag: 6, rate: 0.5, mech: 'none', parts: { Trigger: 'trigger', Hammer: 'aux', Cylinder: 'cylinder' }, groups: { Cover: 'upper', Body: 'upper', Truss: 'upper', Star: 'upper', Frame: 'lower', Grip: 'lower', Trigger: 'lower', Hammer: 'lower', Crane: 'attach', Cylinder: 'attach', PlasmaLeds: 'attach' }, hide: [] },
  ezm: { label: "EZMG-EXE — copper cell SMG", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.8, cls: 'smg', gcol: 0xff9020, fcol: 0xff8a1a, gcol2: 0xffb050, ltf: [-0.030, 0, 0], anchor: [-402, -122], lt: [-108, -130], muzzle: [0, 0], sight: [-205, 80], auto: 1, flash: 0.5, mag: 45, rate: 0.07, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger', Drum: 'cylinder' }, groups: { Barrel: 'upper', Shroud: 'upper', Cells: 'upper', Receiver: 'upper', GlowCyan: 'upper', Glow2: 'upper', OpticGlass: 'upper', Frame: 'lower', ForeGrip: 'lower', Well: 'lower', Mag: 'lower', Trigger: 'lower', Stock: 'lower', Sight: 'attach', Drum: 'attach', Hoses: 'attach' }, hide: [] },
  crs: { label: "CRIME STOPPER — candy-blue bullpup rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'ar', gcol: 0xffb900, fcol: 0xffb900, anchor: [-562.5, -76.6], lt: [-352, -46], muzzle: [-3, 0], sight: [-579.4, 88.8], rcol: 0xffb020, auto: 0.08, flash: 0.4, mag: 30, rate: 0.08, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Barrel: 'upper', Slide: 'upper', Optic: 'upper', OpticGlass: 'upper', Frame: 'lower', Chassis: 'lower', Grip: 'lower', Trigger: 'lower', Fairing: 'attach', Stock: 'attach', Handle: 'attach', Mag: 'attach', Catch: 'attach', PlasmaLeds: 'attach', PlasmaScreen: 'attach' }, hide: [] },
  cel: { label: "CELEBRATION OF WAR — arc trace rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.78, cls: 'ar', gcol: 0xff96ee, fcol: 0xff3cd8, anchor: [-612, -76], lt: [-392, -76], muzzle: [-25, -2], sight: [-470, 131], auto: 0.06, flash: 0.35, mag: 60, rate: 0.06, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Prongs: 'upper', Core: 'upper', Cowl: 'upper', Receiver: 'lower', Emblem: 'lower', Grip: 'lower', GlowCyan: 'lower', Stock: 'attach', Butt: 'attach', Mag: 'attach', Guard: 'attach', Trigger: 'attach' }, hide: [] },
  asm: { label: "ASMODEUS — pressure-canister sniper", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'sniper', gcol: 0x7cff7a, fcol: 0x7cff7a, rcol: 0x7cff7a, gcol2: 0xffb040, anchor: [-1043.4, -66.8], lt: [-700, -90], muzzle: [0, 0], sight: [-900, 65], auto: 0, flash: 0.85, mag: 5, rate: 1.15, mech: 'bolt', parts: { Magazine: 'mag', Trigger: 'trigger', Bolt: 'bolt' }, groups: { Hood: 'upper', Underrail: 'upper', Collar: 'upper', Barrel: 'upper', Frontguard: 'upper', Wings: 'upper', Deck: 'upper', GlowCyan: 'upper', GlowAlt: 'upper', Handguard: 'lower', Canister: 'lower', Struts: 'lower', Receiver: 'lower', Scope: 'lower', OpticGlass: 'lower', Magazine: 'attach', Trigger: 'attach', Guard: 'attach', Bolt: 'attach', Stock: 'attach' }, hide: [] },
  hpt: { label: "HAPPY TIMES — LOT-49 fusion rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.75, cls: 'fusion', gcol: 0xff40e0, fcol: 0xff40e0, gcol2: 0x6a70ff, gcol3: 0x6a62ff, fireAt: 30, burst: [5, 0.045], anchor: [-507, -88], lt: [-190, -88], muzzle: [0, 0], sight: [-466, 110], auto: 0, flash: 0.6, mag: 25, rate: 0.9, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Shroud: 'upper', Cage: 'upper', Front: 'upper', Handle: 'upper', Sight: 'upper', Crest: 'upper', LowerGuard: 'lower', Receiver: 'lower', GlowCyan: 'lower', Glow3: 'lower', OpticGlass: 'lower', Mag: 'lower', Frame: 'attach', Stock: 'attach', Grip: 'attach', Guard: 'attach', Trigger: 'attach' }, hide: [] },
  pain: { label: "HERE COMES THE PAIN — vented bullpup auto rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'ar', gcol: 0xd8203a, fcol: 0xff2a3c, gcol2: 0x58b8ff, anchor: [-624.9, -99.1], lt: [-367.8, -108.6], muzzle: [0, 0], sight: [-536, 77.1], rcol: 0x7fd8ff, auto: 0.085, flash: 0.4, mag: 36, rate: 0.085, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Body: 'upper', Optic: 'upper', OpticGlass: 'upper', GlowRed: 'upper', GlowBlue: 'upper', Lower: 'lower', Grip: 'lower', Trigger: 'lower', Stock: 'lower', Barrel: 'attach', Mag: 'attach' }, hide: [] },
  ofb: { label: "OFFICERS BELOVED — navy tactical pump shotgun", base: 'shotgun', bd: 1, leg: 1, lfx: 1, env: 0.72, cls: 'pump', gcol: 0x86bcff, fcol: 0x86bcff, gcol2: 0xff2c20, anchor: [-692, -80], lt: [-352.0, -92.0], muzzle: [0, 0], sight: [-602, 50], auto: 0, flash: 0.75, mag: 7, rate: 0.85, mech: 'pump', parts: { Trigger: 'trigger', Pump: 'pump' }, groups: { Barrel: 'upper', Tube: 'upper', GuardH: 'upper', Rail: 'upper', Receiver: 'lower', Breech: 'lower', Sight: 'lower', GlowCyan: 'lower', Glow3: 'lower', OpticGlass: 'lower', Pump: 'attach', Stock: 'attach', Grip: 'attach', Guard: 'attach', Trigger: 'attach' }, hide: [] },
  mxs: { label: "MAX SECURITY — six-shot riot drum launcher", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.05, cls: 'launcher', gcol: 0x30e8ff, fcol: 0x30e8ff, gcol2: 0x3a8cff, gcol3: 0xff2a34, anchor: [-555, -137], lt: [-184, -78], muzzle: [0, 0], sight: [-467, 77], auto: 0, flash: 1.0, mag: 6, rate: 0.55, mech: 'none', magAx: [1, 0, 0], magW: 0.18, carry: { GlowCyan: 'Drum' }, parts: { Trigger: 'trigger', Drum: 'mag' }, groups: { Barrel: 'upper', Shroud: 'upper', Rail: 'upper', Housing: 'upper', TopRail: 'upper', Optic: 'upper', OpticGlass: 'upper', Glow2: 'upper', Glow3: 'upper', Receiver: 'lower', Stock: 'lower', Grip: 'lower', Trigger: 'lower', LowerBar: 'lower', Drum: 'attach', Flange: 'attach', GlowCyan: 'attach' }, hide: [] },
  lcf: { label: "LUCIFER — arc-core crimson energy auto rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.62, cls: 'ar', gcol: 0xc060ff, fcol: 0xc060ff, gcol2: 0x5a90e0, anchor: [-660, -90], lt: [-255, -72], muzzle: [2, 0], sight: [-579, 112], auto: 0.08, flash: 0.4, mag: 36, rate: 0.08, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Barrel: 'upper', Collar: 'upper', Tube: 'upper', Cover: 'upper', Fore: 'upper', Sight: 'upper', GlowCyan: 'upper', Glow2: 'upper', Receiver: 'lower', Frame: 'lower', Trigger: 'lower', Rear: 'lower', Plates: 'attach', Mag: 'attach' }, hide: [] },
  r3v: { label: "R3V0LV3R — HAMMR-EXE copper-core revolver", base: 'pistol', bd: 1, leg: 1, lfx: 1, env: 1.5, cls: 'hcannon', wrap: 1, ltf: [-0.0254, 0.3826, -0.0224], pistolClass: 1, gcol: 0xffb850, fcol: 0xffa030, gcol2: 0xffc040, gcol3: 0xff7a18, anchor: [-372, -58], muzzle: [0, 0], sight: [-240, 60.5], auto: 0, flash: 0.5, mag: 6, rate: 0.5, mech: 'none', parts: { Trigger: 'trigger', Cylinder: 'cylinder', Hammer: 'aux' }, groups: { Prow: 'upper', Shell: 'upper', Cells: 'upper', Strap: 'upper', GlowCyan: 'upper', Glow3: 'upper', Frame: 'lower', Grip: 'lower', Hammer: 'lower', Trigger: 'lower', Rail: 'lower', Cylinder: 'attach', Lines: 'attach' }, hide: [] },
  pcm: { label: "PEACEMAKER — navy SWAT badge assault rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.0, cls: 'ar', gcol: 0x58b8ff, fcol: 0x58b8ff, gcol2: 0xf4f8ff, anchor: [-677, -98], lt: [-330, -47], muzzle: [0, 0], sight: [-624.6, 55.6], auto: 0.09, flash: 0.45, mag: 30, rate: 0.09, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Barrel: 'upper', Front: 'upper', Guard: 'upper', Ribs: 'upper', Cover: 'upper', Receiver: 'lower', Optic: 'lower', Badge: 'lower', Well: 'lower', GlowCyan: 'lower', Glow2: 'lower', Trigger: 'attach', Mag: 'attach', Grip: 'attach', Stock: 'attach', Butt: 'attach', OpticGlass: 'attach' }, hide: [] },
  pkh: { label: "PACKIN HEAT — navy filigree canister energy pistol", base: 'pistol', bd: 1, leg: 1, lfx: 1, env: 0.78, cls: 'carbine', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0xff4038, fcol: 0x2ae0d8, gcol2: 0xe4eeff, gcol3: 0xffdc90, anchor: [-270, -76], muzzle: [0, 0], sight: [-273.0, 30.8], auto: 0, flash: 0.45, mag: 14, rate: 0.2, mech: 'none', magAx: [1, 0, 0], magW: 0.07, parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Barrel: 'upper', Plate: 'upper', Housing: 'upper', Cradle: 'lower', Optic: 'lower', Frame: 'lower', Loop: 'lower', GlowCyan: 'lower', Glow2: 'lower', Glow3: 'lower', Mag: 'attach', Grip: 'attach', Foot: 'attach', Trigger: 'attach', OpticGlass: 'attach' }, hide: [] },
  lhu: { label: "LIL HUSTLA — candy-blue lowrider pistol", base: 'pistol', bd: 1, leg: 1, lfx: 1, env: 0.6, cls: 'carbine', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0xffb84a, fcol: 0xffb84a, gcol2: 0xb0741e, anchor: [-174, -39], muzzle: [2, 0], sight: [-196, 18], auto: 0, flash: 0.4, mag: 17, rate: 0.16, mech: 'slide', parts: { Slide: 'slide', Trigger: 'trigger', Mag: 'mag' }, carry: { Ribs: 'Slide', Sights: 'Slide', Pins: 'Slide', GlowSlide: 'Slide', Glow2Slide: 'Slide' }, groups: { Slide: 'upper', Ribs: 'upper', Barrel: 'upper', Sights: 'upper', Pins: 'upper', GlowSlide: 'upper', Glow2Slide: 'upper', Frame: 'lower', Light: 'lower', Controls: 'lower', Trigger: 'lower', GlowCyan: 'lower', Glow2: 'lower', Grips: 'attach', Mag: 'attach' }, hide: [] },
  lbs: { label: "LIL BESSIE — Old Gatler belt-fed heavy MG", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.0, cls: 'lmg', gcol: 0x30e0c0, fcol: 0xff7a2a, gcol2: 0x0c6a5c, anchor: [-890, -80], lt: [-487, -102], muzzle: [0, 0], sight: [-803, 104], auto: 0.075, flash: 0.55, mag: 100, rate: 0.075, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' },
    belt: { pitch: 27.8, stub: 285, at: [54, 28], magc: [0, -150, -47], path: [[-2, 27, 0], [26, 27.5, 0], [54, 28, 0], [193, 30.5, 0], [212, 25, 2], [224, 10, 5], [222, -10, 9], [207, -25, 13], [182, -34, 17], [157, -42, 20], [137, -57, 20], [128, -80, 20], [126, -112, 20]] },
    groups: { Barrel: 'upper', Body: 'upper', Flag: 'upper', Clamps: 'upper', Under: 'upper', Forend: 'upper', GlowCyan: 'upper', Glow2: 'upper', OpticGlass: 'upper', Receiver: 'lower', Rear: 'lower', Trigger: 'lower', Grip: 'lower', Stock: 'lower', Belt: 'lower', Sight: 'lower', Rope: 'attach', Mag: 'attach' }, hide: [] },
  knm: { label: "KNIGHTMARE — Thunderhawk turbine rocket launcher", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.0, cls: 'launcher', gcol: 0x40e8ff, fcol: 0x40e8ff, gcol2: 0x7fd8ff, anchor: [-366, -137], lt: [-86, -182], muzzle: [0, 0], sight: [-320, 56], auto: 0, flash: 1.0, mag: 4, rate: 0.9, mech: 'none', parts: { Trigger: 'trigger', Magazine: 'mag' }, groups: { Shell: 'upper', Barrel: 'upper', Rails: 'upper', Bracket: 'upper', Sight: 'upper', Mech: 'upper', GlowCyan: 'upper', Glow2: 'upper', Lower: 'lower', Magazine: 'lower', Trigger: 'lower', Grip: 'lower', Stock: 'lower', Neck: 'attach', Body: 'attach', Turbine: 'attach' }, hide: [] },
  krk: { label: "KRAKATOA — Volcanic Longblast rocket launcher", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 1.0, cls: 'launcher', gcol: 0xff7a1c, fcol: 0xff6a14, gcol2: 0xff4010, anchor: [-638, -122], lt: [-345, -128], muzzle: [-10, 0], sight: [-519, 82], auto: 0, flash: 2.0, mag: 1, rate: 1.1, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Tube: 'upper', Wrap: 'upper', GlowCyan: 'upper', Glow2: 'upper', Tray: 'lower', Keel: 'lower', Receiver: 'lower', Trigger: 'lower', Grip: 'lower', Foregrip: 'lower', Cheek: 'lower', Yoke: 'attach', Hood: 'attach', Scopes: 'attach' }, hide: [] },
  irbk: { label: "I-RIFLE BLACK — I-Rifle Pro smart carbine", base: 'rifle', bd: 1, leg: 1, lfx: 1, env: 0.8, cls: 'ar', gcol: 0x8cf4ff, fcol: 0x3cf2ff, anchor: [-572, -75], lt: [-240, -60], muzzle: [0, 0], sight: [-561, 84], auto: 0.09, flash: 0.35, mag: 30, rate: 0.09, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Barrel: 'upper', Cover: 'upper', Body: 'upper', Trim: 'upper', Rail: 'upper', OpticGlass: 'upper', Receiver: 'lower', Pod: 'lower', Guard: 'lower', Cone: 'lower', Trigger: 'lower', GlowCyan: 'lower', Lower: 'attach', Grip: 'attach', Mag: 'attach', Stock: 'attach' }, hide: [] },
  icn: { label: "I-CANNON — I-Volver Pro translucent smart revolver", base: 'pistol', bd: 1, leg: 1, lfx: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x30f0e0, fcol: 0x30f0e0, gcol2: 0x6cc4ff, steady2: 1, anchor: [-318, -12], muzzle: [0, 0], sight: [-232, 49.6], auto: 0, flash: 0.5, mag: 8, rate: 0.5, mech: 'revolver', chambers: 8, parts: { Trigger: 'trigger', Hammer: 'aux', Cylinder: 'cylinder' }, groups: { Barrel: 'upper', Cylinder: 'upper', Hammer: 'upper', Frame: 'lower', Guard: 'lower', Trigger: 'lower', Marks: 'lower', GlowCyan: 'lower', GlowBlue: 'lower', GlowSegA: 'lower', GlowSegB: 'lower', GlowSegC: 'lower', GlowSegD: 'lower', GlowSegE: 'lower', GlowSegF: 'lower', GlowSegG: 'lower', FrostShroud: 'attach', FrostFrame: 'attach', FrostGrip: 'attach' }, hide: [] },
  // LEG-END
  ran: { label: 'RUSTY AZZ NUKE — scrap rocket launcher', base: 'rifle', bd: 1, anchor: [-679, -122], lt: [-409, -122], muzzle: [0, 0], sight: [-739.1, 142.5], auto: 0, flash: 0.9, mag: 1, fcol: 0xffa040, rate: 1.2, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Tube: 'upper', Casing: 'upper', Armour: 'upper', Decals: 'upper', Lower: 'lower', Grip: 'lower', Fore: 'lower', Truss: 'lower', Straps: 'attach' }, hide: [] },
};
const ANCH = { rifle: [8, -32], shotgun: [-8, -40], charge: [-34, -36], revolver: [-30, -45], pistol: [20, -11] };   // pistol: right palm + the (-31, +30) palm->anchor offset measured on rifle and revolver   // base guns' grip points (Blender mm)
const BRONLY = !!window.__BRONLY;                                 // battle royale edition: the page sets this and only the island's weapons exist
const ORDER = Object.keys(GUNS).filter((g) => !BRONLY || ROSTER.includes(g));
const LOWER = /^mixamorig(Hips|(Left|Right)(UpLeg|Leg|Foot|ToeBase|Toe_End))$/;   // Mixamo skeleton (three strips the ':')
const SPINE = /^mixamorig(Spine\d?|Neck|Head)$/;
const FPS = 60;

// ---------------------------------------------------------------- renderer / scene
const canvas = document.getElementById('c');
// performance profile: default is light (1x resolution, hard 1024 shadows, no MSAA on high-DPI); ?hq restores the old heavy settings
const HQ = location.search.includes('hq');
const GPUN = (() => { try { const gl = document.createElement('canvas').getContext('webgl2'), e = gl.getExtension('WEBGL_debug_renderer_info'); const n = String(gl.getParameter(e ? e.UNMASKED_RENDERER_WEBGL : gl.RENDERER)); gl.getExtension('WEBGL_lose_context')?.loseContext(); return n; } catch (e) { return ''; } })();
const QN = ['low', 'med', 'high'], QSET = { low: { col: 1024, nrm: 1024, orm: 512, keep: 3, pre: 1 }, med: { col: 2048, nrm: 2048, orm: 512, keep: 4, pre: 2 }, high: { col: 2048, nrm: 2048, orm: 1024, keep: 6, pre: 2 } };
let QUAL = (() => { const u = (/[?&]q=(low|med|high)/.exec(location.search) || [])[1]; let sv = null; try { sv = localStorage.getItem('mr_q'); } catch (e) {} if (u || QN.includes(sv)) return u || sv; if (HQ) return 'high';
  const mem = navigator.deviceMemory || 8, cores = navigator.hardwareConcurrency || 4;
  if (/SwiftShader|llvmpipe|Basic Render|Mali|Adreno|PowerVR/i.test(GPUN) || mem <= 4 || cores <= 4 || /Intel.*(HD|UHD) Graphics/i.test(GPUN)) return 'low';
  return /NVIDIA|GeForce|RTX|GTX|Radeon (RX|Pro)|Arc\(TM\) [AB]\d|Apple M\d/i.test(GPUN) ? 'high' : 'med'; })();
const renderer = new THREE.WebGLRenderer({ canvas, antialias: /[?&]nopost/.test(location.search) && QUAL !== 'low', powerPreference: 'high-performance' });
{ const rr0 = renderer.render.bind(renderer); renderer.render = (a, b) => { if (window.__noR) { a.updateMatrixWorld(); if (!b.parent) b.updateMatrixWorld(); } else rr0(a, b); }; }   // QA: simulate without drawing
renderer.setPixelRatio(HQ ? Math.min(devicePixelRatio, 2) : 1); renderer.shadowMap.enabled = true; renderer.shadowMap.type = HQ ? THREE.PCFSoftShadowMap : THREE.PCFShadowMap;
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.0;
const scene = new THREE.Scene(); scene.background = new THREE.Color(0x1b1e22); scene.fog = new THREE.Fog(0x1b1e22, 18, 45);
const SKYENV = skyEnv(renderer); scene.environment = SKYENV; scene.environmentIntensity = 1.0;      // ambient light and reflections come from the real sky, sun and street
// render scale: with post-processing the scene is drawn smaller and rebuilt sharp at screen size (post.js), without it the canvas itself shrinks
const rScale = () => POST ? POST.scale * renderer.getPixelRatio() : renderer.getPixelRatio(), setScale = (v) => { if (POST) POST.scale = v; else if (renderer.getPixelRatio() !== v) renderer.setPixelRatio(v); };
const limFor = () => { let v = null; try { v = localStorage.getItem('mr_fps'); } catch (e) {} const u = (/[?&]fps=(\d+)/.exec(location.search) || [])[1]; return u != null ? +u : v != null ? +v : QUAL === 'high' ? 0 : 60; };   // frame limit: off for real graphics cards, 60 for built-in graphics (L key)
let LIM = limFor();
let POST = null; const postFor = (q) => (q === 'low' || /[?&]nopost/.test(location.search) ? null : createPost(renderer, { samples: q === 'high' ? 4 : 2, ao: q === 'high' }));
const STUDIO = studioEnv(renderer); const SUNI = 3.6;
const camera = new THREE.PerspectiveCamera(55, 1, 0.05, 200);
const sun = new THREE.DirectionalLight(0xffe9c8, SUNI); sun.position.set(4, 8, -3); sun.castShadow = true; const SHR = QUAL === 'low' ? 6 : 13; sun.shadow.mapSize.setScalar(QUAL === 'high' ? 4096 : QUAL === 'low' ? 512 : 2048); sun.shadow.bias = -0.0004; sun.shadow.normalBias = QUAL === 'low' ? 0.03 : 0.012; sun.shadow.radius = 2.2;
Object.assign(sun.shadow.camera, { left: -SHR, right: SHR, top: SHR, bottom: -SHR, near: -14, far: 34 }); scene.add(sun, sun.target, new THREE.HemisphereLight(0x9fb8d8, 0x4a4034, 0.25));
const floor = new THREE.Mesh(new THREE.PlaneGeometry(80, 80), new THREE.MeshStandardMaterial({ color: 0x3a3d40, roughness: 0.92 }));
floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; scene.add(floor);
const grid = new THREE.GridHelper(80, 80, 0x555a60, 0x2c3034); grid.position.y = 0.002; scene.add(grid);
const targets = [], solids = [];
const PLATE = (() => { const c = document.createElement('canvas'); c.width = 256; c.height = 384; const x = c.getContext('2d'); x.fillStyle = '#d9d4c6'; x.fillRect(0, 0, 256, 384); x.strokeStyle = '#8a3a22'; x.lineWidth = 14; x.strokeRect(7, 7, 242, 370);
  [[104, '#c4452c'], [78, '#efe9da'], [52, '#c4452c'], [24, '#f2c14a']].forEach(([r, f]) => { x.fillStyle = f; x.beginPath(); x.arc(128, 192, r, 0, 7); x.fill(); }); for (let i = 0; i < 260; i++) { x.fillStyle = `rgba(60,50,40,${Math.random() * 0.25})`; x.fillRect(Math.random() * 256, Math.random() * 384, 1 + Math.random() * 12, 1 + Math.random() * 3); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return new THREE.MeshStandardMaterial({ map: t, metalness: 0.25, roughness: 0.55 }); })();   // painted steel target
for (let i = 0; i < 7; i++) {        // steel plates down range (+Z is where Machino faces)
  const t = new THREE.Mesh(new THREE.BoxGeometry(0.6, 0.9, 0.04), PLATE);
  t.position.set(-6 + i * 2, 1.3, 12 + (i % 3) * 3); t.castShadow = true; t.userData.hit = 0; scene.add(t); targets.push(t); t.userData.surface = 'wood';
  const post = new THREE.Mesh(new THREE.BoxGeometry(0.06, 0.85, 0.06), new THREE.MeshStandardMaterial({ color: 0x222 })); post.position.set(t.position.x, 0.42, t.position.z); scene.add(post);
}
for (let i = 0; i < 10; i++) { const b = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshStandardMaterial({ color: 0x4b4f45, roughness: 0.8 }));
  const s = 0.6 + (i % 3) * 0.4; b.scale.set(s, s, s); b.position.set(Math.sin(i * 2.4) * 9, s / 2, Math.cos(i * 1.7) * 7 - 4); b.castShadow = b.receiveShadow = true; scene.add(b); targets.push(b); b.userData.surface = 'metal'; solids.push(b); }
// climbable walls / ledges: 1.5 m ledge (jump + mantle), 2.2 m wall (climb + mantle), 3.4 m wall (full climb), 5 m wall (taller than jump + climb + mantle reach: you drop off)
for (const [x, z, w, h, d] of [[9, -2, 2, 1.5, 2], [6, 4, 4, 2.2, 0.6], [-6, 6, 0.6, 3.4, 4], [0, -10, 6, 5.0, 0.6]]) {
  const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), new THREE.MeshStandardMaterial({ color: 0x5a5e66, roughness: 0.85 }));
  b.position.set(x, h / 2, z); b.castShadow = b.receiveShadow = true; scene.add(b); targets.push(b); b.userData.surface = 'concrete'; solids.push(b); }
const COL = solids.map((m) => { m.updateMatrixWorld(true); return new THREE.Box3().setFromObject(m); });
// ---- the city (blender/city -> src/citymap.js): baked light, 40 m chunks, grid collision for walking and bullets. ?oldmap = bare test floor
const MAPON = !location.search.includes('oldmap'); let CITY = null, shadowCatch = null; const _shR = new THREE.Vector3();
if (MAPON) {
  floor.visible = false; grid.visible = false; scene.background = new THREE.Color(0xb3babf); scene.fog = new THREE.Fog(0xb3babf, 60, 420); camera.far = 700;
  shadowCatch = new THREE.Mesh(new THREE.PlaneGeometry(2.2 * SHR, 2.2 * SHR), new THREE.ShadowMaterial({ color: 0x060a12, opacity: 0.42, depthWrite: false })); shadowCatch.rotation.x = -Math.PI / 2; shadowCatch.receiveShadow = true; scene.add(shadowCatch);
  for (const [x, y, z, r] of [[-43, 0.15, -27, 1.57], [44, 0.15, -23, 1.57], [-34, 0.15, 60, 0], [30, 3.4, 65, 1.57], [36, 9.9, 72, 1.57], [-12, 0.15, -94, 1.57], [-24.5, 2.0, -94, 1.57], [38, 3.75, -78, 1.57], [22, 7.35, -74, 0], [90, 0.15, -68, 0], [107, 0.15, -86, 0], [-96, 0.15, 64, 1.57], [84, 0.15, -18, 1.57], [0, 6.85, 85, 1.57], [-94, 0.15, 5, 0], [0, 1.35, 108, 0]]) {   // steel plates to find around town
    const t = targets[0].clone(); t.position.set(x, y + 1.3, z); t.rotation.y = r; t.userData = { surface: 'wood', hit: 0 }; scene.add(t); targets.push(t); const q = new THREE.Mesh(new THREE.BoxGeometry(0.06, 0.85, 0.06), new THREE.MeshStandardMaterial({ color: 0x222222 })); q.position.set(x, y + 0.42, z); scene.add(q); }
  CITY = loadCity({ scene, targets, COL, build: BUILD, qual: QUAL, onReady: (c) => { window.__mapCols = c.ncol;
    for (const m of solids) { const w = m.userData.surface === 'metal', t = new THREE.CanvasTexture(c.canv[w ? 6 : 2]); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 4; const P = m.geometry.parameters, L = Math.max(P.width, P.depth); if (!w) t.repeat.set(L / 3, P.height / 3); m.material = new THREE.MeshStandardMaterial({ map: t, color: w ? 0xd8b48c : 0xd8d4c8, roughness: 0.9 }); } } }); window.__city = CITY;
}
const colsNear = (x, z) => CITY ? CITY.near(x, z) : COL;
// ---- the island (battle royale): loaded only when that mode is opened. landY = height of the bare ground (0 in town and on the range)
let ISL = null, ISLP = null, NEAR = 0.05, BR = null, MENU = null; const brOn = () => !!(BR && BR.on), menuOn = () => !!(MENU && MENU.open); const landY = (x, z) => CITY && CITY.H ? CITY.H(x, z) : 0, wadeY = (x, z) => CITY && CITY.H ? Math.max(CITY.H(x, z), -2.45) : 0;
const rangeBits = scene.children.filter((o) => o.isMesh && (targets.includes(o) || solids.includes(o) || (o.geometry.parameters && o.geometry.parameters.width === 0.06)));
async function islandMode(on) { if (on) { while (!CITY.ready) await new Promise((q) => setTimeout(q, 100)); ISLP ||= loadIsland({ scene, city: CITY, qual: QUAL, renderer, build: BUILD }); ISL = await ISLP; } if (!ISL) return null; if (on === 'load') return ISL; ISL.show(on); rangeShow(!on); NEAR = on ? 0.14 : 0.05; camera.far = on ? 3200 : 700; camera.updateProjectionMatrix(); shadowCatch.scale.setScalar(on ? 0.3 : 1); return ISL; }
let rangeHid = null; function rangeShow(v) { for (const o of rangeBits) o.visible = v; if (!v && !rangeHid) { rangeHid = { t: targets.filter((o) => rangeBits.includes(o)), g: [] }; for (const o of rangeHid.t) targets.splice(targets.indexOf(o), 1); for (const [k, l] of CITY.GRID) { const w = l.filter((b) => b.own); if (w.length) { rangeHid.g.push([k, w]); CITY.GRID.set(k, l.filter((b) => !b.own)); } } } else if (v && rangeHid) { targets.push(...rangeHid.t); for (const [k, w] of rangeHid.g) CITY.GRID.set(k, (CITY.GRID.get(k) || []).concat(w)); rangeHid = null; } }
window.__islandMode = islandMode; const _nrm = new THREE.Vector3(), Z_UP = new THREE.Vector3(0, 0, 1);

// ---------------------------------------------------------------- loading
const hudEl = document.getElementById('hud'), loadEl = document.getElementById('load');
const loader = new GLTFLoader(), tl = new THREE.TextureLoader();
// ---- quality tier: picked from the machine, overridable with ?q=low|med|high or the G key. Textures are the only visible difference
// up close; the render scale adapts on its own (see frame()).
window.__Q = () => ({ q: QUAL, gpu: GPUN });
// ---- gun streaming: every gun is rigged at start from guns.bin (names, transforms, bounding boxes); the real mesh, maps and sounds
// come in when the gun is picked (or is next in line) and leave GPU memory again once it has not been used for a while.
const LAZY = {}, tick0 = () => new Promise((res) => setTimeout(res, 0)); let lazyN = 0, STREAM = 0;
const gunReady = (g) => !LAZY[g] || LAZY[g].on;
async function tangentsOf(G) {   // three's computeTangents, time-sliced (a 120k-triangle gun used to freeze the game for 100+ ms), stored in a quarter of the memory
  const ix = G.index.array, P = G.attributes.position.array, N = G.attributes.normal.array, U = G.attributes.uv.array, n = P.length / 3, A = new Float32Array(n * 3), B = new Float32Array(n * 3), T = new Int8Array(n * 4); let t0 = performance.now();
  for (let i = 0; i < ix.length; i += 3) { const a = ix[i], b = ix[i + 1], c = ix[i + 2], a3 = a * 3, b3 = b * 3, c3 = c * 3;
    const x1 = P[b3] - P[a3], y1 = P[b3 + 1] - P[a3 + 1], z1 = P[b3 + 2] - P[a3 + 2], x2 = P[c3] - P[a3], y2 = P[c3 + 1] - P[a3 + 1], z2 = P[c3 + 2] - P[a3 + 2];
    const s1 = U[b * 2] - U[a * 2], t1 = U[b * 2 + 1] - U[a * 2 + 1], s2 = U[c * 2] - U[a * 2], t2 = U[c * 2 + 1] - U[a * 2 + 1], q = 1 / (s1 * t2 - s2 * t1); if (!isFinite(q)) continue;
    const sx = (x1 * t2 - x2 * t1) * q, sy = (y1 * t2 - y2 * t1) * q, sz = (z1 * t2 - z2 * t1) * q, tx = (x2 * s1 - x1 * s2) * q, ty = (y2 * s1 - y1 * s2) * q, tz = (z2 * s1 - z1 * s2) * q;
    for (let k = 0; k < 3; k++) { const v = k === 0 ? a3 : k === 1 ? b3 : c3; A[v] += sx; A[v + 1] += sy; A[v + 2] += sz; B[v] += tx; B[v + 1] += ty; B[v + 2] += tz; }
    if ((i & 8190) === 0 && performance.now() - t0 > 5) { await tick0(); t0 = performance.now(); } }
  for (let i = 0; i < n; i++) { const k = i * 3, nx = N[k], ny = N[k + 1], nz = N[k + 2], ax = A[k], ay = A[k + 1], az = A[k + 2], d = nx * ax + ny * ay + nz * az; let x = ax - nx * d, y = ay - ny * d, z = az - nz * d; const l = Math.hypot(x, y, z);
    if (!(l > 1e-4) || !isFinite(l)) { T[i * 4] = 127; T[i * 4 + 3] = 127; } else { const w = (ny * az - nz * ay) * B[k] + (nz * ax - nx * az) * B[k + 1] + (nx * ay - ny * ax) * B[k + 2]; T[i * 4] = x / l * 127; T[i * 4 + 1] = y / l * 127; T[i * 4 + 2] = z / l * 127; T[i * 4 + 3] = w < 0 ? -127 : 127; }
    if ((i & 8191) === 0 && performance.now() - t0 > 5) { await tick0(); t0 = performance.now(); } }
  return new THREE.BufferAttribute(T, 4, true); }
// decode + downscale in a worker and hand back raw pixels: uploading those takes ~4 ms, an ImageBitmap ~20-70 ms (it is converted on the main thread)
let TW = null, twId = 0; const twQ = new Map();
try { TW = new Worker(URL.createObjectURL(new Blob([`let C=null,X=null;onmessage=async(e)=>{const{id,b,size}=e.data;try{const o={premultiplyAlpha:'none',colorSpaceConversion:'none'},im=await createImageBitmap(b,o),n=Math.min(size,im.width),h=Math.round(im.height*n/im.width);
  if(!C||C.width!==n||C.height!==h){C=new OffscreenCanvas(n,h);X=C.getContext('2d',{willReadFrequently:true});X.imageSmoothingQuality='high'}X.clearRect(0,0,n,h);X.drawImage(im,0,0,n,h);im.close();const d=X.getImageData(0,0,n,h).data;postMessage({id,w:n,h,d:d.buffer},[d.buffer])}catch(x){postMessage({id,err:String(x)})}}`], { type: 'text/javascript' })));
  const dead = () => { TW = null; for (const q of twQ.values()) q(null); twQ.clear(); };
  TW.onmessage = (e) => { const q = twQ.get(e.data.id); twQ.delete(e.data.id); if (q) q(e.data.err ? null : e.data); }; TW.onerror = dead; } catch (e) { TW = null; }
async function texFill(t, size) {
  const b = await (await fetch(t.userData.u)).blob();
  if (TW) { const m = await new Promise((res) => { const id = ++twId; twQ.set(id, res); TW.postMessage({ id, b, size }); }); if (m) return { data: new Uint8Array(m.d), width: m.w, height: m.h }; }
  const o = { premultiplyAlpha: 'none', colorSpaceConversion: 'none' }; let im = await createImageBitmap(b, o);      // no worker allowed here: decode on the page
  if (im.width > size) { const q = await createImageBitmap(im, { ...o, resizeWidth: size, resizeHeight: size, resizeQuality: 'high' }); im.close(); im = q; }
  return im; }
function texUp(t, im) { t.dispose(); t.isDataTexture = !!im.data; t.image = im; t.onUpdate = () => { t.onUpdate = null; if (im.close) im.close(); else t.image = { data: null, width: im.width, height: im.height }; }; t.needsUpdate = true; renderer.initTexture(t); }
const nextFrame = () => new Promise((res) => { let d = false; const f = () => { if (!d) { d = true; res(); } }; requestAnimationFrame(f); setTimeout(f, 60); });
function ensureGun(g) {
  const L = LAZY[g]; if (!L) return Promise.resolve(); L.use = ++lazyN; if (L.p) return L.p;
  const Q = QSET[QUAL], cfg = GUNS[g];
  STREAM++; return (L.p = (async () => {
    sfxPrep(g); const ims = Promise.all(L.tex.map((t) => texFill(t, Q[t.userData.k]))); ims.catch(() => {});
    const ms = []; (await loadGun(g)).scene.traverse((o) => { if (o.isMesh) ms.push(o.geometry); });
    if (ms.length !== L.geo.length) throw new Error('guns.bin out of date for ' + g);
    for (let i = 0; i < ms.length; i++) { const G = L.geo[i].g, F = ms[i]; G.dispose(); for (const k in F.attributes) G.setAttribute(k, F.attributes[k]); G.setIndex(F.index); if (G.userData.screen) frontOnly(G);
      if (cfg.base && F.attributes.uv && F.index) G.setAttribute('tangent', await tangentsOf(F)); }
    if (L.drum) drumFill(g);
    const im = await ims; for (let i = 0; i < im.length; i++) { texUp(L.tex[i], im[i]); await nextFrame(); }   // one upload at a time: no frame hitch
    L.on = true; trimGuns(); })().catch((e) => { L.p = null; console.warn('gun stream', g, e); throw e; }).finally(() => { STREAM--; DYN.skip = performance.now() + 700; })); }
const gunHeld = (g) => (brOn() && BR.slots.some((q) => q && q.g === g)) || g === S.gun || g === S.incoming || g === S.want || g === S.loadWant || !!slotOf[g] || Object.values(occ).includes(g) || (gunRoots[g] && gunRoots[g].root.visible);
function dropGun(g) { const L = LAZY[g]; if (!L.on) return; L.on = false; L.p = null; if (L.drum) drumDrop(g);
  for (const { g: G, s } of L.geo) { G.dispose(); for (const k in G.attributes) G.deleteAttribute(k); G.setAttribute('position', s.p); G.setIndex(s.i); } for (const t of L.tex) { t.dispose(); t.image = null; t.version = 0; } }   // version 0 = "never filled": the shadow pass keeps a stale reference and would warn every frame
function trimGuns() { const on = Object.keys(LAZY).filter((g) => LAZY[g].on), idle = on.filter((g) => !gunHeld(g)).sort((a, b) => LAZY[a].use - LAZY[b].use); for (let n = on.length; n > QSET[QUAL].keep && idle.length; n--) dropGun(idle.shift()); }
let preN = 0;
async function preloadNear() { if (brOn() || menuOn()) return; const me = ++preN, g0 = S.gun, i = ORDER.indexOf(g0); for (let k = 0; k < QSET[QUAL].pre; k++) { await new Promise((r) => setTimeout(r, 500)); if (me !== preN || S.gun !== g0 || S.loadWant) return; await ensureGun(ORDER[(i + (k ? ORDER.length - 1 : 1)) % ORDER.length]).catch(() => {}); } }
function setQuality(q) { const sc0 = rScale(), old = POST; QUAL = q; POST = postFor(q); if (old) old.dispose(); if (!HQ) { renderer.setPixelRatio(1); setScale(sc0); } LIM = limFor(); try { localStorage.setItem('mr_q', q); } catch (e) {} for (const g in LAZY) if (LAZY[g].on && !gunHeld(g)) dropGun(g);
  for (const g in LAZY) if (LAZY[g].on) for (const t of LAZY[g].tex) texFill(t, QSET[q][t.userData.k]).then((im) => texUp(t, im)).catch(() => {}); hud(); }
const loadGun = async (g) => { const r = await fetch(g + '.glb?v=' + BUILD); if (!r.ok) throw new Error(g + '.glb ' + r.status); return loader.parseAsync(unpackGLB(await r.arrayBuffer()), ''); };   // plain GLB on disk, compact form in the cloud
window.__lazy = { L: LAZY, ensureGun, setQuality, ready: gunReady };
const load = (u) => new Promise((res, rej) => loader.load(u + '?v=' + BUILD, res, (e) => { if (e.total && !window.__fp) loadEl.textContent = `LOADING ${u}  ${Math.round(e.loaded / e.total * 100)}%`; }, rej));
const tex = (u, srgb) => { const t = tl.load(u + "?v=" + BUILD); t.flipY = false; t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace; t.anisotropy = Math.min(4, renderer.capabilities.getMaxAnisotropy()); return t; };
const glass = new THREE.MeshPhysicalMaterial({ color: 0x223040, metalness: 0, roughness: 0.05, transmission: 0.6, transparent: true, opacity: 0.5 });
const tintPane = new THREE.MeshStandardMaterial({ color: 0x78bcff, metalness: 0, roughness: 0.08, transparent: true, opacity: 0.32, depthWrite: false });   // OpticTint*: clear tinted toy shell (TTR)
const frostPane = new THREE.MeshStandardMaterial({ color: 0xe6eef2, metalness: 0, roughness: 0.22, transparent: true, opacity: 0.3, depthWrite: false });   // OpticFrost*: clear window over a circuit board (I-CANNON)
const SEG7 = ['abcdef', 'bc', 'abdeg', 'abcdg', 'bcfg', 'acdfg', 'acdefg', 'abc', 'abcdefg', 'abcdfg'];   // GlowSegA..G: 7-segment ammo counter
const dot = new THREE.MeshBasicMaterial({ color: 0xff3020, toneMapped: false }), glow = new THREE.MeshBasicMaterial({ color: 0x8a3dff, toneMapped: false });
const led = new THREE.MeshBasicMaterial({ color: 0xffc21a, toneMapped: false });
const glowMats = {};   // glowing energy cells (e.g. CLAYMORE-4): emissive, slightly see-through
// Legendary FX: every lfx gun gets its own glow + arc materials; lfxTick pulses the glow, makes the arcs crackle and surges both on each shot
const LFX = {};
function lfxMat(g, kind, c) { const L = LFX[g] || (LFX[g] = { surge: 0 });
  return L[kind] || (L[kind] = new THREE.MeshBasicMaterial({ color: c, transparent: true, opacity: 0.95, blending: kind === 'arc' ? THREE.AdditiveBlending : THREE.NormalBlending, depthWrite: kind !== 'arc', toneMapped: false })); }
function lfxTick(t, dt) { for (const g in LFX) { const L = LFX[g]; L.surge = Math.max(0, L.surge - dt * 2.5); if (g !== S.gun) continue;
  if (S.charging && GUNS[g].lfx) L.surge = Math.max(L.surge, Math.min(1.1, (S.time - S.chargeT) / 0.45));   // charge-up: glow ramps while it spools
  const p = 0.72 + 0.28 * Math.sin(t * 3.1) * Math.sin(t * 1.7 + 1) + L.surge;
  if (L.glow2) L.glow2.color.setHex(L.c2).multiplyScalar(Math.min(1.6, 0.9 + 0.1 * Math.sin(t * 2.3) + 0.6 * L.surge));   // Glow2*: steady second colour (coils)
  if (L.glow) L.glow.color.setHex(L.c || 0xffffff).multiplyScalar(Math.min(1.6, p));
  if (L.bar) { const n = Math.ceil(10 * Math.max(0, S.ammo[g] ?? 0) / (GUNS[g].mag || 1)); for (const k in L.bar) { L.bar[k].visible = +k < n; L.bar[k].color.setHex(+k < 3 && n <= 3 ? 0xff4040 : (L.c || 0xffffff)).multiplyScalar(Math.min(1.6, p)); } }   // GlowBar0..9: ammo bar, red when low
  if (L.seg) { const on = SEG7[Math.max(0, Math.min(9, S.ammo[g] ?? 0))]; for (const k in L.seg) { L.seg[k].visible = on.includes(k.toLowerCase()); L.seg[k].color.setHex(L.c || 0xffffff).multiplyScalar(Math.min(1.6, p)); } }   // digit shows rounds left
  if (L.alt) { const on = (Math.floor(t * 3.2) % 2 === 1) || L.surge > 0.35; L.alt.color.setHex(L.c2).multiplyScalar(on ? 1.4 : 0.12); if (L.glow) L.glow.color.multiplyScalar(on ? 0.35 : 1); }   // GlowAlt*: police-style flasher alternating with the main glow
  if (L.arc) { const on = Math.random() < 0.55 + L.surge; L.arc.opacity = on ? 0.5 + Math.random() * 0.5 : 0.04; L.arc.color.setHex(L.c).lerp(new THREE.Color(0xffffff), Math.random() * 0.5 + L.surge * 0.4); } } }
window.__LFX = LFX;
// Tube energy (cfg.tubes: Blender-mm control points per glass tube). Two jagged lightning strands crackle inside every tube and
// bright plasma pulses flow from the drum to the rear cell; both surge on each shot. Geometry buffers are rewritten in place, so the
// first-person clone (which shares geometry) animates too.
const TFX = {};
const TUBEDEF = { mgd: { tubes: [[[-72,0,-97],[-250,0,-97],[-430,0,-97],[-504,0,-97]]], r: 26, core: 0xe8d0ff }, gry: { tubes: [[[-84,21.7,15.2],[-168,21.7,15.2],[-254,21.7,15.2]],[[-84,-21.7,15.2],[-168,-21.7,15.2],[-254,-21.7,15.2]],[[-84,24.0,-11.2],[-168,24.0,-11.2],[-254,24.0,-11.2]],[[-84,-24.0,-11.2],[-168,-24.0,-11.2],[-254,-24.0,-11.2]]], r: 8, core: 0xd8fcff }, fac: { tubes: [[[-160,27.8,-9.5],[-185,27.8,-9.5],[-215,27.8,-9.5],[-254,27.0,-9.5]],[[-379,25,-46.6],[-410,33.6,-33.8],[-424,36,-22.5],[-433,34.6,-13.6],[-440,29.6,-7.4],[-448,24.6,-1],[-486,22,2.8]],[[-424,17,-23.6],[-450,17,-23.6],[-475,17,-23.6],[-494,17,-23.6]],[[-436,6.5,24],[-460,6.5,24],[-485,6.5,24],[-508,6.5,24]],[[-160,-27.8,-9.5],[-185,-27.8,-9.5],[-215,-27.8,-9.5],[-254,-27.0,-9.5]],[[-379,-25,-46.6],[-410,-33.6,-33.8],[-424,-36,-22.5],[-433,-34.6,-13.6],[-440,-29.6,-7.4],[-448,-24.6,-1],[-486,-22,2.8]],[[-424,-17,-23.6],[-450,-17,-23.6],[-475,-17,-23.6],[-494,-17,-23.6]],[[-436,-6.5,24],[-460,-6.5,24],[-485,-6.5,24],[-508,-6.5,24]]], r: 6, core: 0xffd060 }, elk: { tubes: [[[-70, 0, 14.5], [-96, 0, 14.5], [-124, 0, 14.5], [-150, 0, 14.5]]], r: 15, core: 0xe0ffff }, eac: { tubes: [[[-160,27.8,-9.5],[-185,27.8,-9.5],[-215,27.8,-9.5],[-254,27.0,-9.5]],[[-379,25,-46.6],[-410,33.6,-33.8],[-424,36,-22.5],[-433,34.6,-13.6],[-440,29.6,-7.4],[-448,24.6,-1],[-486,22,2.8]],[[-424,17,-23.6],[-450,17,-23.6],[-475,17,-23.6],[-494,17,-23.6]],[[-436,6.5,24],[-460,6.5,24],[-485,6.5,24],[-508,6.5,24]],[[-160,-27.8,-9.5],[-185,-27.8,-9.5],[-215,-27.8,-9.5],[-254,-27.0,-9.5]],[[-379,-25,-46.6],[-410,-33.6,-33.8],[-424,-36,-22.5],[-433,-34.6,-13.6],[-440,-29.6,-7.4],[-448,-24.6,-1],[-486,-22,2.8]],[[-424,-17,-23.6],[-450,-17,-23.6],[-475,-17,-23.6],[-494,-17,-23.6]],[[-436,-6.5,24],[-460,-6.5,24],[-485,-6.5,24],[-508,-6.5,24]]], r: 6.5 } };   // kept outside the spliced GUNS entries so leg_insert never drops it
let TFXSPR = null;
function tfxSprite() { if (TFXSPR) return TFXSPR; const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d');
  const g = x.createRadialGradient(32, 32, 0, 32, 32, 32); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(0.25, 'rgba(200,240,255,0.85)'); g.addColorStop(1, 'rgba(0,0,0,0)');
  x.fillStyle = g; x.fillRect(0, 0, 64, 64); return (TFXSPR = new THREE.CanvasTexture(c)); }
function buildTubeFx(name, cfg, root) {
  const D = TUBEDEF[name], N = 40, P = 3, curves = D.tubes.map((tb) => new THREE.CatmullRomCurve3(tb.map(([x, y, z]) => new THREE.Vector3(x / 1000, z / 1000, -y / 1000))));
  const frames = curves.map((c) => { const pts = [], nrm = []; for (let i = 0; i <= N; i++) { const u = i / N, p = c.getPoint(u), t = c.getTangent(u);
    const a = new THREE.Vector3(0, 1, 0).cross(t).normalize(); if (a.lengthSq() < 1e-6) a.set(1, 0, 0); nrm.push([a, t.clone().cross(a).normalize()]); pts.push(p); } return { pts, nrm }; });
  const arcGeo = new THREE.BufferGeometry(); arcGeo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(curves.length * 2 * N * 2 * 3), 3));
  const arc = new THREE.LineSegments(arcGeo, new THREE.LineBasicMaterial({ color: cfg.gcol || 0x60e0ff, transparent: true, opacity: 0.9, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
  const ptGeo = new THREE.BufferGeometry(); ptGeo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(curves.length * P * 3), 3));
  const pts = new THREE.Points(ptGeo, new THREE.PointsMaterial({ color: D.core || 0xd8f6ff, size: D.void ? 0.034 : 0.026, map: tfxSprite(), transparent: true, opacity: 0.95, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
  const fx = [arc, pts];
  if (D.void) fx.push(new THREE.Points(ptGeo, new THREE.PointsMaterial({ color: 0x07000f, size: 0.014, map: tfxSprite(), transparent: true, opacity: 0.95, depthWrite: false, depthTest: false, toneMapped: false })));   // void: dark singularity inside each pulse
  for (const o of fx) { o.frustumCulled = false; o.renderOrder = 3 + fx.indexOf(o); o.castShadow = false; o.name = 'TubeFx'; root.add(o); }
  TFX[name] = { curves, frames, arcGeo, ptGeo, arc, pts, N, P, ph: curves.map((_, i) => i * 0.23), acc: 0, R: (D.r || 9) * 0.0006 };
  tfxTick(0, 1 / 30, name);
}
function tfxTick(t, dt, only) { for (const g in TFX) { if (only ? g !== only : g !== S.gun) continue; const F = TFX[g], L = LFX[g] || { surge: 0 }, sg = L.surge || 0;
  for (let k = 0; k < F.ph.length; k++) F.ph[k] = (F.ph[k] + dt * (0.55 + 2.4 * sg) * (1 + 0.15 * k)) % 1;
  const pp = F.ptGeo.attributes.position.array; let j = 0;
  F.curves.forEach((c, k) => { for (let q = 0; q < F.P; q++) { const p = c.getPoint((F.ph[k] + q / F.P) % 1); pp[j++] = p.x; pp[j++] = p.y; pp[j++] = p.z; } });
  F.ptGeo.attributes.position.needsUpdate = true; F.pts.material.size = 0.024 + 0.016 * sg + 0.003 * Math.random();
  F.acc += dt; if (F.acc < 1 / 40 && !only) continue; F.acc = 0;   // lightning re-strikes ~40x a second
  const a = F.arcGeo.attributes.position.array; let i = 0;
  F.frames.forEach(({ pts, nrm }) => { for (let s = 0; s < 2; s++) { let ox = 0, oy = 0, prev = null;
    for (let n = 0; n <= F.N; n++) { const amp = F.R * (n === 0 || n === F.N ? 0.2 : 1) * (0.6 + 0.8 * sg);
      ox = THREE.MathUtils.clamp(ox * 0.55 + (Math.random() - 0.5) * amp, -F.R, F.R); oy = THREE.MathUtils.clamp(oy * 0.55 + (Math.random() - 0.5) * amp, -F.R, F.R);
      const [na, nb] = nrm[n], p = pts[n], v = [p.x + na.x * ox + nb.x * oy, p.y + na.y * ox + nb.y * oy, p.z + na.z * ox + nb.z * oy];
      if (prev) { a.set(prev, i); a.set(v, i + 3); i += 6; } prev = v; } } });
  F.arcGeo.attributes.position.needsUpdate = true;
  F.arc.material.opacity = Math.random() < 0.88 + sg ? 0.55 + 0.45 * Math.random() : 0.12; F.arc.material.color.setHex(GUNS[g].gcol || 0x60e0ff).lerp(new THREE.Color(0xffffff), 0.25 + 0.5 * Math.random() * (0.4 + sg)); } }
window.__TFX = TFX; window.__tfxTick = tfxTick;
// Vent fire (Let There Be Light): real particle flames pouring out of the gun's vents. Simulated in gun space so the same shared
// geometry shows on the third-person gun AND the first-person clone; world physics is brought into gun space every frame:
// buoyancy along world-up, inertia from the gun's own acceleration (flames trail when you turn/run), drag, curl-ish turbulence,
// and a cooling colour ramp white -> yellow -> orange -> red -> soot. Each shot blasts a burst out of every vent.
// vents: [x, y, z, half-length x, half-height z, weight] in Blender mm (normal = sign of y, out of the side).
const FIREDEF = { ltl: { vents: [[-78, 29, 2, 28, 7, 1.2], [-150, 29, 2, 29, 7, 1.2], [-225, 29, 2, 29, 7, 1.2], [-300, 29, 2, 29, 7, 1.2],
  [-113, 37, -60, 30, 16, 0.6], [-575, 25, -50, 70, 20, 0.7]], rate: 130, burst: 110, N: 1000, sz: 0.34, sp: 0.35 },
  mgc: { vents: [[-78, 29, 2, 28, 7, 1.2], [-157, 29, 2, 28, 7, 1.2], [-240, 29, 2, 28, 7, 1.2], [-322, 29, 2, 26, 7, 1.2],
    [-124, 40, -64, 34, 14, 0.5], [-575, 28, -50, 60, 18, 0.6], [-18, 7, 40, 8, 6, 0.4]], rate: 130, burst: 110, N: 1000, sz: 0.34, sp: 0.35 } };
const FIRE = {}; let FIRESPR = null;
function fireSprite() { if (FIRESPR) return FIRESPR; const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d');
  const g = x.createRadialGradient(32, 32, 0, 32, 32, 32); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(0.35, 'rgba(255,255,255,0.55)'); g.addColorStop(1, 'rgba(255,255,255,0)');
  x.fillStyle = g; x.fillRect(0, 0, 64, 64); return (FIRESPR = new THREE.CanvasTexture(c)); }
function buildFireFx(name, cfg, root) {
  const D = FIREDEF[name], N = D.N, geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(N * 3), 3)); geo.setAttribute('color', new THREE.BufferAttribute(new Float32Array(N * 3), 3));
  geo.setAttribute('aSize', new THREE.BufferAttribute(new Float32Array(N), 1)); geo.setAttribute('aAlpha', new THREE.BufferAttribute(new Float32Array(N), 1));
  const mat = new THREE.ShaderMaterial({ uniforms: { map: { value: fireSprite() }, uScale: { value: 620 } }, vertexColors: true, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false,
    vertexShader: 'attribute float aSize; attribute float aAlpha; varying vec3 vC; varying float vA; uniform float uScale; void main(){ vC = color; vA = aAlpha; vec4 mv = modelViewMatrix * vec4(position, 1.0); gl_Position = projectionMatrix * mv; gl_PointSize = min(90.0, aSize * uScale / max(0.05, -mv.z)); }',
    fragmentShader: 'uniform sampler2D map; varying vec3 vC; varying float vA; void main(){ vec4 t = texture2D(map, gl_PointCoord); if (vA <= 0.002) discard; gl_FragColor = vec4(vC * t.rgb, t.a * vA); }' });
  const pts = new THREE.Points(geo, mat); pts.frustumCulled = false; pts.renderOrder = 6; pts.name = 'FireFx'; root.add(pts);
  const vents = D.vents.flatMap(([x, y, z, hx, hz, w]) => [[x, y, z, hx, hz, w, 1], [x, -y, z, hx, hz, w, -1]]), wsum = vents.reduce((a, v) => a + v[5], 0);
  FIRE[name] = { D, N, geo, pts, vents, wsum, p: new Float32Array(N * 3), v: new Float32Array(N * 3), age: new Float32Array(N), life: new Float32Array(N), s0: new Float32Array(N), head: 0, acc: 0, burst: 0,
    lastP: null, lastV: new THREE.Vector3(), t: 0 };
}
const _vfq = new THREE.Quaternion(), _vfp = new THREE.Vector3(), _vfs = new THREE.Vector3(), _vfu = new THREE.Vector3(), _vfa = new THREE.Vector3(), _vfv = new THREE.Vector3();
function fireSpawn(F, fast) { const vt = F.vents; let r = Math.random() * F.wsum, k = 0; while (k < vt.length - 1 && (r -= vt[k][5]) > 0) k++;
  const [x, y, z, hx, hz, , sg] = vt[k], i = F.head; F.head = (F.head + 1) % F.N; const o = i * 3;
  // gun space = (x, z, -y) / 1000 ; the vent normal is +-Y in Blender -> -+Z in gun space
  F.p[o] = (x + (Math.random() * 2 - 1) * hx) / 1000; F.p[o + 1] = (z + (Math.random() * 2 - 1) * hz) / 1000; F.p[o + 2] = -(y + 2) / 1000;
  const sp = (fast ? 1.1 + Math.random() * 1.4 : 0.28 + Math.random() * 0.45) * (F.D.sp || 1);
  F.v[o] = (Math.random() - 0.5) * 0.25 + (fast ? (Math.random() - 0.3) * 0.8 : 0); F.v[o + 1] = (Math.random() - 0.3) * 0.25; F.v[o + 2] = -sg * sp;
  F.age[i] = 0; F.life[i] = fast ? 0.3 + Math.random() * 0.3 : 0.35 + Math.random() * 0.35; F.s0[i] = ((fast ? 0.075 : 0.05) + Math.random() * 0.04) * (F.D.sz || 1); }
function fireTick(t, dt) { for (const g in FIRE) { const F = FIRE[g], on = g === S.gun, vbr = window.__fp && window.__fp.vb && window.__fp.vb[g + '_root'];
  if (vbr && !F.fpPts) vbr.traverse((o) => { if (o.name === 'FireFx') F.fpPts = o; });
  F.pts.visible = on && !S.fp; if (F.fpPts) F.fpPts.visible = on && !!S.fp;   // each view draws only its own copy
  if (!on) { F.lastP = null; continue; }
  dt = Math.min(dt, 0.05); F.t += dt;
  const vb = window.__vfp && window.__vfp.vb, root = (S.fp && vb && vb[g + '_root']) || (gunRoots[g] && gunRoots[g].root); if (!root) continue;
  root.updateWorldMatrix(true, false); root.matrixWorld.decompose(_vfp, _vfq, _vfs); const qi = _vfq.clone().invert(), sc = _vfs.x || 1;
  _vfu.set(0, 1, 0).applyQuaternion(qi);                                                        // world up, in gun space
  if (F.lastP && dt > 0) { _vfv.copy(_vfp).sub(F.lastP).divideScalar(dt); _vfa.copy(_vfv).sub(F.lastV).divideScalar(dt).clampLength(0, 40); F.lastV.copy(_vfv); } else { _vfa.set(0, 0, 0); F.lastV.set(0, 0, 0); }
  F.lastP = (F.lastP || new THREE.Vector3()).copy(_vfp); _vfa.applyQuaternion(qi).multiplyScalar(-0.85 / sc);                    // fictitious force: flames lag the gun's motion
  const L = LFX[g] || { surge: 0 }; F.acc += dt * F.D.rate * (1 + 2.5 * (L.surge || 0)); while (F.acc >= 1) { F.acc -= 1; fireSpawn(F, false); }
  if (F.burst > 0) { const n = Math.min(F.burst, Math.ceil(F.D.burst * dt * 12)); for (let k = 0; k < n; k++) fireSpawn(F, true); F.burst -= n; }
  const P = F.geo.attributes.position.array, C = F.geo.attributes.color.array, Z = F.geo.attributes.aSize.array, A = F.geo.attributes.aAlpha.array, drag = Math.exp(-3.2 * dt), tt = F.t;
  for (let i = 0; i < F.N; i++) { const o = i * 3; if (F.life[i] <= 0) { A[i] = 0; Z[i] = 0; continue; }
    const age = (F.age[i] += dt), k = age / F.life[i]; if (k >= 1) { F.life[i] = 0; A[i] = 0; Z[i] = 0; continue; }
    const heat = 1 - k, px = F.p[o], py = F.p[o + 1], pz = F.p[o + 2];
    const bx = _vfu.x * 1.25 * heat, by = _vfu.y * 1.25 * heat, bz = _vfu.z * 1.25 * heat;           // buoyancy: hot gas rises along world up
    const tx = Math.sin(py * 31 + tt * 7.1 + i) * 0.9, ty = Math.sin(pz * 27 + tt * 5.7 + i * 0.7) * 0.6, tz = Math.sin(px * 29 + tt * 6.3 + i * 1.3) * 0.9;   // turbulence
    F.v[o] = (F.v[o] + (bx + tx + _vfa.x) * dt) * drag; F.v[o + 1] = (F.v[o + 1] + (by + ty + _vfa.y) * dt) * drag; F.v[o + 2] = (F.v[o + 2] + (bz + tz + _vfa.z) * dt) * drag;
    P[o] = F.p[o] = px + F.v[o] * dt; P[o + 1] = F.p[o + 1] = py + F.v[o + 1] * dt; P[o + 2] = F.p[o + 2] = pz + F.v[o + 2] * dt;
    let r, gg, b;                                                                              // cooling ramp
    if (k < 0.12) { const u = k / 0.12; r = 1; gg = 0.95 - 0.2 * u; b = 0.75 - 0.55 * u; }
    else if (k < 0.45) { const u = (k - 0.12) / 0.33; r = 1; gg = 0.75 - 0.4 * u; b = 0.2 - 0.17 * u; }
    else if (k < 0.75) { const u = (k - 0.45) / 0.3; r = 1 - 0.45 * u; gg = 0.35 - 0.27 * u; b = 0.03; }
    else { const u = (k - 0.75) / 0.25; r = 0.55 * (1 - u) + 0.08 * u; gg = 0.08 * (1 - u) + 0.05 * u; b = 0.03; }
    C[o] = r * 1.7; C[o + 1] = gg * 1.5; C[o + 2] = b * 1.3; A[i] = Math.min(1, age / 0.04) * Math.pow(1 - k, 0.8) * (S.ads && F.D.sz ? 0.35 : 1); Z[i] = F.s0[i] * (1 + 1.8 * k) * sc; }
  for (const a of ['position', 'color', 'aSize', 'aAlpha']) F.geo.attributes[a].needsUpdate = true; } }
function fireVis() { for (const g in FIRE) { const F = FIRE[g], on = g === S.gun; F.pts.visible = on && !S.fp; if (F.fpPts) F.fpPts.visible = on && !!S.fp; } }
function fireBurst(g) { if (FIRE[g]) FIRE[g].burst += FIRE[g].D.burst; }
window.__FIRE = FIRE; window.__fireTick = fireTick;
// Mythic moving parts by GLB node name: Spin* (rolls about the bore axis, spins up on each shot), Recoil* (snaps back along the bore),
// Pulse* (breathes with the glow). Works on the third-person gun and the first-person clone (fp.vb).
const MOVC = {}, MOVR = {}, IDX = { srk: Math.PI / 3, cqc: Math.PI / 4 };   // IDX: revolver cylinders click round one chamber per shot
function movTick(t, dt) { const g = S.gun; if (!g || TIER[g] !== 'mythic') return;
  const roots = [bones[g + '_root'] || (MOVR[g] ??= man.getObjectByName(g + '_root')), window.__fp && window.__fp.vb && window.__fp.vb[g + '_root']].filter(Boolean);
  const since = S.time - (S.shotAt ?? -9), kick = Math.max(0, 1 - since / 0.09) * (since >= 0 ? 1 : 0), L = LFX[g] || { surge: 0 };
  for (const r of roots) { let c = MOVC[r.uuid]; if (!c) { c = MOVC[r.uuid] = []; r.traverse((o) => { if (o !== r && /(Spin(?!e)|Recoil|Pulse)/.test(o.name) && !(g === 'cqc' && o.name === 'RecoilPump')) c.push({ o, p: o.position.clone(), s: o.scale.clone(), q: o.quaternion.clone(), a: 0 }); }); }
    for (const m of c) { const n = m.o.name;
      const R = window.__mrl && window.__mrl.g === g && window.__mrl.part === n ? window.__mrl : null, rb = R ? Math.sin(Math.PI * Math.min(1, Math.max(0, (R.p - 0.2) / 0.6))) : 0;
      if (IDX[g] && n.includes('Spin')) { const st = IDX[g];         // revolver: one chamber per shot, free spin when flicked on reload
        if (S.shotAt !== m.sh) { m.sh = S.shotAt; if (since >= 0 && since < 0.5) m.to = (m.to || 0) + st; }
        if (R) { m.a = (m.to || 0) + 4 * Math.PI * (1 - Math.pow(1 - Math.min(1, Math.max(0, (R.p - 0.15) / 0.8)), 3)); }
        else { const u = Math.min(1, Math.max(0, (since - 0.15) / 0.13)), e = u * u * (3 - 2 * u); m.a = (m.to || 0) - (since < 0.5 ? (1 - e) * st : 0); }
        m.o.quaternion.copy(m.q).multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1, 0, 0), m.a)); }
      else if (IDX[g] && n.includes('Recoil')) { const u = since < 0.15 ? 0 : since < 0.28 ? (since - 0.15) / 0.13 : Math.max(0, 1 - (since - 0.28) / 0.14);   // hammer thumbed back as the cylinder turns
        m.o.quaternion.copy(m.q).multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 0, 1), 0.5 * u * u * (3 - 2 * u))); }
      else if (n.includes('SpinCog')) {       // TIMES UP: the clockwork ticks over in seconds, whirls after a shot and runs backwards on a reload; meshing cogs turn opposite ways at the ratio of their teeth
        const w = 1.05 * (S.time % 0.5 < 0.12 ? 2.6 : 0.25) + 16 * Math.max(0, 1 - since / 0.6), big = /CogA/.test(n), left = /L$/.test(n); m.a += dt * (S.reloadKind === g ? -9 : w) * (big ? 1 : -2.2);
        m.o.quaternion.copy(m.q).multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 0.3015, left ? -0.9535 : 0.9535), left ? -m.a : m.a)); }
      else if (n.includes('Spin')) { m.a += dt * (1.2 + 14 * Math.max(0, 1 - since / 0.8) + (R ? (R.kind === 'twist' ? 6 : 22) * rb : 0)) * (/Rev/.test(n) ? -1 : 1); m.o.quaternion.copy(m.q).multiply(new THREE.Quaternion().setFromAxisAngle(/Helm/.test(n) ? new THREE.Vector3(0, 0, 1) : new THREE.Vector3(1, 0, 0), m.a)); }   // a ship's wheel turns on an axle across the gun
      else if (n.includes('Recoil') && R && R.kind === 'bolt' && window.__boltProf) { const b = window.__boltProf(R.p); m.o.position.set(m.p.x - 0.07 * b.back, m.p.y, m.p.z); m.o.quaternion.copy(m.q).multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1, 0, 0), -1.1 * b.lift)); }
      else if (n.includes('Recoil')) { if (!m.o.quaternion.equals(m.q)) m.o.quaternion.copy(m.q); m.o.position.set(m.p.x - kick * 0.022 - rb * (R && R.kind === 'rack' ? 0.06 : 0.04), m.p.y, m.p.z); }
      else { const k = 1 + 0.06 * Math.sin(t * 4.2) + 0.12 * (L.surge || 0) + 0.15 * kick; m.o.scale.copy(m.s).multiplyScalar(k); } } } }
window.__movTick = movTick;
// slot reels (CANT STOP WINNING): angle = -idx * 45 deg about the bore puts strip symbol idx on the left-side payline;
// during the reload each reel runs forward through whole turns and decelerates onto its new symbol with a small bounce
const SLOTQ = {};
function slotTick() { const g = S.gun; if (g !== 'csw') return;
  const roots = [bones[g + '_root'] || (MOVR[g] ??= man.getObjectByName(g + '_root')), window.__fp && window.__fp.vb && window.__fp.vb[g + '_root']].filter(Boolean);
  const sl = S.slot, R = sl ? S.time - sl.t0 : -1, k = sl && S.reloadDur ? S.reloadDur / RL_SLOT.D : 1, step = Math.PI / 4;
  for (const r of roots) for (let i = 0; i < 3; i++) { const o = r.getObjectByName('Reel' + (i + 1)); if (!o) continue;
    const q0 = SLOTQ[o.uuid] || (SLOTQ[o.uuid] = o.quaternion.clone());
    let idx = (S.slotIdx || [0, 0, 0])[i];
    if (sl && S.reloadKind === g && R >= 0) { const [t0, t1] = RL_SLOT.spin[i].map((t) => t * k), d = (sl.to[i] - sl.from[i] + 8) % 8 + 8 * sl.turns[i];
      if (R < t0) idx = sl.from[i];
      else if (R < t1) { const u = (R - t0) / (t1 - t0), e = 1 - Math.pow(1 - u, 3), b = u > 0.86 ? 0.18 * Math.sin((u - 0.86) / 0.14 * Math.PI) : 0; idx = sl.from[i] + d * e + b; }
      else idx = sl.from[i] + d; }
    o.quaternion.copy(q0).multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1, 0, 0), -idx * step)); } }
window.__slotTick = slotTick;
const glowMat = (c) => glowMats[c] || (glowMats[c] = new THREE.MeshStandardMaterial({ color: 0x0c1a00, emissive: c, emissiveIntensity: 1.6, roughness: 0.12, metalness: 0, transparent: true, opacity: 0.92 }));
const decal = new THREE.MeshStandardMaterial({ color: 0xd8d2c0, roughness: 0.6, polygonOffset: true, polygonOffsetFactor: -2, transparent: true, opacity: 0.85 });

// Machino palette (the Blender LP shaders are procedural node trees glTF can't carry): [albedo, roughness, metalness, emissive]
const PAL = {
  strap_leather: [0x3a2416, 0.62, 0], belt_leather: [0x33200f, 0.55, 0], boot_leather: [0x3b2717, 0.6, 0], boot_sole: [0x1a1714, 0.9, 0],
  glove_leather: [0x2e1e14, 0.58, 0], neck_leather: [0x2f2016, 0.65, 0], pants_leather: [0x3d3a22, 0.66, 0], shirt_leather: [0x4a3c32, 0.78, 0],
  vest_leather: [0x3d2616, 0.52, 0], lace_cord: [0xbcb6a8, 0.85, 0], sock_knit: [0x4a2a22, 0.9, 0], elbow_pad: [0x5a5c5e, 0.4, 0.8],
  gunmetal: [0x3c3f43, 0.38, 0.9], silver: [0x9a9ea4, 0.3, 1], white_silver: [0xc9cbcd, 0.36, 0.6], ring_silver: [0xc0c4c8, 0.22, 1], eyelet: [0x8a8c8e, 0.3, 1],
  gauntlet_steel: [0x7e8287, 0.32, 1], ankle_steel: [0x6e7277, 0.35, 1], mustard_olive: [0x7d6c2c, 0.5, 0.2], charcoal_paint: [0x26282a, 0.55, 0.3],
  cyan_paint: [0x2a9aa6, 0.42, 0.3], olive_horn: [0x5a5a42, 0.5, 0.2], pauldron_dark: [0x2c2d2f, 0.45, 0.6], mouth_cavity: [0x111214, 0.8, 0],
  eye_socket: [0x0b0c0d, 0.7, 0], optic_cyan: [0x40f0ff, 0.2, 0, 0x30e8ff], optic_core: [0xe0ffff, 0.2, 0, 0x9ffcff], TMP_MAG: [0x2a2c2e, 0.45, 0.8],
};
let man, mixer, clips = {}, bones = {};
// ---- hand grips: each gun's correct two-hand grip, read from the original hand-made aim pose (hands placed on grip + handguard)
const GRIP = {};           // gun -> { root, L: Matrix4 (left hand in gun-root space), R: Matrix4 (right hand), fingers: {bone: quat} }
const FING = /^mixamorig(Left|Right)Hand(Thumb|Index|Middle|Ring|Pinky)[123]$/;
const _m2b = new THREE.Matrix4(), _m1 = new THREE.Matrix4(), _m2 = new THREE.Matrix4(), _va = new THREE.Vector3(), _vb = new THREE.Vector3(), _vc = new THREE.Vector3(), _vt = new THREE.Vector3(), _qa = new THREE.Quaternion(), _qb = new THREE.Quaternion();
function captureGrips() {            // grips come from grips.js (no old clips needed)
  const M = (e) => new THREE.Matrix4().fromArray(e), Q = (a) => new THREE.Quaternion(...a);
  for (const g of ORDER) { const d = GRIPS[g], fingers = {};
    for (const [side, set] of [['Left', d.F], ['Right', RIGHT_FINGERS]]) for (const f in set) set[f].forEach((q, i) => { fingers[`mixamorig${side}Hand${f}${i + 1}`] = Q(q); });
    GRIP[g] = { root: man.getObjectByName(g + '_root'), L: M(d.L), rootLocal: M(d.rootLocal), fingers }; }
}
// world-space rotate a bone by quaternion dq (about its own head)
function rotWorld(b, dq) { b.getWorldQuaternion(_qa); _qa.premultiply(dq); b.parent.getWorldQuaternion(_qb).invert(); b.quaternion.copy(_qb.multiply(_qa)); b.updateMatrixWorld(true); }
// analytic two-bone IK: put the hand (c) on target t, keeping the animated elbow bend plane
// third-person copy of fp.js's solved support hand for guns flagged with hold.lp (pump shotguns): GL = LO * roll(r about the bore
// line through the muzzle) * G.L, fingers from handpose.json L. Cached per gun.
const CRADLE = {};
function cradleOf(g, root) {
  const h = HOLDT[g]; if (!h || !h.lp || !HANDT[g] || !HANDT[g].L || !GRIP[g]) return null;
  if (CRADLE[g]) return CRADLE[g];
  const mz = bones[g + '_muzzle']; if (!mz) return null;
  root.updateMatrixWorld(true); const m = root.worldToLocal(mz.getWorldPosition(new THREE.Vector3()));
  const M = new THREE.Matrix4().makeTranslation(...(h.lo || [0, 0, 0])).multiply(new THREE.Matrix4().makeTranslation(m.x, 0, m.z))
    .multiply(new THREE.Matrix4().makeRotationY(h.r || 0)).multiply(new THREE.Matrix4().makeTranslation(-m.x, 0, -m.z)).multiply(GRIP[g].L);
  const F = {}; for (const n in HANDT[g].L) F[n] = new THREE.Quaternion().fromArray(HANDT[g].L[n]);
  return (CRADLE[g] = { M, F });
}
function twoBoneIK(up, lo, hand, t, w) {
  up.getWorldPosition(_va); lo.getWorldPosition(_vb); hand.getWorldPosition(_vc);
  const lab = _vb.distanceTo(_va), lbc = _vc.distanceTo(_vb), lat = THREE.MathUtils.clamp(_vt.copy(t).sub(_va).length(), 0.01, (lab + lbc) * 0.999);
  const axis = new THREE.Vector3().subVectors(_vb, _va).cross(new THREE.Vector3().subVectors(_vc, _vb));
  if (axis.lengthSq() < 1e-8) axis.set(0, 0, 1); axis.normalize();
  const cur = new THREE.Vector3().subVectors(_vc, _va).angleTo(new THREE.Vector3().subVectors(_vb, _va)) || 0;
  const curB = new THREE.Vector3().subVectors(_va, _vb).angleTo(new THREE.Vector3().subVectors(_vc, _vb));
  const wantA = Math.acos(THREE.MathUtils.clamp((lab * lab + lat * lat - lbc * lbc) / (2 * lab * lat), -1, 1));
  const wantB = Math.acos(THREE.MathUtils.clamp((lab * lab + lbc * lbc - lat * lat) / (2 * lab * lbc), -1, 1));
  rotWorld(lo, new THREE.Quaternion().setFromAxisAngle(axis, (curB - wantB) * w));
  hand.getWorldPosition(_vc);
  const d = new THREE.Quaternion().setFromUnitVectors(_vc.sub(_va).normalize(), _vt.copy(t).sub(_va).normalize());
  rotWorld(up, new THREE.Quaternion().slerp(d, w));
}
// ---- shoulders: a collarbone never hangs below its natural line (measured in the chest's own frame, so leaning is fine).
// Clips and the support-hand reach can drag it down; this lifts it back, keeps the hand where it was, and is undone before the next mixer step.
const SHF = { min: -9, soft: 5, bind: null, u: null, up: new THREE.Vector3(), q: new THREE.Quaternion(), d: new THREE.Vector3(), c: new THREE.Vector3(), a: new THREE.Vector3(), h: new THREE.Vector3(), q1: new THREE.Quaternion(), q2: new THREE.Quaternion() };
function chestUp() { return SHF.up.copy(Y_UP).applyQuaternion(SHF.q.copy(SHF.bind).premultiply(bones.mixamorigSpine2.getWorldQuaternion(SHF.q1))); }   // bind = inverse bind-pose chest turn
function clavDeg(side) { const c = bones['mixamorig' + side + 'Shoulder'].getWorldPosition(SHF.c), a = bones['mixamorig' + side + 'Arm'].getWorldPosition(SHF.a); return Math.asin(THREE.MathUtils.clamp(SHF.d.subVectors(a, c).normalize().dot(chestUp()), -1, 1)) * 57.29578; }
function shoulderSave() { SHF.u = ['Left', 'Right'].flatMap((s) => ['Shoulder', 'Arm', 'ForeArm', 'Hand'].map((n) => { const b = bones['mixamorig' + s + n]; return [b, b.quaternion.clone()]; })); }
const PHS = { on: false, rel: new THREE.Matrix4(), u: null };   // pistol hold this frame: already seated? gun relative to the hand, arm pose before it
function shoulderUndo() { if (PHS.u) for (const [b, q] of PHS.u) b.quaternion.copy(q); PHS.u = null; PHS.on = false; if (!SHF.u) return; for (const [b, q] of SHF.u) b.quaternion.copy(q); SHF.u = null; }
function shoulderFix() {
  if (!SHF.bind) return; if (!SHF.u) shoulderSave(); man.updateMatrixWorld(true);
  for (const s of ['Left', 'Right']) { const e = clavDeg(s), x = (SHF.min - e) / SHF.soft, lift = SHF.soft * (x > 20 ? x : Math.log1p(Math.exp(x))); if (lift < 0.05) continue;   // smooth floor: no pop when a clip crosses the line
    const sh = bones['mixamorig' + s + 'Shoulder'], ar = bones['mixamorig' + s + 'Arm'], fo = bones['mixamorig' + s + 'ForeArm'], ha = bones['mixamorig' + s + 'Hand'];
    const hp = ha.getWorldPosition(SHF.h).clone(), hq = ha.getWorldQuaternion(new THREE.Quaternion()), aq = ar.getWorldQuaternion(new THREE.Quaternion());
    const ax = SHF.d.clone().cross(SHF.up).normalize(); rotWorld(sh, SHF.q2.setFromAxisAngle(ax, lift / 57.29578));
    ar.quaternion.copy(sh.getWorldQuaternion(SHF.q1).invert().multiply(aq)); ar.updateMatrixWorld(true);
    twoBoneIK(ar, fo, ha, hp, 1); ha.quaternion.copy(fo.getWorldQuaternion(SHF.q1).invert().multiply(hq)); ha.updateMatrixWorld(true); }
}
window.__SHF = SHF; window.__shoulders = () => { man.updateMatrixWorld(true); return { L: +clavDeg('Left').toFixed(1), R: +clavDeg('Right').toFixed(1), ok: clavDeg('Left') > -15 && clavDeg('Right') > -15 }; };
let gripW = 0, seatW = 0;
const NOGRIP = /reload|death|hit_react|boxing|pistol_fire|climb_wall|mantle_/;          // left hand free (right hand still holds the gun)
const NOHOLD = /death|hit_react|boxing/;                                // gun not in the hand at all
const DRAW = /equip|holster/;
// how much the left hand should be on the gun during a draw / put-away: 0 while the gun swings, 1 once it is up
function drawPhase(act) {
  if (!act) return 1; const d = act.getClip().duration || 1, t = THREE.MathUtils.clamp(act.time / d, 0, 1);
  const prog = act.timeScale < 0 ? 1 - t : t;                           // 0 = start of the move as played
  const raising = /_equip$/.test(act.getClip().name.replace('_up', '')) ? act.timeScale > 0 : act.timeScale < 0;
  return raising ? THREE.MathUtils.smoothstep(prog, 0.6, 0.9) : 1 - THREE.MathUtils.smoothstep(prog, 0.1, 0.4);
}
let hW = 1;               // 1 = gun in the right hand, 0 = gun in its holster slot (draw / put-away grab timing)
const _mT = new THREE.Matrix4(), _sc = new THREE.Vector3(), _vt2 = new THREE.Vector3();
function applyGrips(dt, clipName, act) {
  const G = GRIP[S.gun]; if (!G) return; if (!G.root.parent) { parkGun(S.gun, false); if (!G.root.parent && PARKP.get(G.root)) PARKP.get(G.root).add(G.root); }
  let want = !clipName || NOGRIP.test(clipName) ? 0 : 1;
  if (clipName && DRAW.test(clipName)) want = drawPhase(act);
  const hold = clipName && !NOHOLD.test(clipName) ? 1 : 0;
  gripW = dt == null || DRAW.test(clipName || '') ? want : THREE.MathUtils.damp(gripW, want, 12, dt);
  seatW = dt == null ? hold : THREE.MathUtils.damp(seatW, hold, 20, dt);
  if (seatW < 0.01) return;
  // right hand: the gun sits in the right hand ...
  const rh = bones.mixamorigRightHand; rh.updateMatrixWorld(true);
  if (dt && S.reachW > 0.001 && S.curSlot) {                // reach: the hand goes to the holstered gun around the grab / release frame
    _m1.copy(bones[SLOT[S.curSlot][0]].matrixWorld).multiply(SLOTOFF[S.curSlot]).multiply(_mT.copy(G.rootLocal).invert());
    const hp = new THREE.Vector3(), hq = new THREE.Quaternion(); _m1.decompose(hp, hq, _sc);
    twoBoneIK(bones.mixamorigRightArm, bones.mixamorigRightForeArm, rh, hp, S.reachW);
    rh.getWorldQuaternion(_qa).slerp(hq, S.reachW); rh.parent.getWorldQuaternion(_qb).invert(); rh.quaternion.copy(_qb.multiply(_qa)); rh.updateMatrixWorld(true);
  }
  const PH = pgOf(S.gun), again = PH && PHS.on === S.gun;   // later passes in the same frame keep the seated hand (no creeping)
  _m1.copy(rh.matrixWorld).multiply(again ? PHS.rel : G.rootLocal);
  const r = G.root; _m2.copy(r.parent.matrixWorld).invert().multiply(_m1);
  const p = new THREE.Vector3(), q = new THREE.Quaternion(); _m2.decompose(p, q, _sc);
  r.position.lerp(p, seatW); r.quaternion.slerp(q, seatW);
  // ... unless the chest holds it while the right hand works the action (sniper bolt) ...
  if (S.freeW > 0.001) { _m1.copy(bones.mixamorigSpine2.matrixWorld).multiply(S.relM); _m2.copy(r.parent.matrixWorld).invert().multiply(_m1); _m2.decompose(p, q, _sc);
    r.position.lerp(p, S.freeW); r.quaternion.slerp(q, S.freeW); }
  // ... or it is still / already in its holster (before the grab frame of a draw, after the release frame of a put-away)
  if (hW < 0.999 && S.curSlot) { slotLocal(S.curSlot, r, p, q); r.position.lerp(p, 1 - hW); r.quaternion.slerp(q, 1 - hW); }
  r.updateMatrixWorld(true);
  if (S.freeW <= 0.001) S.relM.copy(bones.mixamorigSpine2.matrixWorld).invert().multiply(r.matrixWorld);
  for (const n in G.fingers) if (n.includes('RightHand')) bones[n].quaternion.slerp(G.fingers[n], seatW);
  // handguns: the gun keeps its place, the shooting hand re-seats behind the grip with its thumb over the top
  if (PH && !again && hW > 0.01 && S.freeW <= 0.001) { const w = seatW * hW; if (!PHS.u) PHS.u = ['Arm', 'ForeArm', 'Hand'].map((n) => { const b = bones['mixamorigRight' + n]; return [b, b.quaternion.clone()]; }); _m1.copy(r.matrixWorld).multiply(PH.H); _m1.decompose(p, q, _sc); twoBoneIK(bones.mixamorigRightArm, bones.mixamorigRightForeArm, rh, p, w);
    rh.getWorldQuaternion(_qa).slerp(q, w); rh.parent.getWorldQuaternion(_qb).invert(); rh.quaternion.copy(_qb.multiply(_qa)); rh.updateMatrixWorld(true); _m2.copy(r.parent.matrixWorld).invert().multiply(_m2b.copy(rh.matrixWorld).multiply(PH.HI)); _m2.decompose(p, q, _sc); r.position.lerp(p, w); r.quaternion.slerp(q, w); r.updateMatrixWorld(true);
    if (hW > 0.999) { PHS.on = S.gun; PHS.rel.copy(rh.matrixWorld).invert().multiply(r.matrixWorld); }
    const on = aiming() || S.trigger ? 1 : 0; for (const n in PH.R) bones[n].quaternion.slerp(PH.R[n], w); for (const n in PH.Ion) bones[n].quaternion.slerp((on ? PH.Ion : PH.Ioff)[n], w); }
  if (S.rhW > 0.001 && S.rhF) twoBoneIK(bones.mixamorigRightArm, bones.mixamorigRightForeArm, rh, S.rhF(_vt2), S.rhW);
  // left hand: IK onto the handguard / forend (rides the shotgun pump), or to a reload target (shell, speed-loader)
  const lw = gripW * hW * (1 - (S.fp ? 0 : S.wrH * S.wrW)), ow = S.lhW || 0;
  if (lw < 0.01 && ow < 0.01) { man.updateMatrixWorld(true); return; }
  _m1.copy(r.matrixWorld); if (GUNS[S.gun].pump || S.gun === 'shotgun') if (S.pumpY) _m1.multiply(_mT.makeTranslation(0, S.pumpY, 0));
  const cr = cradleOf(S.gun, r);   // pump shotguns: palm-up cradle under the forend, same hand transform + fingers as first person
  if (cr) _m1.multiply(cr.M); else _m1.multiply(PH && !PH.pump ? PH.LM : G.L); _m1.decompose(p, q, _sc);
  const pwT = PH && PH.pump ? S.pw || 0 : 0; if (PH && PH.pump) { _m1.copy(r.matrixWorld).multiply(PH.LM); const p2 = new THREE.Vector3(), q2 = new THREE.Quaternion(); _m1.decompose(p2, q2, _sc); p.lerp(p2, 1 - pwT); q.slerp(q2, 1 - pwT); }   // works the pump, then back to the two-hand hold
  if (cr) { // third-person arms sit further from long forends than the first-person rig: slide the cradle back along the bore
    // (gun-root +Y) until it is inside 97% of the arm's reach, so the hand stays on the underside instead of floating short
    const sh = bones.mixamorigLeftArm.getWorldPosition(_va), reach = 0.97 * (cr.len || (cr.len = sh.distanceTo(bones.mixamorigLeftForeArm.getWorldPosition(_vb)) + _vb.distanceTo(bones.mixamorigLeftHand.getWorldPosition(_vt))));
    { // support shoulder protracts toward a far forend (clavicle swings forward, up to ~0.45 rad) before the hand gives ground
      const cl = bones.mixamorigLeftShoulder;
      for (let i = 0; i < 9 && p.distanceTo(bones.mixamorigLeftArm.getWorldPosition(sh)) > reach; i++) {
        const c = cl.getWorldPosition(_vb), a = sh.clone().sub(c), b = p.clone().sub(c), u = chestUp(), k = a.clone().cross(b).dot(u); if (Math.abs(k) < 1e-5) break; const ax = u.clone().multiplyScalar(Math.sign(k));   // swings forward only, never down
       
        cl.getWorldQuaternion(_qa); _qb.setFromAxisAngle(ax.normalize(), 0.05).multiply(_qa); cl.parent.getWorldQuaternion(_qa).invert(); cl.quaternion.copy(_qa.multiply(_qb)); cl.updateMatrixWorld(true); }
      bones.mixamorigLeftArm.getWorldPosition(sh); }
    const back = _vc.set(0, 1, 0).transformDirection(r.matrixWorld);
    for (let i = 0; i < 40 && p.distanceTo(sh) > reach; i++) p.addScaledVector(back, 0.005); }
  if (ow > 0.001 && S.lhF) p.lerp(S.lhF(_vt2), ow);
  twoBoneIK(bones.mixamorigLeftArm, bones.mixamorigLeftForeArm, bones.mixamorigLeftHand, p, Math.max(lw, ow));
  const qw = lw * (1 - ow), lh = bones.mixamorigLeftHand;
  if (qw > 0.001) { lh.getWorldQuaternion(_qa).slerp(q, qw); lh.parent.getWorldQuaternion(_qb).invert(); lh.quaternion.copy(_qb.multiply(_qa)); lh.updateMatrixWorld(true);
    if (cr) { for (const n in cr.F) bones[n].quaternion.slerp(cr.F[n], qw); } else if (PH) { for (const n in PH.L) bones[n].quaternion.slerp(pwT > 0.01 ? _qb.copy(PH.L[n]).slerp(G.fingers[n], pwT) : PH.L[n], qw); } else for (const n in G.fingers) if (n.includes('LeftHand')) bones[n].quaternion.slerp(G.fingers[n], qw); }
  man.updateMatrixWorld(true);
}
// ---- holster slots: long guns across the back (two, crossed, one further out), sidearms on the thighs.
// Built once in the bind pose (Machino faces +Z, his right is -X): [parent bone, grip position, barrel direction, top-of-gun direction]
const SLOT = { A: ['mixamorigSpine2', [-0.08, 1.22, -0.21], [0.38, -0.92, 0], [0, 0, -1]], B: ['mixamorigSpine2', [0.08, 1.22, -0.27], [-0.38, -0.92, 0], [0, 0, -1]],   // low enough that stocks stay under the shoulder camera
  H: ['mixamorigRightUpLeg', [-0.2, 0.98, 0.03], [0, -0.97, 0.24], [0, 0.24, 0.97]], H2: ['mixamorigLeftUpLeg', [0.2, 0.98, 0.03], [0, -0.97, 0.24], [0, 0.24, 0.97]] };
const SLOTOFF = {}, SLOTH = {};      // SLOTH: per-character shifts, so guns clear thicker armour and pouches
function buildSlots() {
  man.updateMatrixWorld(true);
  for (const s in SLOT) { const [b, pos, bar, top] = SLOT[s];
    const Y = new THREE.Vector3(...bar).normalize().negate(), Z = new THREE.Vector3(...top); Z.addScaledVector(Y, -Z.dot(Y)).normalize();   // gun: barrel = -Y, top = +Z
    const X = new THREE.Vector3().crossVectors(Y, Z), M = new THREE.Matrix4().makeBasis(X, Y, Z).setPosition(...pos);
    SLOTOFF[s] = bones[b].matrixWorld.clone().invert().multiply(M);
    for (const id in HEROES) { const d = HEROES[id].slots && HEROES[id].slots[s]; if (d) (SLOTH[id] ||= {})[s] = bones[b].matrixWorld.clone().invert().multiply(M.clone().setPosition(pos[0] + d[0], pos[1] + d[1], pos[2] + d[2])); } }
}
function slotLocal(s, r, p, q) { const hs = HERO && SLOTH[HERO.id]; _m1.copy(bones[SLOT[s][0]].matrixWorld).multiply((hs && hs[s]) || SLOTOFF[s]); _m2.copy(r.parent.matrixWorld).invert().multiply(_m1); _m2.decompose(p, q, _sc); }
// when in each draw / put-away the right hand reaches the holster: the clip frame where the hand is nearest the slot
const GRAB = {};
function computeGrabs() {
  const v = new THREE.Vector3(), sp = new THREE.Vector3();
  for (const g of ORDER) for (const kind of ['equip', 'unequip']) {
    const [n, ts] = PG[g]?.[kind] || DEF[K(g)][kind], key = n + (ts < 0 ? '-' : '+'); if (key in GRAB) continue;
    const a = mixer.clipAction(clips[n]); a.reset().play(); a.setEffectiveWeight(1); const d = clips[n].duration; let best = 1e9, bp = 0.5;
    for (let i = 0; i <= 60; i++) { a.time = d * i / 60; mixer.update(0); man.updateMatrixWorld(true);
      sp.setFromMatrixPosition(_m1.copy(bones[SLOT[LONG(g) ? 'A' : 'H'][0]].matrixWorld).multiply(SLOTOFF[LONG(g) ? 'A' : 'H']));
      const dist = bones.mixamorigRightHand.getWorldPosition(v).distanceTo(sp); if (dist < best) { best = dist; bp = ts < 0 ? 1 - i / 60 : i / 60; } }
    a.stop(); GRAB[key] = bp; }
  mixer.stopAllAction(); window.__GRAB = GRAB;
}
function handTarget() {             // 1 once the hand holds the gun, 0 while the gun is in the holster; also sets the reach weight
  S.reachW = 0; const a = S.one; if (!a) return 1; const n = a.getClip().name.replace('_up', ''); if (!DRAW.test(n)) return 1;
  const pg = GRAB[n + (a.timeScale < 0 ? '-' : '+')]; if (pg == null) return 1;
  const t = a.time / a.getClip().duration, p = a.timeScale < 0 ? 1 - t : t;
  S.reachW = S.drawing ? ramp(p, pg - 0.2, pg - 0.04) - ramp(p, pg + 0.04, pg + 0.2) : ramp(p, pg - 0.2, pg - 0.04) - ramp(p, pg + 0.04, pg + 0.2);   // full reach around the grab frame
  return S.drawing ? (p >= pg ? 1 : 0) : (p < pg ? 1 : 0);
}
let PAD = null;      // controller (pad.js)
const _hp = new THREE.Vector3(), _hq = new THREE.Quaternion();
function placeHolstered() {         // guns not in the hand ride their slot
  for (const g in slotOf) { if (g === S.gun || !GRIP[g]) continue; const r = GRIP[g].root; if (!r.parent) parkGun(g, false); if (!r.parent) continue; slotLocal(slotOf[g], r, _hp, _hq); r.position.copy(_hp); r.quaternion.copy(_hq); r.updateMatrixWorld(true); }
}
// ---- head looks where the player looks (not down the gun): override neck/head world rotation after the mixer
const HEADREST = {}, _q = new THREE.Quaternion(), _qp = new THREE.Quaternion(), _qm = new THREE.Quaternion(), _ax = new THREE.Vector3();
function lookForward(pitch, amt = 1, spine = true) {
  man.updateMatrixWorld(true); man.getWorldQuaternion(_qm);
  _ax.set(-Math.cos(man.rotation.y), 0, Math.sin(man.rotation.y));          // fw x up: +pitch turns forward upward (was flipped: looking up tipped the head down)
  for (const n of ['mixamorigSpine', 'mixamorigSpine1', 'mixamorigSpine2']) if (spine && bones[n] && pitch) rotWorld(bones[n], _qp.setFromAxisAngle(_ax, pitch * 0.15));   // lean the chest with the aim
  for (const [n, w] of [['mixamorigNeck', 0.45], ['mixamorigHead', 1]]) {
    const b = bones[n]; if (!b) continue;
    _qp.setFromAxisAngle(_ax, pitch * w); _q.copy(_qp).multiply(_qm).multiply(HEADREST[n]);   // desired world rotation
    const cur = b.getWorldQuaternion(new THREE.Quaternion()).slerp(_q, amt * w);
    b.quaternion.copy(b.parent.getWorldQuaternion(new THREE.Quaternion()).invert().multiply(cur)); b.updateMatrixWorld(true);
  }
}

// ---- point the barrel at whatever is under the crosshair: turn the chest (Spine1/Spine2), keep the head level, re-seat the hands
const _aimRay = new THREE.Raycaster(), _T = new THREE.Vector3(), _M = new THREE.Vector3(), _D = new THREE.Vector3(), _W = new THREE.Vector3(), _dq = new THREE.Quaternion();
const AIM_MAX = 0.35;                                    // total spine correction budget (~20 deg) spread over 3 bones: no twisted torso
let aimW = 0;
function crosshairPoint(out) {
  camera.updateMatrixWorld(); _aimRay.setFromCamera(new THREE.Vector2(0, 0), camera);
  const h = _aimRay.intersectObjects(targets, false)[0];
  if (h && h.distance > 1.5) return out.copy(h.point);
  const o = _aimRay.ray.origin, d = _aimRay.ray.direction;
  const tg = d.y < -0.01 && !(CITY && CITY.H) ? Math.min(-o.y / d.y, 60) : 60;   // ground or far point
  return out.copy(o).addScaledVector(d, Math.max(tg, 3));
}
function barrel(g) { const r = bones[g + '_root']; r.updateMatrixWorld(true); muzzle(g, _M); return _D.setFromMatrixColumn(r.matrixWorld, 1).negate().normalize(); }
function aimAtCrosshair(dt) {
  const g = S.gun; const name = S.upperAct && S.upperAct.getClip().name || '';
  const want = g && !S.busy && !S.sprint && !S.dead && !S.fullAct && !NOGRIP.test(name) && !DRAW.test(name) && (aiming() || S.trigger || S.move === 'slide') ? 1 : 0;
  aimW = dt == null ? want : THREE.MathUtils.damp(aimW, want, S.raising ? 26 : 10, dt);
  S.aimErr = null; if (!g || aimW < 0.01 || !bones[g + '_muzzle']) return;
  crosshairPoint(_T);
  let budget = AIM_MAX;
  for (const [b, part] of [['mixamorigSpine', 0.33], ['mixamorigSpine1', 0.5], ['mixamorigSpine2', 1], ['mixamorigSpine2', 1]]) {
    barrel(g); _W.copy(_T).sub(_M).normalize();
    _dq.setFromUnitVectors(_D, _W); const ang = 2 * Math.acos(Math.min(1, Math.abs(_dq.w)));
    const stp = Math.min(ang * part, budget) * aimW; if (ang < 1e-4 || stp < 1e-4) break; budget -= stp;
    _dq.copy(new THREE.Quaternion().slerp(_dq, stp / ang));
    rotWorld(bones[b], _dq); man.updateMatrixWorld(true);
    applyGrips(0, name, S.upperAct);                    // gun follows the right hand, left hand re-IKs onto the gun
  }
  lookForward(S.pitch, 1, false);                       // head back to the player's view
  applyGrips(0, name, S.upperAct);
  barrel(g); S.aimErr = THREE.MathUtils.radToDeg(_D.angleTo(_W.copy(_T).sub(_M).normalize()));
}
const gunRoots = {};
function heroUI() {   // character picker: B, or the button (top left)
  const b = document.createElement('button'); b.id = 'hero'; b.style.cssText = 'position:fixed;left:16px;top:52px;background:#0009;color:#ffd27a;border:1px solid #ffd27a55;border-radius:6px;padding:7px 12px;font:inherit;cursor:pointer;z-index:4'; const t = () => { b.textContent = 'CHARACTER: ' + HEROES[HERO.id].name.toUpperCase() + '  [B]'; }; t(); HERO.onSet = t; b.onclick = (e) => { e.stopPropagation(); b.blur(); b.textContent = 'LOADING...'; HERO.next().then(t); }; document.body.appendChild(b); document.addEventListener('pointerlockchange', () => { b.style.display = document.pointerLockElement ? 'none' : ''; }); }
async function init() {
  const g = await load('machino_lite.glb');
  man = g.scene; scene.add(man);
  // body textures: 4 atlases shared by 7 meshes (was 204 flat-coloured meshes)
  HERO = createHeroes({ man, scene, renderer, load, texFill, texUp, S, BUILD, small: () => QUAL === 'low', groundAt: () => groundAt(man.position.x, man.position.z, man.position.y) }); window.__hero = HERO; const body0 = [];
  const bodyMat = (a) => HERO.mat('machino', a);
  const eyeMat = new THREE.MeshBasicMaterial({ name: 'M2_EYE', color: new THREE.Color(0x7ff4ff).multiplyScalar(2.2), toneMapped: false });
  man.traverse((o) => {
    if (o.isBone) bones[o.name] = o;
    if (o.isMesh) { o.frustumCulled = false; o.castShadow = true; o.receiveShadow = true;           // skinned meshes: bounds are the bind pose
      const at = /^M2_(HEAD|UPPER|ARMS|LEGS)/.exec(o.material.name); if (at) { o.material = bodyMat(at[1].toLowerCase()); body0.push(o); return; } if (o.material.name === 'M2_EYE') { body0.push(o); o.material = eyeMat; o.castShadow = false; return; }
      const m = o.material, k = (m && m.name || '').replace(/^HP_|\.\d+$/g, ''), p = PAL[k];
      if (p) { m.color.setHex(p[0]); m.roughness = p[1]; m.metalness = p[2]; m.map = null; if (p[3]) { m.emissive = new THREE.Color(p[3]); m.emissiveIntensity = 4; m.toneMapped = false; } m.needsUpdate = true; } }
  });
  HERO.own('machino', body0); await HERO.set(savedHero()); if (!HERO.id) await HERO.set('machino');
  for (const c of g.animations) { c.tracks = c.tracks.filter((k) => !/^revolver_(crane|cylinder|hammer|trigger|muzzle)\./.test(k.name)); clips[c.name] = c; }
  try { const g4 = await load('mx_clips4.glb'); for (const c of g4.animations) clips[c.name] = c; } catch (e) { console.warn('mx_clips4', e); }   // Mixamo crouch aim idle + crouch-walk diagonals (retargeted onto this skeleton)   // Big Dady's parts are posed by part(): baked tracks put them back at the old, unscaled pivots
  // aimed walk right = the left walk played backwards: same stride, cadence and stance, so both sides move at the same speed (the original right clip only covers 0.65 m/s)
  if (clips.mx_walk_left && clips.mx_walk_right) { const c = clips.mx_walk_left.clone(), d = c.duration; c.name = 'mx_walk_right';
    for (const t of c.tracks) { const n = t.times.length, z = t.getValueSize(), T = t.times.slice(), V = t.values.slice(); for (let k = 0; k < n; k++) { t.times[k] = Math.max(0, d - T[n - 1 - k]); for (let q = 0; q < z; q++) t.values[k * z + q] = V[(n - 1 - k) * z + q]; } }
    clips.mx_walk_right = c; }
  mixer = new THREE.AnimationMixer(man);
  man.updateMatrixWorld(true);
  man.updateMatrixWorld(true); SHF.bind = bones.mixamorigSpine2.getWorldQuaternion(new THREE.Quaternion()).invert();
  for (const n of ['mixamorigNeck', 'mixamorigHead']) HEADREST[n] = bones[n].getWorldQuaternion(new THREE.Quaternion());   // bind pose = looking straight ahead
  const SB = await (await fetch('guns.bin?v=' + BUILD)).arrayBuffer(), SH = new DataView(SB).getUint32(0, true), SI = JSON.parse(new TextDecoder().decode(new Uint8Array(SB, 4, SH))); let nb = performance.now();
  for (const name of [...ORDER]) {
    if (performance.now() - nb > 40) { loadEl.textContent = 'SETTING UP WEAPONS'; await tick0(); nb = performance.now(); }
    if (!SI[name]) { console.warn('gun missing', name); ORDER.splice(ORDER.indexOf(name), 1); continue; }
    const gg = await loader.parseAsync(SB.slice(4 + SH + SI[name][0], 4 + SH + SI[name][0] + SI[name][1]), '');
    const cfg = GUNS[name], mats = {}, LZ = LAZY[name] = { on: false, p: null, use: 0, geo: [], tex: [] };
    const tex = (u, srgb) => { const t = new THREE.Texture(); t.flipY = false; t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace; t.anisotropy = Math.min(4, renderer.capabilities.getMaxAnisotropy()); t.userData = { u: u + '?v=' + BUILD, k: srgb ? 'col' : /_orm/.test(u) ? 'orm' : 'nrm' }; LZ.tex.push(t); return t; };
    gg.scene.traverse((o) => { if (o.isMesh) { const G = o.geometry; G.computeBoundingBox(); G.boundingSphere = G.boundingBox.getBoundingSphere(new THREE.Sphere()); LZ.geo.push({ g: G, s: { p: G.attributes.position, i: G.index } }); } });
    for (const part of ['upper', 'lower', 'attach']) {
      const orm = tex(`${name}_${part}_orm.webp`);
      mats[part] = new THREE.MeshStandardMaterial({ map: tex(`${name}_${part}_color.webp`, true), normalMap: tex(`${name}_${part}_normal.webp`), normalScale: new THREE.Vector2(1, -1),
        aoMap: orm, roughnessMap: orm, metalnessMap: orm, roughness: 1, metalness: 1, envMapIntensity: 1.25 });
      // metal reads as metal: bare/blued steel gets tighter highlights than the paint/polymer (bake roughness ~0.42 everywhere was too soft)
      mats[part].onBeforeCompile = (sh) => { sh.fragmentShader = sh.fragmentShader.replace('#include <metalnessmap_fragment>',
        '#include <metalnessmap_fragment>\n  roughnessFactor = mix(roughnessFactor, clamp(roughnessFactor * 0.55, 0.12, 1.0), smoothstep(0.35, 0.9, metalnessFactor));'); };
      mats[part].customProgramCacheKey = () => 'gunmetal';
      // Legendary tier (user rule): polished metal. Matte non-metal areas (rubber, cloth, wood, stone: rough and not metallic) keep their own look.
      if (cfg.leg && (cfg.lux || !/Mythic/.test(cfg.label))) { mats[part].envMapIntensity = cfg.env || 1.35; mats[part].envMap = LUX.map || (LUX.map = studioEnv(renderer, true)); mats[part].envMapRotation = LUX.rot;
        mats[part].onBeforeCompile = (sh) => { sh.uniforms.uShine = SHINE; sh.fragmentShader = 'uniform float uShine;\n' + sh.fragmentShader.replace('#include <metalnessmap_fragment>', `#include <metalnessmap_fragment>
  { float m0 = metalnessFactor, r0 = roughnessFactor, soft = smoothstep(0.62, 0.8, r0) * (1.0 - smoothstep(0.1, 0.3, m0));
    float mS = mix(max(m0, 0.74 + 0.26 * m0), m0, soft), rS = mix(clamp(r0 * 0.42, 0.08, 0.26), r0, soft);
    ${cfg.pearl ? 'float pw = (1.0 - smoothstep(0.14, 0.26, m0)) * smoothstep(0.3, 0.45, min(diffuseColor.r, min(diffuseColor.g, diffuseColor.b))); mS = mix(mS, 0.3, pw); rS = mix(rS, 0.16, pw);' : ''}
    ${cfg.irid ? 'float iw = smoothstep(0.32, 0.44, min(diffuseColor.r, min(diffuseColor.g, diffuseColor.b))); mS = mix(mS, 0.62, iw); rS = mix(rS, 0.27, iw); diffuseColor.rgb = mix(diffuseColor.rgb, pow(diffuseColor.rgb, vec3(1.7)) * 0.72, iw);' : ''}
    ${cfg.carb ? 'float cw = smoothstep(0.1, 0.18, m0) * (1.0 - smoothstep(0.62, 0.7, m0)) * (1.0 - smoothstep(0.17, 0.28, max(diffuseColor.r, max(diffuseColor.g, diffuseColor.b)))); rS = mix(rS, 0.56, cw); mS = mix(mS, 0.25, cw);' : ''}
    roughnessFactor = mix(r0, rS, uShine); metalnessFactor = mix(m0, mS, uShine); diffuseColor.rgb = mix(diffuseColor.rgb, min(diffuseColor.rgb * 1.3 + 0.01, vec3(1.0)), uShine * (1.0 - soft)); }`); if (cfg.f90) sh.fragmentShader = sh.fragmentShader.replace('#include <lights_physical_fragment>', `#include <lights_physical_fragment>\n  material.specularF90 = mix(1.0, ${cfg.f90.toFixed(2)}, metalnessFactor);`); };
        mats[part].customProgramCacheKey = () => 'legshine' + (cfg.pearl ? 'P' : '') + (cfg.irid ? 'I' : '') + (cfg.carb ? 'C' : '') + (cfg.f90 ? 'F' + cfg.f90 : ''); }   // f90: coloured metal keeps its colour at grazing angles instead of mirroring the sky white   // pearl: white pearl lacquer stays white and glossy instead of turning to chrome
    }
    gg.scene.traverse((o) => {
      if (cfg.hide.includes(o.name)) o.visible = false;
      if (!o.isMesh) return; const n = o.name;
      o.castShadow = true;
      if (n.startsWith('Decal') && !cfg.bd) { o.material = decal; o.renderOrder = 1; }
      else if (n.startsWith('OpticLens')) o.material = glass;
      else if (n.startsWith('Glow') && (cfg.glowGlass || /^E_lens2/.test(o.material.name))) { o.name = 'OpticLens' + n; o.material = glass; o.castShadow = false; }   // window panes baked into the Glow part
      else if (n.startsWith('OpticTint')) { o.material = tintPane; o.renderOrder = 2; o.castShadow = false; }
      else if (n.startsWith('OpticFrost')) { o.material = frostPane; o.renderOrder = 2; o.castShadow = false; }
      else if (/^GlowBar\d/.test(n) && cfg.lfx) { const L = LFX[name] || (LFX[name] = { surge: 0 }); L.bar = L.bar || {}; L.c = cfg.gcol; const k = +n.slice(7); o.material = L.bar[k] || (L.bar[k] = new THREE.MeshBasicMaterial({ color: cfg.gcol, toneMapped: false })); o.castShadow = false; }
      else if (/^GlowSeg[A-G]/.test(n) && cfg.lfx) { const L = LFX[name] || (LFX[name] = { surge: 0 }); L.seg = L.seg || {}; L.c = cfg.gcol; const k = n[7]; o.material = L.seg[k] || (L.seg[k] = new THREE.MeshBasicMaterial({ color: cfg.gcol, toneMapped: false })); o.castShadow = false; }
      else if (n.startsWith('Plasma')) { if (n === 'PlasmaScreen') { o.geometry.userData.screen = true; frontOnly(o.geometry); } const m = new THREE.MeshStandardMaterial({ map: (mats[cfg.groups[n]] || mats.upper).map }); m.emissive = new THREE.Color(0xffffff); m.emissiveMap = m.map; m.emissiveIntensity = name === 'dog' ? 0.75 : name === 'atm' ? 0.62 : name === 'dyb' ? 0.6 : name === 'wkb' ? 0.42 : name === 'hol' ? 0.3 : name === 'bmx' ? 0.6 : name === 'bhn' ? 0.5 : name === 'crs' ? 0.8 : name === 'jir' ? 0.55 : 1.15; m.metalness = 0; m.roughness = name === 'fal' ? 0.8 : 0.35; if (name === 'fal') m.envMapIntensity = 0.25; m.metalnessMap = m.roughnessMap = null; o.material = m; o.castShadow = false; }   // baked energy clouds light themselves
      else if (n.startsWith('Frost')) { const b = mats[cfg.groups[n]] || mats.attach, m = b.clone(); m.transparent = true; m.depthWrite = true; m.envMapIntensity = 1.5; m.normalScale = b.normalScale.clone();   // frosted clear shells: milky at grazing angles, see-through face on, real parts inside
        m.onBeforeCompile = (sh) => { sh.fragmentShader = sh.fragmentShader.replace('#include <opaque_fragment>', '  { float fz = 1.0 - abs(dot(normalize(normal), normalize(vViewPosition))); diffuseColor.a = mix(0.36, 0.94, smoothstep(0.15, 1.0, fz)); }\n#include <opaque_fragment>'); }; m.customProgramCacheKey = () => 'gunfrost'; o.material = m; o.renderOrder = 2; o.castShadow = false; }
      else if (n.startsWith('GlassTubes') && cfg.shell) { o.material = new THREE.MeshStandardMaterial({ color: cfg.shell, emissive: cfg.shell, emissiveIntensity: 0.1, roughness: 0.06, metalness: 0.1, envMapIntensity: 1.2, transparent: true, opacity: cfg.shellA || 0.26, depthWrite: false }); o.renderOrder = 2; o.castShadow = false; }   // clear tinted casing over real insides
      else if (n.startsWith('GlassTubes')) { o.material = new THREE.MeshStandardMaterial({ color: name === 'asg' ? 0xf2f2f6 : 0x9fdcff, emissive: cfg.gcol || 0x60e0ff, emissiveIntensity: 0.18, roughness: 0.08, metalness: 0, transparent: true, opacity: 0.24, depthWrite: false }); o.renderOrder = 2; o.castShadow = false; }   // milky glass plasma tubes (tube energy FX runs inside)
      else if (/^(GlowHolo|HoloGlass|OpticGlass|ScopeGlass|SightGlass|Glass)/.test(n)) { const m = o.material.clone(); m.transparent = true; m.opacity = 0.05; m.emissiveIntensity = Math.min(m.emissiveIntensity, 0.08); m.depthWrite = false; m.blending = THREE.AdditiveBlending; o.material = m; o.renderOrder = 2; o.castShadow = false; }   // holo / optic glass: see-through tint, never an opaque panel
      else if (n === 'OpticDot') o.material = cfg.purple ? glow : dot;
      else if (n.startsWith('OpticLed') || n.startsWith('OpticGauge')) o.material = led;
      else if (/^GlowN[YRGB]/.test(n)) { o.material = lfxMat(name, 'neon' + n[5], { Y: 0xffb838, R: 0xff3828, G: 0x48e868, B: 0x40c8ff }[n[5]]); o.castShadow = false; }   // neon reel symbols, one colour per tube
      else if (/^Glow3/.test(n) && cfg.gcol3) { o.material = lfxMat(name, 'glow3', cfg.gcol3); o.castShadow = false; }   // Glow3: steady third colour
      else if (n.startsWith('Glow') && cfg.lfx) { const alt = /^Glow(Alt|Blue)/.test(n) && !cfg.steady2, g2 = /^Glow2/.test(n) || (!!cfg.steady2 && /^GlowBlue/.test(n)); o.material = lfxMat(name, /^GlowArc/.test(n) ? 'arc' : alt ? 'alt' : g2 ? 'glow2' : 'glow', alt || g2 ? (cfg.gcol2 || 0xff2a2a) : cfg.gcol); LFX[name].c = cfg.gcol; if (alt || g2) LFX[name].c2 = cfg.gcol2 || 0xff2a2a; o.castShadow = false; }
      else if (n === 'SunCore') { o.material = new THREE.MeshBasicMaterial({ map: (mats[cfg.groups[n]] || mats.upper).map, color: 0xffffff, toneMapped: false }); o.castShadow = false; }   // Sungun: painted solar surface, self-lit
      else if (n.startsWith('Glow')) o.material = cfg.gcol ? glowMat(cfg.gcol) : glow;
      else o.material = mats[cfg.groups[n] || cfg.groups[o.parent && o.parent.name]] || mats.attach;
    });
    if (name === 'wke') {   // Whack Em: holo frame + reticle were modelled beside the sight glass - slide them onto the glass (off the bore axis only)
      gg.scene.updateMatrixWorld(true); const gl = gg.scene.getObjectByName('SightGlass');
      if (gl) { const sz = new THREE.Box3().setFromObject(gg.scene).getSize(new THREE.Vector3()), ax = sz.x > sz.y && sz.x > sz.z ? 'x' : sz.y > sz.z ? 'y' : 'z';
        const tgt = new THREE.Box3().setFromObject(gl).getCenter(new THREE.Vector3());
        for (const k of ['Sight', 'GlowHolo']) { const o = gg.scene.getObjectByName(k); if (!o) continue;
          const d = tgt.clone().sub(new THREE.Box3().setFromObject(o).getCenter(new THREE.Vector3())); d[ax] = 0;
          const pm = new THREE.Matrix4().copy(o.parent.matrixWorld).invert(); const a = o.getWorldPosition(new THREE.Vector3());
          o.position.add(a.clone().add(d).applyMatrix4(pm).sub(a.clone().applyMatrix4(pm))); } } }
    // re-parent: whole gun onto SOCKET_<gun> (rides <gun>_root), moving parts onto their own part sockets
    const root = gg.scene.children.length === 1 ? gg.scene.children[0] : gg.scene;
    if (cfg.base && cfg.lfx && cfg.parts.Cylinder === 'cylinder') drumGlow(name, root);
    if (cfg.base) buildRig(name, cfg, root);
    const sock = man.getObjectByName('SOCKET_' + name);
    const moving = [];
    man.traverse((o) => { if (o.name.startsWith(`SOCKET_${name}_`)) moving.push(o); });
    sock.add(root); root.position.set(0, 0, 0); root.quaternion.identity(); root.scale.set(1, 1, 1);
    const piv = {}; if (name === 'revolver') for (const s of moving) { const p = root.getObjectByName(s.name.slice(`SOCKET_${name}_`.length)); if (p) piv[p.name] = p.position.clone(); }
    for (const s of moving) { const p = root.getObjectByName(s.name.slice(`SOCKET_${name}_`.length)); if (p) { s.add(p); p.position.set(0, 0, 0); p.quaternion.identity(); p.scale.set(1, 1, 1); } }
    if (cfg.belt) beltInit(name, cfg.belt, root, man.getObjectByName('SOCKET_' + name + '_Mag'));
    gunRoots[name] = { root, parts: moving };
    if (TUBEDEF[name]) buildTubeFx(name, cfg, root);
    if (FIREDEF[name]) buildFireFx(name, cfg, root);
    try { const u = upgradeOptic(THREE, name, root, cfg.gcol || 0x60e0ff); if (u) (window.__OPTUP = window.__OPTUP || {})[name] = u; } catch (e) { console.warn('optic', name, e); }
    if (GS[name]) scaleGun(name, GS[name]);
    if (cfg.wrap && GRIPS[name]) { const L = GRIPS[name].L.slice(), o = cfg.wo || [0, 0, 0]; WRAP.forEach((v, i) => { L[12 + i] = v + o[i]; }); GRIPS[name] = { ...GRIPS[name], L }; }   // two-handed hold: support hand wrapped round the grip hand (which sits at the same place on every pistol)
    if (name === 'revolver') seatRevolver(piv, GS[name]);
    setGunVisible(name, false);
  }
  captureGrips();
  buildSlots();
  computeGrabs();
}
// second-series rig, same layout the Blender export bakes for the first series: <g>_root under the right hand (base gun's
// hand transform), SOCKET_<g> shifted so the two grips coincide, one bone per moving part at its pivot, muzzle bone.
// Gun-root space: barrel -Y, top +Z. Blender mm (x fwd, z up) -> root (0, -x, z); GLB part (x,y,z) -> root (-z,-x,y).
const QSOCK = new THREE.Quaternion(0.5, -0.5, -0.5, 0.5);
// lights that sit in a revolver's drum (tubes in the flutes, bands on its skin) are baked into the gun-wide Glow mesh: split them off by
// position and hang them on the drum, so they turn and swing out with it instead of staying behind in the air
// (set up on the placeholder boxes at load; the triangles are dealt out by drumFill when the real mesh streams in)
function drumGlow(name, root) {
  const cy = root.getObjectByName('Cylinder'), LZ = LAZY[name], L = []; if (!cy) return; root.updateWorldMatrix(true, true); LZ.drum = [];
  const inv = root.matrixWorld.clone().invert(), bx = new THREE.Box3(); cy.traverse((o) => { if (o.isMesh) bx.union(o.geometry.boundingBox.clone().applyMatrix4(inv.clone().multiply(o.matrixWorld))); });
  root.traverse((o) => { if (o.isMesh && /^Glow/.test(o.name)) L.push(o); });
  for (const o of L) { const q = new THREE.Mesh(new THREE.BufferGeometry(), o.material); q.name = o.name + 'Drum'; q.position.copy(o.position); q.quaternion.copy(o.quaternion); q.scale.copy(o.scale); o.parent.add(q); q.updateWorldMatrix(true, false);
    q.geometry.setAttribute('position', new THREE.BufferAttribute(new Float32Array(9), 3)); q.geometry.boundingBox = new THREE.Box3().copy(bx).applyMatrix4(q.matrixWorld.clone().invert().multiply(root.matrixWorld)); q.geometry.boundingSphere = q.geometry.boundingBox.getBoundingSphere(new THREE.Sphere());
    LZ.drum.push({ src: o.geometry, g: q.geometry, m: inv.clone().multiply(o.matrixWorld), bx }); cy.attach(q); }
}
function drumFill(name) {
  const v = new THREE.Vector3(); for (const { src, g, m, bx } of LAZY[name].drum || []) {
    const c = bx.getCenter(new THREE.Vector3()), z = bx.getSize(new THREE.Vector3()), R = Math.max(z.y, z.z) / 2 + 0.0015, hx = z.x / 2 + 0.0015, ix = src.index.array, P = src.attributes.position, inD = new Uint8Array(P.count), A = [], B = [];
    for (let i = 0; i < P.count; i++) { v.fromBufferAttribute(P, i).applyMatrix4(m); inD[i] = Math.abs(v.x - c.x) <= hx && Math.hypot(v.y - c.y, v.z - c.z) <= R ? 1 : 0; }
    for (let i = 0; i < ix.length; i += 3) (inD[ix[i]] && inD[ix[i + 1]] && inD[ix[i + 2]] ? A : B).push(ix[i], ix[i + 1], ix[i + 2]);
    (window.__DRUMGLOW = window.__DRUMGLOW || {})[name] = [A.length / 3, B.length / 3]; if (!A.length) continue;
    g.dispose(); for (const k in src.attributes) g.setAttribute(k, src.attributes[k]); g.setIndex(A); src.setIndex(B); }
}
function drumDrop(name) { for (const { g } of LAZY[name].drum || []) { g.dispose(); g.setIndex(null); for (const k in g.attributes) g.deleteAttribute(k); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(9), 3)); } }
const WRAP = [0.035, -0.025, 0.013];   // support-hand bone in <gun>_root space; per-gun nudge: cfg.wo
function buildRig(name, cfg, root) {
  const b = man.getObjectByName(cfg.base + '_root'), r = new THREE.Bone(); r.name = name + '_root'; b.parent.add(r);
  r.position.copy(b.position); r.quaternion.copy(b.quaternion); r.scale.copy(b.scale); bones[r.name] = r;
  const A = ANCH[cfg.base], off = new THREE.Vector3(0, (cfg.anchor[0] - A[0]) / 1000, -(cfg.anchor[1] - A[1]) / 1000);
  const bl = (x, z) => new THREE.Vector3(0, -x / 1000, z / 1000).add(off);
  const sk = new THREE.Object3D(); sk.name = 'SOCKET_' + name; sk.quaternion.copy(QSOCK); sk.position.copy(off); r.add(sk);
  if (cfg.sight) { const sg = new THREE.Bone(); sg.name = name + '_sight'; sg.position.copy(bl(...cfg.sight)); r.add(sg); bones[sg.name] = sg; }
  const mz = new THREE.Bone(); mz.name = name + '_muzzle'; mz.position.copy(bl(...cfg.muzzle)); r.add(mz); bones[mz.name] = mz;
  for (const [c, p] of Object.entries(cfg.carry || {})) { const co = root.getObjectByName(c), po = root.getObjectByName(p); if (co && po) { root.updateWorldMatrix(true, true); po.attach(co); } }   // loose rounds leave with their drum
  for (const [pn, suf] of Object.entries(cfg.parts)) {
    const p = root.getObjectByName(pn); if (!p) { console.warn('rig: no part', name, pn); continue; }
    const n = new THREE.Bone(); n.name = name + '_' + suf; n.position.set(-p.position.z, -p.position.x, p.position.y).add(off); r.add(n); bones[n.name] = n;
    const ps = new THREE.Object3D(); ps.name = 'SOCKET_' + name + '_' + pn; ps.quaternion.copy(QSOCK); n.add(ps);
    if (suf === 'mag') {   // mag bone must sit ON the magazine (top centre of its mesh): some GLB parts carry their origin far from the geometry
      p.updateWorldMatrix(true, true); const bx = new THREE.Box3().setFromObject(p);
      if (!bx.isEmpty()) { bx.applyMatrix4(p.matrixWorld.clone().invert()); if (bx.distanceToPoint(new THREE.Vector3()) > 0.01) { const c = bx.getCenter(new THREE.Vector3()), d = new THREE.Vector3(-c.z, -c.x, bx.max.y); n.position.add(d); ps.position.copy(d).negate(); } } }
  }
  if (!bones[name + '_mag'] && !cfg.rk) { const vm = new THREE.Bone(); vm.name = name + '_mag'; vm.position.copy(cfg.magpt ? bl(...cfg.magpt) : bl(cfg.anchor[0] + 90, cfg.anchor[1])); r.add(vm); bones[vm.name] = vm; }   // no separate mag mesh (fixed mag / cell / launcher tube): empty magwell bone so the reload hand has a target
  const B = GRIPS[cfg.base], L = new THREE.Matrix4().fromArray(B.L);
  if (cfg.lt) { const t = bl(...cfg.lt); L.elements[13] = t.y; L.elements[14] = t.z; } else { L.elements[13] += off.y; L.elements[14] += off.z; }
  if (cfg.ltf) { L.elements[12] += cfg.ltf[0]; L.elements[13] += cfg.ltf[1]; L.elements[14] += cfg.ltf[2]; }
  GRIPS[name] = { L: L.toArray(), rootLocal: B.rootLocal, F: B.F };
  if (cfg.lh) handleGrip(name, cfg.lh, bl);
}
// Support hand round a slanted bar handle (cfg.lh: c = hand centre on the bar [x, z] mm, ax = the bar's direction away from the gun, r = its
// radius mm, phi = turn round the bar). The palm lies square on the bar with the thumb side towards the gun; every finger joint then curls
// until its bone rests on the surface, and the thumb closes over the near side.
function handleGrip(name, h, bl) {
  const V3 = (...a) => new THREE.Vector3(...a), bn = (n) => bones['mixamorigLeftHand' + n], X = V3(1, 0, 0), Z = V3(0, 0, 1), r = h.r / 1000, QA = (ax, a) => new THREE.Quaternion().setFromAxisAngle(ax, a);
  const mid = bn('Middle1').position, len = mid.length(), f = mid.clone().normalize(), x = X.clone().addScaledVector(f, -X.dot(f)).normalize(), n = x.clone().cross(f), s = f.clone().cross(n);
  const u = V3(0, h.ax[0], -h.ax[1]).normalize(), q = QA(u, h.phi || 0), f1 = V3(0, -u.z, u.y).applyQuaternion(q), n1 = V3(-1, 0, 0).applyQuaternion(q), s1 = f1.clone().cross(n1);
  const R = new THREE.Matrix4().makeBasis(f1, n1, s1).multiply(new THREE.Matrix4().makeBasis(f, n, s).transpose()), c = bl(...h.c), cl = f.clone().multiplyScalar(len * (h.k ?? 0.82)).addScaledVector(n, r + (h.th ?? 0.017));   // bar centre in hand space
  const L = R.clone().setPosition(c.sub(cl.clone().applyMatrix4(R))), al = u.clone().transformDirection(R.clone().transpose());
  const D = (p) => { const d = p.clone().sub(cl); return d.addScaledVector(al, -d.dot(al)).length(); }, F = {}, ft = h.ft ?? 0.0105;
  const chain = (N, Q) => { const M = new THREE.Matrix4(), out = []; for (let i = 1; i <= 4; i++) { const b = bn(N + i); if (!b) break; M.multiply(new THREE.Matrix4().compose(b.position, Q[i - 1] || new THREE.Quaternion(), V3(1, 1, 1))); out.push(V3().setFromMatrixPosition(M)); } if (out.length < 4) out.push(V3(0, out[2].distanceTo(out[1]) * 0.8, 0).applyMatrix4(M)); return out; };
  for (const N of ['Index', 'Middle', 'Ring', 'Pinky']) { const A = [0, 0, 0], Q = () => A.map((a) => QA(X, a));
    for (let j = 0; j < 3; j++) for (A[j] = -0.1; A[j] < [1.5, 1.75, 1.2][j]; A[j] += 0.02) { const p = chain(N, Q()); if (Math.min(D(p[j + 1]), D(p[j].clone().lerp(p[j + 1], 0.6))) < r + ft) break; }
    F[N] = Q().map((k) => k.toArray()); }
  const T0 = (B => B.map((k) => new THREE.Quaternion(...k)))(GRIPS[name].F.Thumb); let best = [1e9];
  for (let a = -0.9; a <= 0.91; a += 0.15) for (let b = -0.9; b <= 0.91; b += 0.15) for (let e = -0.6; e <= 0.91; e += 0.15) {
    const Q = [T0[0].clone().multiply(QA(X, a)).multiply(QA(Z, b)), T0[1].clone().multiply(QA(X, e)), T0[2].clone().multiply(QA(X, e))], p = chain('Thumb', Q);
    let w = 0.0006 * (a * a + b * b + e * e); for (const k of [p[1], p[1].clone().lerp(p[2], 0.5), p[2], p[2].clone().lerp(p[3], 0.5), p[3]]) { const d = D(k) - r - ft - 0.002; w += d < 0 ? 40 * d * d + 0.02 * -d : 6 * d * d; }
    for (const k of [p[2], p[3]]) w += 14 * Math.max(0, k.clone().sub(cl).dot(al) - (h.tu ?? 0.05)) ** 2;                                        // thumb stays on the bar, clear of the hinge
    w -= 0.012 * p[3].clone().sub(cl).dot(n); if (w < best[0]) best = [w, Q]; }   // tip reaches over the bar
  F.Thumb = best[1].map((k) => k.toArray());
  GRIPS[name] = { ...GRIPS[name], L: L.toArray(), F: { ...GRIPS[name].F, ...F } };
  (window.__HGRIP = window.__HGRIP || {})[name] = { thumbUp: +bn('Index1').position.clone().sub(bn('Pinky1').position).dot(al).toFixed(4), F, best: best[0] };
}
// Hand-cannon size pass (Weapon DNA blueprint, sidearm/hand-cannon median of the audited library: L 0.48 m, H 0.23 m, W 0.06 m).
// Every point of the gun under <g>_root (gun socket, part bones, sight + muzzle bones, support-hand target) is scaled about the grip
// point, so the hand keeps its hold while the whole gun grows to the audited size.
const GS = { sgf: 0.85, response: 1.0, utr: 1.0, hxr: 1.0, hvr: 1.0, revolver: 1.59, ddn: 1.48, bal: 1.63, hmb: 1.57, wkb: 1.42, cyc: 1.22, hgl: 1.22, jir: 1.0, mna: 1.11, spz: 1.16, vgd: 1.0, pain: 1.0, pat: 1.0, dyb: 1.0, vk3: 1.0, rew: 1.17, kgp: 1.15, gti: 1.26, gdn: 1.35, dgm: 1.63, art: 1.0, vov: 1.2, rat: 1.2, stn: 1.2, hol: 1.12, r3v: 1.2, icn: 1.47, bmx: 1.1 };   // every cylinder revolver scaled to ~54 cm, as big as the HV-50 (user 2026-12-10)
function scaleGun(name, k) {
  const cfg = GUNS[name], A = ANCH[cfg.base || name] || [0, 0], r = bones[name + '_root'] || man.getObjectByName(name + '_root'); if (!r || k === 1) return;
  const G = new THREE.Vector3(0, -A[0] / 1000, A[1] / 1000), sc = (p) => p.sub(G).multiplyScalar(k).add(G);
  for (const ch of r.children) { sc(ch.position); if (ch.name === 'SOCKET_' + name) ch.scale.multiplyScalar(k); }
  man.traverse((o) => { if (o.name.startsWith('SOCKET_' + name + '_')) o.scale.multiplyScalar(k); });
  if (GRIPS[name]) { const L = GRIPS[name].L.slice(), t = sc(new THREE.Vector3(L[12], L[13], L[14])); L[12] = t.x; L[13] = t.y; L[14] = t.z; GRIPS[name] = { ...GRIPS[name], L }; }
}
// Big Dady v4: grip sits further back than the old model, so the whole gun slides forward in the hand; part bones go to the model's own pivots
const BDY_FWD = 0.026, BDY_MZ = [0.268, 0.0082];
function seatRevolver(piv, k) {
  const A = ANCH.revolver, G = new THREE.Vector3(0, -A[0] / 1000, A[1] / 1000), at = (x, y, z) => new THREE.Vector3(-z, -x - BDY_FWD, y).sub(G).multiplyScalar(k).add(G), sk = man.getObjectByName('SOCKET_revolver');
  sk.position.copy(at(0, 0, 0)); bones.revolver_muzzle.position.copy(at(BDY_MZ[0], BDY_MZ[1], 0));
  for (const [p, b] of [['Hammer', 'revolver_hammer'], ['Trigger', 'revolver_trigger']]) if (piv[p]) bones[b].position.copy(at(piv[p].x, piv[p].y, piv[p].z));
  if (piv.Cylinder) { const c = bones.revolver_crane, y = bones.revolver_cylinder; c.position.copy(at(piv.Cylinder.x, piv.Cylinder.y - 0.034, 0)); y.position.copy(at(piv.Cylinder.x, piv.Cylinder.y, piv.Cylinder.z).sub(c.position).applyQuaternion(c.quaternion.clone().invert())); }
}
function setGunVisible(name, v) { if (v && !gunReady(name)) ensureGun(name).catch(() => {}); const r = gunRoots[name]; r.root.visible = v; for (const s of r.parts) s.visible = v; if (PARKON) parkGun(name, !v); }
// perf: a hidden gun is taken out of the character's bone tree, so hand/chest IK matrix updates don't walk all 187 guns every frame
let PARKON = false; const PARKP = new Map();
const under = (x, b) => { for (let p = x; p; p = p.parent || PARKP.get(p)) if (p === b) return true; return false; };
function parkGun(name, off) { const b = bones[name + '_root']; if (!b) return;
  if (off) { if (!b.parent) return; for (const n of ORDER) { const r = gunRoots[n]; if (n !== name && r && r.root.visible && bones[n + '_root'] && under(bones[n + '_root'], b)) return; }   // a shown gun rides this rig
    PARKP.set(b, b.parent); b.parent.remove(b); return; }
  let changed = false; for (let x = b; x; x = x.parent || PARKP.get(x)) if (!x.parent && PARKP.get(x)) { PARKP.get(x).add(x); changed = true; }   // re-attach the whole chain
  if (changed) b.updateMatrixWorld(true); }

// ---------------------------------------------------------------- clip layers
const sub = (clip, keep, name) => { const c = clip.clone(); c.name = name; c.tracks = c.tracks.filter((t) => keep(t.name.split('.')[0])); return c; };
const UP = {}, LO = {};
const upper = (n) => UP[n] || (UP[n] = sub(clips[n], (b) => !LOWER.test(b), n + '_up'));
// Mixamo stand<->crouch transitions are scrubbed by the crouch amount: time where the hips have travelled fraction p of their drop
const TRM = {};
function trTime(n, p) {
  let m = TRM[n];
  if (!m) { const c = clips[n], k = c.tracks.find((t) => /Hips\.position$/.test(t.name)); m = TRM[n] = { t: k ? k.times : [0], y: k ? [...k.times].map((_, i) => k.values[i * 3 + 1]) : [0] };
    const y0 = m.y[0], ye = n === 'mx_stand_to_crouch' ? Math.min(...m.y) : m.y[m.y.length - 1]; m.y0 = y0; m.ye = ye; }
  const span = m.ye - m.y0 || 1;
  for (let i = 0; i < m.t.length; i++) if ((m.y[i] - m.y0) / span >= p) return m.t[i];
  return m.t[m.t.length - 1];
}
const lower = (n) => LO[n] || (LO[n] = sub(clips[n], (b) => LOWER.test(b), n + '_lo'));
let aimOff = [];
function buildLayers() {}            // (old aim_offsets clip removed: spine pitch is procedural, see lookForward)

// ---------------------------------------------------------------- state machine
const S = { gun: null, upperAct: null, lowerAct: null, lowerName: '', busy: false, ads: false, adsAct: null, ammo: {}, lastShot: -9, trigger: false, sprint: false,
  yaw: 0, pitch: 0, pos: new THREE.Vector3(), fp: false, charging: false };
for (const n of ORDER) S.ammo[n] = GUNS[n].mag;
// ---------------------------------------------------------------- pose blender
// Every action is faded by hand toward a target weight each frame, then the legs and the upper body are each normalised to
// exactly 1, so nothing ever leaks back to the bind pose. Groups: 'lo' legs, 'up' upper-body base pose, 'one' upper-body
// one-shot (draw, put-away, reload) layered over the base, 'full' whole-body one-shot (hit, death).
const W = new Map();
function pose(a, g, t, rate = 10) {
  let e = W.get(a);
  if (!e) { e = { w: 0 }; W.set(a, e); a.reset(); a.setLoop(THREE.LoopRepeat, Infinity); a.timeScale = 1; a.play(); }
  e.g = g; e.t = t; e.rate = rate; e.mark = true; return e;
}
function blend(dt) {
  let F = 0, O = 0, sl = 0, su = 0;
  for (const [a, e] of W) {
    if (e.g === 'lo' || e.g === 'up') { if (!e.mark) e.t = 0; e.mark = false; }
    e.w = dt ? THREE.MathUtils.damp(e.w, e.t, e.rate, dt) : e.t;
    if (e.t === 0 && e.w < 0.003) { a.stop(); W.delete(a); continue; }
    if (e.g === 'full') F += e.w; else if (e.g === 'one') O += e.w; else if (e.g === 'lo') sl += e.w; else su += e.w;
  }
  F = Math.min(F, 1); O = Math.min(O, 1);
  for (const [a, e] of W) a.setEffectiveWeight(e.g === 'full' ? e.w : e.g === 'one' ? e.w * (1 - F) : e.g === 'lo' ? (sl ? e.w / sl * (1 - F) : 0) : (su ? e.w / su * (1 - F) * (1 - O) : 0));
}
function playUpper(name, fade = 0.15, once = false, clamp = false) {          // upper-body one-shot over the base pose
  const a = mixer.clipAction(upper(name)), rate = 3 / Math.max(fade, 0.03);
  if (S.one && S.one !== a && W.get(S.one)) Object.assign(W.get(S.one), { t: 0, rate });
  a.reset(); a.setLoop(once ? THREE.LoopOnce : THREE.LoopRepeat, Infinity); a.clampWhenFinished = clamp; a.timeScale = 1; a.play();
  W.set(a, Object.assign(W.get(a) || { w: 0 }, { g: 'one', t: 1, rate })); S.one = a; S.upperAct = a; return a;
}
function toBase(fade = 0.15) { if (S.one) { const e = W.get(S.one); if (e) Object.assign(e, { t: 0, rate: 3 / Math.max(fade, 0.03) }); S.one = null; } }
const finished = (a) => new Promise((res) => { const f = (e) => { if (e.action === a) { mixer.removeEventListener('finished', f); res(); } }; mixer.addEventListener('finished', f); });
const K = (g) => (g === 'pistol' || g === 'revolver' || GUNS[g]?.pistolClass ? 'pistol' : 'rifle');        // every gun plays the Mixamo rifle or pistol set
const LONG = (g) => K(g) === 'rifle';
const aiming = () => S.ads || performance.now() / 1000 - S.lastShot < 1.6;
// Per-gun Mixamo variants (Mixamo has no sniper/revolver sets, so each gun gets its own mix of rifle/pistol clips).
const PG = {
  shotgun: { idle: 'mx_shotgun_idle', equip: ['mx_shotgun_equip', 1.5], unequip: ['mx_shotgun_unequip', 1.6] },
  sniper: { idle: 'mx_sniper_idle', equip: ['mx_sniper_equip', 1.4], unequip: ['mx_sniper_equip', -1.8] },
  charge: { idle: 'mx_charge_idle', equip: ['mx_charge_equip', 1.3], unequip: ['mx_charge_unequip', 1.6] },
  revolver: { idle: 'mx_revolver_idle', equip: ['mx_revolver_holster', -2.6], unequip: ['mx_revolver_holster', 2.6] },
};
for (const g of ORDER) if (GUNS[g].base && PG[GUNS[g].base]) PG[g] = PG[GUNS[g].base];
const DEF = { rifle: { equip: ['mx_rifle_equip', 1.4], unequip: ['mx_rifle_unequip', 1.6] }, pistol: { equip: ['mx_pistol_equip', 1.4], unequip: ['mx_pistol_equip', -1.6] } };
// D2 swap speed (first person): put-away ~0.22 s, draw 0.36 s sidearms / 0.46 s rifles / 0.58 s heavies
const HEAVY = new Set(['sniper', 'charge', 'trusted', 'peb', 'amr', 'cgs', 'lch', 'fam']);
PG.cqc = PG.revolver;   // hand shotgun: revolver stance and draw, two hands on the grip
function drawTime(g) { return GUNS[g].pistolClass || GUNS[g].base === 'pistol' || g === 'pistol' || g === 'revolver' ? 0.36 : HEAVY.has(g) ? 0.58 : 0.46; }
window.__drawTime = drawTime;
function playMove(g, kind, fade) {
  const [n, ts] = PG[g]?.[kind] || DEF[K(g)][kind]; const u = playUpper(n, fade, true, true);
  if (ts < 0) u.time = u.getClip().duration; u.timeScale = ts;
  if (S.fp && (kind === 'equip' || kind === 'unequip')) {  // first person: snappy pro switch times (body hidden, so the TPS clip just times the gate)
    const want = kind === 'unequip' ? 0.22 : drawTime(g), d = u.getClip().duration / Math.abs(ts); if (d > want) u.timeScale = ts * d / want; }
  return u; }
// guns that may be visible: the one in the hand plus the ones in holster slots (checked every frame)
const slotOf = {}, occ = {};
function enforceGun() { for (const n of ORDER) { const v = n === S.gun || !!slotOf[n]; if (gunRoots[n] && gunRoots[n].root.visible !== v) setGunVisible(n, v); } }
function freeSlot(g, not) { const c = LONG(g) ? ['A', 'B'] : ['H', 'H2']; return c.find((s) => s !== not && !occ[s]) || c.find((s) => s !== not); }
function holsterTo(g, s) { const o = occ[s]; if (o && o !== g) delete slotOf[o]; occ[s] = g; slotOf[g] = s; }

// ---------------------------------------------------------------- locomotion (full body, speed-matched, phase-synced)
// Native ground speed of each in-place clip (m/s), measured from planted-foot travel on Machino's skeleton.
// Movement speed = playback rate x native speed, so the feet never skate.
const NATIVE = { mx_omni_run_f: 4.67, mx_omni_run_b: 4.46, mx_omni_run_l: 4.15, mx_omni_run_r: 4.58, mx_omni_run_fl: 4.61, mx_omni_run_fr: 4.55, mx_omni_run_bl: 4.45, mx_omni_run_br: 3.97,
  mx_walk_fwd: 0.96, mx_walk_back: 0.97, mx_walk_left: 1.35, mx_walk_right: 1.35, mx_crouch_fwd: 1.14, mx_crouch_fl: 2.6, mx_crouch_fr: 2.6, mx_crouch_back: 2.06, mx_crouch_left: 2.04, mx_crouch_right: 2.04,
  mx_pistol_walk: 2.47, mx_pistol_back: 1.37, mx_pistol_left: 1.95, mx_pistol_right: 2.26, mx_pistol_run: 3.07, mx_rifle_sprint: 4.04 };   // verified: planted-foot drift < 0.1 m/s
function four(f, r, F, B, L, R) {            // 4-way set: diagonals blend the two cardinals
  const s = []; if (f > 0) s.push([F, f]); if (f < 0) s.push([B, -f]); if (r > 0) s.push([R, r]); if (r < 0) s.push([L, -r]);
  const t = s.reduce((a, x) => a + x[1], 0); return s.map(([n, w]) => [n, w / t]); }
const eight = (f, r) => [['mx_omni_run_' + (f > 0 ? 'f' : f < 0 ? 'b' : '') + (r > 0 ? 'r' : r < 0 ? 'l' : ''), 1]];
// pistols: the pistol clips have short strides (capped at 6.1 m/s forward, 2.7 back), so the legs use the long-stride run set and the arms keep the pistol run ([legs, weight, arms])
const PST = (f, r) => eight(f, r).map(([n, w]) => [n, w, 'mx_pistol_run']);
function plan(f, r) {                         // crouch is a 0-1 amount (S.ck): mid-transition the stand and crouch sets cross-fade, same phase, so the legs bend smoothly
  const ck = S.ck || 0; if (ck < 0.02) return planRaw(f, r, false); if (ck > 0.98) return planRaw(f, r, true);
  const a = planRaw(f, r, false), b = planRaw(f, r, true);
  return { set: [...a.set.map(([n, w, u]) => [n, w * (1 - ck), u]), ...b.set.map(([n, w, u]) => [n, w * ck, u])], V: a.V + (b.V - a.V) * ck, arms: ck < 0.5 ? a.arms : b.arms };
}
function planRaw(f, r, crouch) {               // which clips drive the body, the speed wanted (m/s), and whether they also drive the arms
  const pist = K(S.gun) === 'pistol', hot = aiming() || S.trigger;
  if (crouch) return { set: f > 0 && r && clips.mx_crouch_fl ? [[r > 0 ? 'mx_crouch_fr' : 'mx_crouch_fl', 1]] : four(f, r, 'mx_crouch_fwd', 'mx_crouch_back', 'mx_crouch_left', 'mx_crouch_right'), V: LOCO.crouch, arms: !pist };
  if (S.sprint) { if (f > 0 && !r) return { set: [['mx_rifle_sprint', 1, pist ? 'mx_pistol_run' : undefined]], V: LOCO.sprint, arms: true };
    return { set: pist ? PST(f, r) : eight(f, r), V: LOCO.sprintSide, arms: true }; }
  if (S.ads) return pist ? { set: four(f, r, 'mx_pistol_walk', 'mx_pistol_back', 'mx_pistol_left', 'mx_pistol_right'), V: LOCO.adsPistol, arms: true }
    : { set: four(f, r, 'mx_walk_fwd', 'mx_walk_back', 'mx_walk_left', 'mx_walk_right'), V: LOCO.ads, arms: true };
  return { set: pist ? PST(f, r) : eight(f, r), V: pist ? LOCO.jogPistol : LOCO.jog, arms: !hot };
}
// target ground speeds (m/s). Playback rate = target / clip speed (kept within 0.75-2x), and the body moves at rate x clip speed.
// Apex Legends ground speeds (1 hammer unit = 1 inch): walk 173.5 hu/s, sprint 260, crouch 80, ADS ~half walk
// v647, user: faster-paced game -> about +17% over Apex (was 4.41 / 6.6 / 2.2 / 2.03); keep in step with MV below
const LOCO = { jog: 5.15, jogPistol: 5.15, sprint: 7.75, sprintSide: 7.75, ads: 2.2, adsPistol: 2.2, crouch: 2.35 };
function upperPose() {                         // standing / aiming pose of the arms when the legs don't drive them
  const k = K(S.gun); if (!S.gun) return 'mx_rifle_idle';
  if ((S.ck || 0) > 0.5 && k === 'rifle') return (aiming() || S.trigger) && clips.mx_crouch_aim_idle ? 'mx_crouch_aim_idle' : 'mx_crouch_idle';
  if (aiming() || S.trigger || S.move === 'slide' || S.airborne) return 'mx_' + k + '_aim';
  return PG[S.gun]?.idle || 'mx_' + k + '_idle';
}
// Mixamo 'Jump' (rifle): crouch 0.30-0.83 s, feet leave the floor ~0.88 s, touch down ~1.42 s, recover by ~1.9 s
const J = { take: 0.88, land: 1.42, end: 1.9, air: 0.74, landT: 0.4 };
// part of each clip played: [start, end] fraction for mantles (the pull-over), climb = playback speed multiplier
const CLW = { mx_mantle_high: [0.3, 0.97], mx_mantle_low: [0.15, 0.95], mx_climb_wall: [0, 1, 1.6] };
function locomotion(dt, f, r) {
  const P = S.move === 'normal' && !S.airborne && (f || r) ? plan(f, r) : S.wr ? { set: [['mx_rifle_sprint', 1]], V: LOCO.sprint, arms: false } : null, pz = upperPose();
  S.poseName = pz; let armsLoco = false, legsMove = false, target = 0;
  // Mixamo climb / mantle clips (refs/mixamo/clips3, root motion stripped - physics moves the body): full body, scrubbed by the
  // climb timer / mantle progress. Gun stays in the right hand, left hand comes off it (NOGRIP).
  const CL = S.mantle ? (S.mantle.b.y - S.mantle.a.y > 0.9 ? 'mx_mantle_high' : 'mx_mantle_low') : S.climbing ? 'mx_climb_wall' : null;
  if (CL && clips[CL]) {
    const lo = mixer.clipAction(lower(CL)), up = mixer.clipAction(upper(CL)), d = clips[CL].duration;
    const [a0, a1] = CLW[CL], t = S.mantle ? (a0 + (a1 - a0) * Math.min(1, S.mantle.t / S.mantle.T)) * d : ((S.climbT || 0) * CLW[CL][2]) % d;
    pose(lo, 'lo', 1, 12).manual = true; pose(up, 'up', 1, 12).manual = true; lo.time = up.time = t;
    for (const [a, e] of W) if (e.manual) a.timeScale = 0;
    S.cfixT = 0; S.upperAct = S.one || up; S.poseName = CL; return 0;
  }
  if ((S.airborne && !S.wr) || S.land > 0) {
    const a = mixer.clipAction(lower('mx_rifle_jump')); pose(a, 'lo', S.airborne ? 1 : S.land / J.landT * (S.landK ?? 1) * (P ? 0.45 : 1), 14).manual = true;
    a.time = S.airborne ? J.take + (J.land - J.take) * (S.airU = S.fly ? THREE.MathUtils.damp(S.airU || 0, S.fly.out ? 0.2 : 0.06, 8, dt) : S.airT < 0.1 ? S.airT / J.air : Math.max(Math.min(S.airT / J.air, 1) * (S.flyUsed ? 0 : 1), THREE.MathUtils.damp(S.airU || 0, S.flyUsed ? THREE.MathUtils.clamp(-S.vy / 9, 0.1, 0.95) : 1, 6, dt))) : J.land + (J.end - J.land) * (1 - S.land / J.landT); }
  // slide: drop in, then stay down for as long as the slide lasts (the clip's own stand-up used to run on a timer, upright while still gliding).
  // The stand-up plays once the slide is really over, and the walk / run / crouch legs fade in underneath it.
  let rk = 1; const rr = (r) => rk < 1 ? 40 : r;            // rk: how far the walking legs have taken over during the stand-up
  if (S.move === 'slide') {
    const a = mixer.clipAction(lower('mx_omni_slide')); pose(a, 'lo', 1, 12).manual = true;
    S.slT = a.time = 0.43 + 0.27 * (1 - Math.exp(-S.moveT * 3.5)) + 0.06 * (1 - THREE.MathUtils.smoothstep(hsp(), 5, 10)); S.slR = 0; legsMove = true;
  } else if (S.slT != null) {
    S.slR += dt; const u = S.slR / SL_UP; if (u >= 1 || S.airborne) S.slT = null;
    else { const a = mixer.clipAction(lower('mx_omni_slide')); rk = THREE.MathUtils.smoothstep(u, 0.1, 1); pose(a, 'lo', 1 - rk, 40).manual = true; a.time = S.slT + ((S.crouch ? 1.2 : 1.45) - S.slT) * THREE.MathUtils.smoothstep(u, 0, 1); }
  }
  if (S.move === 'slide') { /* legs set above */ } else if (!S.airborne || S.wr) {
    if (P) {
      let sv = 0, si = 0; for (const [n, w] of P.set) { sv += w * NATIVE[n]; si += w / clips[n].duration; }
      target = THREE.MathUtils.clamp(P.V / sv, 0.75, 2) * sv; S.phase = (S.phase + dt * (Math.min(S.vel.length(), S.wr ? 8.6 : 99) / sv) * si) % 1;
      for (const [n, w, u] of P.set) { pose(mixer.clipAction(lower(n)), 'lo', w * rk, rr(9)).loco = true; if (P.arms) pose(mixer.clipAction(upper(u || n)), 'up', w, 9).loco = true; }
      armsLoco = P.arms; legsMove = true;
    } else { const lw = S.land > 0 ? 1 - S.land / J.landT : 1, ck = S.ck || 0;
      const up = !S.crouch, tn = up ? 'mx_crouch_to_stand' : 'mx_stand_to_crouch', tb = ck > 0.02 && ck < 0.98 && clips[tn] ? Math.min(1, 1.6 * Math.sin(Math.PI * ck)) : 0;
      if (ck < 0.98) pose(mixer.clipAction(lower(pz)), 'lo', rk * lw * (1 - ck) * (1 - tb), rr(12));
      if (ck > 0.02) pose(mixer.clipAction(lower(pz === 'mx_crouch_aim_idle' ? pz : 'mx_crouch_idle')), 'lo', rk * lw * ck * (1 - tb), rr(12));
      if (clips[tn]) { const ta = mixer.clipAction(lower(tn)); pose(ta, 'lo', rk * lw * tb, rr(30)).manual = true; ta.time = trTime(tn, up ? 1 - ck : ck); } }
  }
  if (!armsLoco) pose(mixer.clipAction(upper(pz)), 'up', 1, 8);
  for (const [a, e] of W) { if (e.loco) { a.timeScale = 0; a.time = S.phase * a.getClip().duration; } else if (e.manual) a.timeScale = 0; }
  S.cfixT = legsMove && (S.one || !armsLoco) ? 1 : 0;     // arms from another clip than the legs: turn the chest back to the crosshair
  let best = null, bw = -1; for (const [a, e] of W) if (e.g === 'up' && e.t > bw) { bw = e.t; best = a; }
  S.upperAct = S.one || best; return target;
}
// The leg clip's hips can face off-axis (strafes, diagonals, slide). An upper-body clip authored over forward-facing hips then
// twists with them. Measure the hips' yaw against the hips the arm clip was authored with and turn the spine back by it.
const SL_UP = 0.5;   // seconds from the end of a slide to fully up
const HIPQ = {}, Y_UP = new THREE.Vector3(0, 1, 0);
let cfDt = 1 / 60;
function chestFix(amt, ref) {
  if (amt < 0.01 || !clips[ref]) return; const h = bones.mixamorigHips;
  if (!(ref in HIPQ)) { const t = clips[ref].tracks.find((k) => k.name === 'mixamorigHips.quaternion'); HIPQ[ref] = t ? new THREE.Quaternion().fromArray(t.values, 0) : null; }
  let q0 = HIPQ[ref]; if (!q0) return; man.updateMatrixWorld(true);
  if ((S.slW || 0) > 0) { if (!S.cfQ) S.cfQ = q0.clone(); else S.cfQ.slerp(q0, 1 - Math.exp(-8 * cfDt)); q0 = S.cfQ; } else S.cfQ = null;   // slide in / out: the reference crossfades with the arm clips (rate 8), so the chest doesn't pop
  const pw = h.parent.getWorldQuaternion(new THREE.Quaternion()), d = pw.clone().multiply(h.quaternion).multiply(pw.clone().multiply(q0).invert());
  const v = new THREE.Vector3(Math.sin(man.rotation.y), 0, Math.cos(man.rotation.y)).applyQuaternion(d);
  let yaw = Math.atan2(v.x, v.z) - man.rotation.y; yaw = Math.atan2(Math.sin(yaw), Math.cos(yaw)); S.hipYaw = yaw;
  const q = new THREE.Quaternion().setFromAxisAngle(Y_UP, -yaw * amt / 3);
  for (const n of ['mixamorigSpine', 'mixamorigSpine1', 'mixamorigSpine2']) rotWorld(bones[n], q);
}
// ---- slide / jump
S.move = 'normal'; S.moveT = 0; S.moveDir = new THREE.Vector3(); S.vy = 0; S.airborne = false; S.airT = 0; S.land = 0; S.vel = new THREE.Vector3(); S.phase = 0;
function moveDir() { const A = moveAxes(), f = A[2], r = A[3];
  const v = new THREE.Vector3(Math.sin(S.yaw) * f - Math.cos(S.yaw) * r, 0, Math.cos(S.yaw) * f + Math.sin(S.yaw) * r);
  return v.lengthSq() ? v.normalize() : null; }
// ---- Apex-style movement (Source / Titanfall lineage), all in m/s. 1 hu = 0.0254 m.
// ground: Source accelerate + friction (stop speed 100 hu/s); air: wish speed capped (air strafing, no free speed);
// slide: needs >= 200 hu/s, +150 hu/s boost capped at 400 hu/s with a cooldown, near-frictionless first ~0.55 s then bleeds to crouch speed;
// slide-jump keeps all momentum; landing with crouch held at speed drops straight into a slide; a jump on the landing frame skips friction (b-hop).
const HU = 0.0254;
const MV = { walk: 5.15, sprint: 7.75, crouch: 2.35, accel: 10, friction: 6, stopSpd: 100 * HU,
  grav: 20.8, jumpV: 7.69,                                                                       // 56 hu high, 0.74 s in the air (research/movement_flight.md)
  fatMin: 0.15, fatMax: 0.75, fatFrac: 0.3, hopLoss: 50 * HU,                                    // jump fatigue: x0.3 height right after landing -> full at 0.75 s; hops bleed speed above sprint
  lurFull: 0.2, lurEnd: 0.4, lurK: 0.75, lurLoss: 0.06, lurMax: 14,                              // lurch: a NEW direction press just after a jump bends the momentum
  climbV: 4.0, climbMax: 0.45, mantleReach: 1.35, step: 0.45, radius: 0.32, wbOut: 6.2, wbUp: 6.4, wbWin: 0.14,
  airCap: 60 * HU, airAccel: 14, slideMin: 232 * HU, slideAirH: 90 * HU, slideAirV: 200 * HU, slideBoost: 150 * HU, slideCap: 460 * HU, slideCD: 2.0, slideFlat: 0.95, slideFric: 1.25, slideSteer: 2.5,
  coyote: 0.2, jbuf: 0.14, sgWin: 0.3, sgSpeed: 9.0,                                             // sgWin: jump in the last 30% of a mantle = superglide
  // Destiny 2-style lift + glide: jump press in the air = launch (front-loaded, eases off as energy drains), then a float that sinks faster as it empties.
  // Hold = flies while held. Tap = stays on until the next tap. Cut it and restart it on whatever energy is left; landing refills.
  flyDelay: 0.1, flyCD: 0.12, flyFuel: 1.2, flyGlide: 2.8, flyBurstV: 6.6, flyBurstT: 0.1, flyBurstH: 2.4, flyClimb: 5.0, flyClimbEnd: 1.2, flyCatch: 0.3,
  flyFloat0: -0.7, flyFloat1: -3.0, flyH: 8.3, flySteer: 13, flyDrag: 0.22, flyMaxH: 11.5, flySoft: 0.35,
  // Borderlands 4-style air dash (research/air_dash.md): any direction while flying, a hard burst that settles into a faster glide. Each one burns half a jet meter.
  dashV: 22, dashT: 0.17, dashEase: 0.16, dashOut: 11.5, dashCost: 0.5, dashCD: 0.38,
  // Titanfall 2-style wall run (research/wall_run.md): grips, then gravity slowly wins; speed builds above a sprint, a jump off keeps it all and adds a kick away from the wall
  wrT: 1.75, wrGrip: 0.95, wrSpeed: 10.2, wrAccel: 6, wrMax: 14, wrDrag: 1.4, wrMin: 3.6, wrRise: 0.35, wrSag: -3.6, wrReach: 0.46, wrGap: 0.38, wrHigh: 0.45, wrJumpOut: 5.0, wrJumpUp: 7.2, wrKick: 1.4, wrLate: 1.0, wrCoyote: 0.2, wrRefuel: 0.5,
  // momentum (from the Apex ranked footage): nothing on the ground should eat the speed you earned
  carryT: 0.35, carryK: 0.12, carve: 1.0, slideOut: 5.4, stepGain: 9, mantleKeep: 0.8, mantleOut: 6.6 };
window.__MV = MV;
const hsp = () => Math.hypot(S.vel.x, S.vel.z);
function accelerate(wd, ws, a, dt, cap) { const cur = S.vel.x * wd.x + S.vel.z * wd.z, add = Math.min(ws, cap === undefined ? ws : cap) - cur; if (add <= 0) return;
  const k = Math.min(a * ws * dt, add); S.vel.x += wd.x * k; S.vel.z += wd.z * k; }
function friction(k, dt) { const sp = hsp(); if (sp < 1e-3) { S.vel.x = S.vel.z = 0; return; } const ns = Math.max(0, sp - Math.max(sp, MV.stopSpd) * k * dt) / sp; S.vel.x *= ns; S.vel.z *= ns; }
const crouchHeld = () => !!(keys.KeyC || keys.ControlLeft);
// ---- solid world: player = vertical capsule (radius 0.32, 1.8 m), boxes are AABBs; steps <= 0.45 m are walked up
function groundAt(x, z, y) { let g = wadeY(x, z); const r = MV.radius * 0.6;
  for (const b of colsNear(x, z)) if (x > b.min.x - r && x < b.max.x + r && z > b.min.z - r && z < b.max.z + r && b.max.y <= y + MV.step) g = Math.max(g, b.max.y); return g; }
function collide() { let res = null; const y = man.position.y, P = MV.radius;
  for (const b of colsNear(man.position.x, man.position.z)) { if (b.max.y <= y + MV.step || b.min.y >= y + 1.8) continue;
    const x = man.position.x, z = man.position.z, l = x - (b.min.x - P), rr = b.max.x + P - x, f = z - (b.min.z - P), k = b.max.z + P - z;
    const E = -0.04; if (l <= E || rr <= E || f <= E || k <= E) continue; if (b.min.y > y + 1.1 || (b.min.y > y + MV.step && Math.min(l, rr, f, k) > 0.4)) { if (S.vy > 0 && Math.min(l, rr, f, k) > 0.06) S.vy = 0; if (Math.min(l, rr, f, k) > 0.06 && S.airborne && b.min.y - 1.8 >= groundAt(x, z, y)) { man.position.y = b.min.y - 1.8; if (S.vy > 0) S.vy = 0; } if (Math.min(l, rr, f, k) > 0.12) continue; } const n = new THREE.Vector3();   // 4 cm contact skin: touching a wall counts every frame
    if (Math.min(l, rr) < Math.min(f, k)) { n.x = l < rr ? -1 : 1; man.position.x += n.x * Math.max(0, Math.min(l, rr)); if (S.vel.x * n.x < 0) S.vel.x = 0; }
    else { n.z = f < k ? -1 : 1; man.position.z += n.z * Math.max(0, Math.min(f, k)); if (S.vel.z * n.z < 0) S.vel.z = 0; }
    res = { b, n }; } return res; }
// Apex mantle: airborne, pushing forward into a ledge whose top is within reach -> pull up and over (~0.3-0.65 s, momentum lost)
// Apex wall-climb: airborne, facing a taller wall (< 45 deg off) with forward held -> climb at a fixed speed for a limited time, once per jump
function startMantle(hit, sp = 0) { const b = hit.b, n = hit.n, rel = b.max.y - man.position.y, P = MV.radius;
  const to = new THREE.Vector3(THREE.MathUtils.clamp(man.position.x - n.x * (P + 0.3), b.min.x + 0.1, b.max.x - 0.1), b.max.y, THREE.MathUtils.clamp(man.position.z - n.z * (P + 0.3), b.min.z + 0.1, b.max.z - 0.1));
  S.mantle = { t: 0, T: (0.3 + 0.35 * Math.max(0, rel) / MV.mantleReach) * (rel < 0.95 && sp > 5.5 ? 0.72 : 1), out: Math.max(MV.walk * 0.6, Math.min(MV.mantleOut, sp * MV.mantleKeep)), a: man.position.clone(), b: to, d: n.clone().negate() };
  S.vel.set(0, 0, 0); S.vy = 0; S.climbing = false; S.crouch = false; endWall(); endFly(true); sfx('cloth'); }
// ---- procedural climb / mantle body (no mocap clip in the library): left hand slaps up the wall hand-over-hand (or plants on the
// ledge and pushes while the body rises), gun drops to a one-hand low carry, chest leans into the wall, legs scramble / tuck.
function climbPose(dt) {
  const M = S.mantle, on = !!(M || S.climbing); S.climbW = THREE.MathUtils.damp(S.climbW || 0, on ? 1 : 0, on ? 16 : 8, dt);
  const w = S.climbW; if (w < 0.02 || S.fp) return;
  CPS = CPB.map((n) => [bones[n], bones[n].quaternion.clone()]);   // snapshot: undone at the start of the next frame (some bones are not reset by the mixer)
  man.updateMatrixWorld(true);
  const fw = new THREE.Vector3(Math.sin(man.rotation.y), 0, Math.cos(man.rotation.y)), rt = new THREE.Vector3(-fw.z, 0, fw.x).negate();   // rt = character's right
  S.climbPh = (S.climbPh || 0) + dt * (M ? 0 : 9);
  const ph = S.climbPh, u = M ? Math.min(1, M.t / M.T) : 0;
  rotWorld(bones.mixamorigSpine1, _cq.setFromAxisAngle(rt, (M ? 0.35 * Math.sin(Math.PI * u) : 0.22) * w));            // lean into the wall / over the ledge
  rotWorld(bones.mixamorigRightArm, _cq.setFromAxisAngle(rt, 0.55 * w));                                             // gun to a low carry
  const t = new THREE.Vector3();
  if (M) t.set(M.b.x, M.b.y + 0.03, M.b.z).addScaledVector(M.d, -0.22).addScaledVector(rt, -0.22);                   // palm planted on the ledge
  else t.copy(man.position).addScaledVector(fw, 0.34).addScaledVector(rt, -0.2).setY(man.position.y + 1.85 + 0.22 * Math.sin(ph));
  twoBoneIK(bones.mixamorigLeftArm, bones.mixamorigLeftForeArm, bones.mixamorigLeftHand, t, w);
  const kL = M ? 0.9 * Math.sin(Math.PI * u) : 0.55 * Math.sin(ph), kR = M ? 0.5 * Math.sin(Math.PI * u) : -0.55 * Math.sin(ph);
  rotWorld(bones.mixamorigLeftUpLeg, _cq.setFromAxisAngle(rt, -kL * w)); rotWorld(bones.mixamorigRightUpLeg, _cq.setFromAxisAngle(rt, -kR * w));   // knees up / scramble
  rotWorld(bones.mixamorigLeftLeg, _cq.setFromAxisAngle(rt, (0.5 + Math.max(0, kL)) * w)); rotWorld(bones.mixamorigRightLeg, _cq.setFromAxisAngle(rt, (0.5 + Math.max(0, kR)) * w));
}
const _cq = new THREE.Quaternion(), CPB = ['mixamorigSpine1', 'mixamorigRightArm', 'mixamorigLeftArm', 'mixamorigLeftForeArm', 'mixamorigLeftHand', 'mixamorigLeftUpLeg', 'mixamorigRightUpLeg', 'mixamorigLeftLeg', 'mixamorigRightLeg'];
let CPS = null;
function climbUndo() { if (!CPS) return; for (const [b, q] of CPS) b.quaternion.copy(q); CPS = null; }
// ---- Titanfall 2-style wall run. Any wall face taller than the chest works: jump at it (or fly into it) while moving along it.
S.wr = null; S.wrW = 0; S.wrPre = 0; const WN = [new THREE.Vector3(1, 0, 0), new THREE.Vector3(-1, 0, 0), new THREE.Vector3(0, 0, 1), new THREE.Vector3(0, 0, -1)];
// nearest face looking along n at (x, z): tall = must cover shin to chest, otherwise anything the body would hit. d = distance from the body's centre
function wallAt(n, x, z, reach, tall) { let best = null; const y = man.position.y;
  for (const b of colsNear(x, z)) { if (tall ? b.min.y > y + 0.7 || b.max.y < y + 1.15 : b.max.y <= y + MV.step || b.min.y >= y + 1.8) continue;
    const d = n.x ? (x - (n.x > 0 ? b.max.x : b.min.x)) * n.x : (z - (n.z > 0 ? b.max.z : b.min.z)) * n.z; if (d < -0.12 || d > reach) continue;
    if (n.x ? z < b.min.z - 0.05 || z > b.max.z + 0.05 : x < b.min.x - 0.05 || x > b.max.x + 0.05) continue; if (!best || d < best.d) best = { b, d }; } return best; }
const planeOf = (n, d) => (man.position.x * n.x + man.position.z * n.z) - d;
function tryWall(px, pz, wd) { if (S.dead || S.mantle || S.climbing || S.airT < 0.08 || S.vy < -11 || moveAxes()[0] <= 0 || !wd.lengthSq() || (S.fly && S.fly.dash) || S.time - (S.wrT ?? -9) < 0.12) return;
  if (man.position.y - groundAt(man.position.x, man.position.z, man.position.y) < MV.wrHigh) return; const sp = Math.hypot(px, pz), fx = Math.sin(S.yaw), fz = Math.cos(S.yaw);
  for (const n of WN) { const face = -(fx * n.x + fz * n.z), into = -(px * n.x + pz * n.z), push = -(wd.x * n.x + wd.z * n.z); if (face > 0.72 || face < -0.4 || (S.fly ? push < 0.15 : into < 0.25 && push < 0.1)) continue;
    const ax = px + n.x * into, az = pz + n.z * into, al = Math.hypot(ax, az); if (al < MV.wrMin) continue; const dx = ax / al, dz = az / al; if (wd.x * dx + wd.z * dz < 0.3) continue;
    const w = wallAt(n, man.position.x, man.position.z, MV.wrReach, true); if (!w) continue; const pl = planeOf(n, w.d), L = S.wrLast;
    if (L && L.n === n && Math.abs(L.p - pl) < 0.6 && man.position.y > L.y - 0.6) continue;                       // the same wall only again from lower down: no climbing by re-grabbing
    if (S.fly) endFly(true); S.climbUsed = true; S.wrC = null; S.wallN = null;
    S.wr = { t: 0, n, dx, dz, y0: man.position.y, p: pl, v: Math.min(Math.max(al, sp * 0.94), MV.wrMax), lost: 0, top: w.b.max.y }; S.vy = S.vy < 0 ? S.vy * 0.3 : Math.min(S.vy, 3.4); S.land = 0; S.crouch = false; S.wrN = (S.wrN || 0) + 1;
    S.flyFuel = Math.max(S.flyFuel, MV.flyFuel * MV.wrRefuel); S.flyGl = Math.max(S.flyGl, MV.flyGlide * MV.wrRefuel); S.flyUsed = false;      // touching a wall gives half the jets back
    S.stepAcc = 0.9; FEEL.wall(wallSide(n)); sfxMove('land', 0.6, 1.25); sfxMove('cloth', 0.6); FFX.kick(man.position, n, 6); PAD.pulse(0.35, 0.3, 90); return; } }
const wallSide = (n) => n.x * Math.cos(S.yaw) - n.z * Math.sin(S.yaw);                             // +1 = the wall is on your right, -1 = left, fades as you look away
function endWall() { const R = S.wr; if (!R) return; S.wr = null; S.wrLast = { n: R.n, p: R.p, y: R.y0 }; S.wrT = S.time; S.wrC = R; S.jumped = true; }
function wallStep(R, dt, wd) { R.t += dt; const g = Math.max(0, (R.t - MV.wrGrip) / (MV.wrT - MV.wrGrip)), a = moveAxes();
  R.v = R.v < MV.wrSpeed ? Math.min(MV.wrSpeed, R.v + MV.wrAccel * dt) : Math.max(MV.wrSpeed, R.v - MV.wrDrag * dt);
  S.vy = THREE.MathUtils.damp(S.vy, g ? MV.wrRise + (MV.wrSag - MV.wrRise) * g * g * (3 - 2 * g) : MV.wrRise, 7, dt); if (S.vy > 0 && R.top - man.position.y < 1.4) S.vy = 0;   // never carried over the top edge
  S.vel.x = R.dx * R.v; S.vel.z = R.dz * R.v;
  if (R.t >= MV.wrT || S.dead || a[0] <= 0 || wd.x * R.dx + wd.z * R.dz < -0.1 || wd.x * R.n.x + wd.z * R.n.z > 0.8) { endWall(); S.vel.x += R.n.x * 1.2; S.vel.z += R.n.z * 1.2; } }
function wallHug(dt) { const R = S.wr, p = man.position, al = S.vel.x * R.dx + S.vel.z * R.dz; if (al < R.v * 0.4) { endWall(); return; }        // ran into something
  const w = wallAt(R.n, p.x, p.z, MV.wrReach + 0.3, true), a = wallAt(R.n, p.x + R.dx * 0.55, p.z + R.dz * 0.55, MV.wrReach, false);              // look ahead: ledges and pillars up to ~40 cm are stepped around
  if (!w) { R.lost += dt; if (R.lost > 0.07) endWall(); return; } R.lost = 0; R.top = w.b.max.y; R.p = planeOf(R.n, w.d);
  const d = MV.wrGap - Math.min(w.d, a ? a.d : 9), m = Math.sign(d) * Math.min(Math.abs(d), 7 * dt); p.x += R.n.x * m; p.z += R.n.z * m; }
function wallJump() { const R = S.wr || S.wrC; endWall(); S.wrC = null; const wd = moveDir(), u = R.t / MV.wrT, k = R.t < 0.16 ? MV.wrKick : u > 0.8 && u < 1 ? MV.wrLate : 0, v = Math.min(R.v + k, MV.wrMax + 1), n = R.n;
  S.vel.set(R.dx * v + n.x * MV.wrJumpOut, 0, R.dz * v + n.z * MV.wrJumpOut); if (wd) { S.vel.x += wd.x * 0.8; S.vel.z += wd.z * 0.8; }                // instant kick or last-moment jump = small speed bonus
  S.vy = MV.wrJumpUp; S.airborne = true; S.airT = 0; S.jumped = true; S.jumpT = S.time; S.wrJ = (S.wrJ || 0) + 1; FEEL.bounce(wallSide(n)); sfxMove('jump', 1.15, 0.95); sfxMove('step', 1.2, 0.9); sfxMove('cloth', 0.5); FFX.kick(man.position, n, 12); PAD.pulse(0.5, 0.35, 110); }
// view leans away from a wall you are about to reach (starts before contact)
function wallSense(dt) { let to = 0; if (S.wr) to = wallSide(S.wr.n); else if (S.airborne && !S.mantle && !S.climbing && !S.dead && moveAxes()[0] > 0 && hsp() > MV.wrMin && man.position.y - groundAt(man.position.x, man.position.z, man.position.y) > MV.wrHigh)
    for (const n of WN) { const s = wallSide(n), into = -(S.vel.x * n.x + S.vel.z * n.z); if (Math.abs(s) < 0.7 || into < 0.6) continue; const w = wallAt(n, man.position.x, man.position.z, 0.32 + into * 0.3, true); if (w && !(S.wrLast && S.wrLast.n === n && Math.abs(S.wrLast.p - planeOf(n, w.d)) < 0.6 && man.position.y > S.wrLast.y - 0.6)) to = s * 0.55 * (1 - Math.max(0, w.d - 0.4) / (into * 0.3)); }
  S.wrPre = THREE.MathUtils.damp(S.wrPre, THREE.MathUtils.clamp(to, -1, 1), S.wr ? 11 : 8, dt); S.wrW = THREE.MathUtils.damp(S.wrW, S.wr ? 1 : 0, S.wr ? 13 : 9, dt); if (S.wr) S.wrV = S.wr; }
// third-person body: hips lean off the wall round the running line (feet to the wall, head out) and turn into the run; the free hand slides along a wall on the left
const WPB = ['mixamorigHips', 'mixamorigSpine', 'mixamorigSpine1', 'mixamorigSpine2', 'mixamorigLeftArm', 'mixamorigLeftForeArm', 'mixamorigLeftHand', ...['Thumb', 'Index', 'Middle', 'Ring', 'Pinky'].flatMap((f) => [1, 2, 3].map((i) => 'mixamorigLeftHand' + f + i))]; let WPS = null;
const _wax = new THREE.Vector3(), _wq = new THREE.Quaternion(), _wt = new THREE.Vector3();
function wallUndo() { if (!WPS) return; for (const [b, q] of WPS) b.quaternion.copy(q); WPS = null; }
function wallPose() { const w = S.wrW, R = S.wrV; if (w < 0.01 || !R || S.fp) return; WPS = WPB.filter((n) => bones[n]).map((n) => [bones[n], bones[n].quaternion.clone()]); man.updateMatrixWorld(true);
  let dy = Math.atan2(R.dx, R.dz) - man.rotation.y; dy = THREE.MathUtils.clamp(Math.atan2(Math.sin(dy), Math.cos(dy)), -0.9, 0.9);
  rotWorld(bones.mixamorigHips, _wq.setFromAxisAngle(Y_UP, dy * w)); _wax.set(R.dx, 0, R.dz); const s = Math.sign(R.dz * -R.n.x + R.dx * R.n.z) || 1;      // sign that tips the head toward n
  rotWorld(bones.mixamorigHips, _wq.setFromAxisAngle(_wax, s * 0.36 * w)); rotWorld(bones.mixamorigSpine, _wq.setFromAxisAngle(_wax, -s * 0.1 * w)); rotWorld(bones.mixamorigSpine1, _wq.setFromAxisAngle(_wax, -s * 0.08 * w)); }
const wallHandOn = () => !!(S.wr && -wallSide(S.wr.n) > 0.45 && !aiming() && !S.trigger && !S.busy && !S.one); S.wrH = 0;
function palmTo(B, wrist, up, thumb, k) { const p = (n) => B[wrist + n].getWorldPosition(new THREE.Vector3()), h = B[wrist], a = p('Middle1').sub(h.getWorldPosition(new THREE.Vector3())).normalize(), b = p('Index1').sub(p('Pinky1')); b.addScaledVector(a, -b.dot(a)).normalize();
  const u = up.clone().normalize(), t = thumb.clone().addScaledVector(u, -thumb.dot(u)).normalize(), m = (x, y) => new THREE.Matrix4().makeBasis(x, y, new THREE.Vector3().crossVectors(x, y)), q = new THREE.Quaternion().setFromRotationMatrix(m(u, t).multiply(m(a, b).transpose()));
  rotWorld(h, new THREE.Quaternion().slerp(q, k)); }
window.__palmTo = palmTo;
function wallHand() { const w = S.wrH * S.wrW, R = S.wrV; if (w < 0.01 || !R || S.fp) return; const p = man.position, ph = (S.phase || 0) * Math.PI * 2;
  _wt.set(p.x, p.y + 1.52 + 0.05 * Math.sin(ph), p.z).addScaledVector(_wax.set(R.dx, 0, R.dz), 0.34 + 0.07 * Math.cos(ph)).addScaledVector(R.n, 0.05 - MV.wrGap); twoBoneIK(bones.mixamorigLeftArm, bones.mixamorigLeftForeArm, bones.mixamorigLeftHand, _wt, w);
  palmTo(bones, 'mixamorigLeftHand', new THREE.Vector3(R.dx * 0.5, 1, R.dz * 0.5), new THREE.Vector3(R.dx, 0, R.dz), w); man.updateMatrixWorld(true); }
function apexMove(dt, wd, ws) { const preX = S.vel.x, preZ = S.vel.z, preS = Math.hypot(preX, preZ);
  if (S.mantle) { const M = S.mantle; M.t += dt; if (S.sgReq && M.t / M.T >= 1 - MV.sgWin) { S.sgReq = false; superglide(); return; } const u = Math.min(1, M.t / M.T), up = Math.min(1, u / 0.7), fw = Math.max(0, (u - 0.45) / 0.55);
    man.position.set(M.a.x + (M.b.x - M.a.x) * fw, M.a.y + (M.b.y - M.a.y) * (1 - (1 - up) ** 2), M.a.z + (M.b.z - M.a.z) * fw);
    if (u >= 1) { S.mantle = null; S.wr = null; S.wrLast = null; S.wrC = null; S.airborne = false; endFly(true); refuel(); S.sgReq = false; S.vy = 0; S.gT = 0; S.climbT = 0; S.climbUsed = false; S.land = J.landT * 0.5;
      { const o = moveAxes()[0] > 0 ? M.out : MV.walk * 0.6; S.vel.set(M.d.x * o, 0, M.d.z * o); } S.landAt = S.time; S.fatigue = false; sfxMove('land', 0.7); }
    return; }
  if (ws > 0 && !S.airborne && S.move === 'normal') S.wishV = ws;
  if (S.airborne) {
    const F = S.fly;
    if (wd.lengthSq() && !S.climbing && !S.wr) { if (!F) accelerate(wd, S.wishV || MV.walk, MV.airAccel, dt, MV.airCap); }
    S.airT += dt; S.flySoft = Math.max(0, (S.flySoft || 0) - dt);
    const vy0 = S.vy; if (F) flyStep(F, dt, wd); else if (S.wr) wallStep(S.wr, dt, wd); else S.vy -= MV.grav * (1 - 0.65 * S.flySoft / MV.flySoft) * dt;   // a cut flight hangs for a beat before gravity takes over
    man.position.y += (F ? S.vy : (vy0 + S.vy) / 2) * dt;                                        // midpoint: same arc at 30 and 144 fps
    const g = groundAt(man.position.x, man.position.z, man.position.y);
    if (man.position.y < g && S.vy >= 0) man.position.y = g;                                      // rising ground under a flight or a jump
    if (man.position.y <= g && S.vy < 0) { const fell = -S.vy, wasFly = !!S.fly || (S.time - (S.flyEndT ?? -9)) < 1.2;
      man.position.y = g; S.vy = 0; S.airborne = false; S.gT = 0; S.climbing = false; S.climbT = 0; S.climbUsed = false; endFly(true); refuel(); S.wr = null; S.wrLast = null; S.wrC = null;
      const hard = Math.min(1, fell / 13); sfxMove('land', 0.45 + 0.85 * hard, 1.08 - 0.2 * hard); FEEL.land(fell); PAD.land(fell); S.landK = THREE.MathUtils.clamp(fell / 10, 0.3, 1); S.landAt = S.time; S.fatigue = !!S.jumped;
      if (wasFly) sfxMove('fly_land', 0.35 + 0.5 * hard); if (fell > 5) FFX.land(man.position, hard);
      if (S.time - (S.jbufT ?? -9) <= MV.jbuf && !S.dead) { S.jbufT = -9; S.gT = 0; jump(); }       // buffered jump: lands and leaves on the same frame
      else if (crouchHeld() && (hsp() >= MV.slideMin || (hsp() >= MV.slideAirH && fell >= MV.slideAirV))) startSlide(true); else S.land = J.landT; }
  } else {
    if (S.fly) endFly(true); if (S.flyFuel < MV.flyFuel || S.flyGl < MV.flyGlide) refuel();
    S.gT = (S.gT || 0) + dt;
    if (S.move === 'slide') {
      S.moveT += dt; friction(0.12 + (MV.slideFric - 0.12) * THREE.MathUtils.smoothstep(S.moveT, MV.slideFlat * 0.7, MV.slideFlat + 0.45), dt);   // glides, then bites progressively (no kink)
      if (wd.lengthSq()) { const sp = hsp(), c = (S.vel.x * wd.x + S.vel.z * wd.z) / (sp || 1);
        if (sp > MV.crouch && c > 0.2 && c < 0.9999) { const cr = S.vel.z * wd.x - S.vel.x * wd.z, an = Math.sign(cr) * Math.min(Math.acos(Math.min(1, c)), MV.carve * dt), cs = Math.cos(an), sn = Math.sin(an), x = S.vel.x; S.vel.x = x * cs + S.vel.z * sn; S.vel.z = S.vel.z * cs - x * sn; }   // carves without losing speed
        else accelerate(wd, MV.crouch, MV.slideSteer, dt, 1.0); }
      if (wd.lengthSq() && !crouchHeld() && S.moveT > 0.35 && hsp() < (S.ads ? LOCO.ads * 1.2 : MV.slideOut)) { S.move = 'normal'; S.crouch = false; }   // still moving: rises straight into the walk (or run) at that speed, no dip and no stop in a crouch
      else if (hsp() < MV.crouch * 1.05) { S.move = 'normal'; S.crouch = true; S.ck = 1; }   // already low: settle straight into the crouch, never half-stand first
    } else {
      if (S.gT > 1.5 / 60) friction(MV.friction * (S.time - (S.landAt ?? -9) < MV.carryT && ws > 0 && hsp() > MV.sprint * 0.9 && S.vel.x * wd.x + S.vel.z * wd.z > 0.5 * hsp() ? MV.carryK : 1), dt);   // a landing at speed rolls on for a beat instead of braking
      if (ws > 0) accelerate(wd, ws, MV.accel, dt);
    }
    if (S.land > 0) S.land = Math.max(0, S.land - dt);
  }
  let hit = null; for (let n = Math.max(1, Math.ceil(hsp() * dt / 0.22)), i = 0; i < n; i++) { man.position.x += S.vel.x * dt / n; man.position.z += S.vel.z * dt / n; hit = collide() || hit; }   // short steps: a dash can never skip through a thin wall
  if (CITY && CITY.H && !S.airborne) { const p = man.position, h = landY(p.x, p.z); if (p.y - h < 0.5 && Math.abs(p.x) + Math.abs(p.z) > 0) { const gx = (landY(p.x + 0.6, p.z) - landY(p.x - 0.6, p.z)) / 1.2, gz = (landY(p.x, p.z + 0.6) - landY(p.x, p.z - 0.6)) / 1.2, sl = Math.hypot(gx, gz);      // too steep to run up: the uphill part of the speed is lost (jets, jumps and climbing still get you there)
      if (sl > 1.25) { const ux = gx / sl, uz = gz / sl, up = S.vel.x * ux + S.vel.z * uz; if (up > 0) { p.x -= ux * up * dt; p.z -= uz * up * dt; S.vel.x -= ux * up; S.vel.z -= uz * up; } if (sl > 1.6) { S.vel.x -= ux * 9 * dt; S.vel.z -= uz * 9 * dt; } } } }
  if (CITY && CITY.H) { const p = man.position, m = 792; if (Math.abs(p.x) > m || Math.abs(p.z) > m) { p.x = THREE.MathUtils.clamp(p.x, -m, m); p.z = THREE.MathUtils.clamp(p.z, -m, m); } }
  if (hit && S.fly && S.fly.dash) { const D = S.fly.dash; D.x = S.vel.x / D.v; D.z = S.vel.z / D.v; if (Math.hypot(D.x, D.z) < 0.25) { S.fly.dash = null; SHK.a = Math.max(SHK.a, 0.012); PAD.pulse(0.6, 0.3, 120); } }      // slides along the wall, or stops dead on a flat hit
  if (S.wr) wallHug(dt); else if (S.airborne && !S.mantle) tryWall(preX, preZ, wd);
  S.climbing = false;
  if (!S.airborne) { const g = groundAt(man.position.x, man.position.z, man.position.y);
    if (g < man.position.y - MV.step - 0.02) { S.airborne = true; S.vy = 0; S.airT = 0; S.coyoteT = S.time; S.jumped = false; if (S.move === 'slide') S.move = 'normal'; }   // walked / slid off an edge
    else { const st = g - man.position.y; if (st < -0.06 && S.move === 'slide') { const sp = hsp(), ns = Math.min(Math.max(sp, 13), Math.sqrt(sp * sp - 2 * MV.stepGain * st)); if (sp > 1) S.vel.multiplyScalar(ns / sp); }      // sliding down steps picks up speed
      if (Math.abs(st) > 0.03 && Math.abs(st) < 0.6) S.stepY = THREE.MathUtils.clamp((S.stepY || 0) - st, -0.6, 0.6); man.position.y = g; } }                                                                                          // step up onto low boxes
  else if (hit && !(S.wr && hit.n.dot(S.wr.n) > 0.9) && (keys.KeyW || (PAD && PAD.f > 0)) && !S.dead) {
    const fwd = new THREE.Vector3(Math.sin(S.yaw), 0, Math.cos(S.yaw)), facing = -fwd.dot(hit.n), rel = hit.b.max.y - man.position.y;
    if (facing > 0.7) {
      if (rel <= MV.mantleReach && rel > MV.step) startMantle(hit, preS);
      else if (!S.climbUsed && S.vy > -3) { S.climbT = (S.climbT || 0) + dt; S.vy = MV.climbV; S.climbing = true; endWall(); S.wallT = S.time; S.wallN = hit.n.clone(); if (S.fly) endFly(true);
        if (S.climbT >= MV.climbMax) { S.climbUsed = true; S.vy = Math.min(S.vy, 0.5); } } } }
}
function startSlide(air) { if (S.airborne || S.move === 'slide' || S.dead) return; const sp = hsp(); if (sp < (air ? MV.slideAirH : MV.slideMin * 0.97)) return;
  const d = new THREE.Vector3(S.vel.x, 0, S.vel.z).normalize();
  if (S.time - (S.slideBoostT ?? -99) > MV.slideCD) { const ns = Math.max(sp, Math.min(sp + MV.slideBoost, MV.slideCap)); S.vel.x = d.x * ns; S.vel.z = d.z * ns; }
  S.slideBoostT = S.time; FEEL.slide();                                                          // cooldown counts from the last slide entry
  S.move = 'slide'; S.moveT = 0; S.moveDir.copy(d); S.sprint = false; S.crouch = false; sfxMove('slide'); }
function jump() {                              // real jump: physics impulse, momentum kept (slide-jump keeps the slide speed); the clip only poses the body
  if (S.dead || S.fullAct) return;
  if (S.mantle) { S.sgReq = true; return; }                                                     // superglide: queued until the mantle's last 30%
  if (S.airborne) {
    if (S.wr || (S.wrC && !S.fly && S.time - (S.wrT ?? -9) <= MV.wrCoyote)) { wallJump(); return; }
    if (S.wallN && !S.mantle && S.time - (S.wallT ?? -9) <= MV.wbWin) { wallBounce(); return; }
    if (S.fly) { if (S.fly.t > 0.12) endFly(false); return; }                                      // second tap cuts the flight
    if (!S.jumped && S.time - (S.coyoteT ?? -9) <= MV.coyote && !S.fly) { S.coyoteT = -9; }      // coyote time: still counts as a ground jump
    else { const g = groundAt(man.position.x, man.position.z, man.position.y), h = man.position.y - g;
      if (S.vy < 0 && h < 0.55 && !S.fly) { S.jbufT = S.time; return; }                           // about to land: buffer the jump instead
      startFly(); return; } }
  if (S.move === 'slide') S.move = 'normal';
  const since = S.time - (S.landAt ?? -9); let hk = 1;
  if (S.fatigue && since < MV.fatMax) hk = MV.fatFrac + (1 - MV.fatFrac) * THREE.MathUtils.clamp((since - MV.fatMin) / (MV.fatMax - MV.fatMin), 0, 1);
  if (S.fatigue && since < 1) { const sp = hsp(), ns = Math.max(Math.min(sp, MV.sprint), sp - MV.hopLoss); if (sp > 0.1) S.vel.multiplyScalar(ns / sp); }
  S.airborne = true; S.jumped = true; S.vy = MV.jumpV * Math.sqrt(hk); S.airT = 0; S.jumpT = S.time; S.crouch = false; S.land = 0; FEEL.jump(0.6 + 0.4 * hk); sfxMove('jump', 0.7 + 0.3 * hk); }
function wallBounce() {                        // Apex wall bounce: jump out of a climb -> kicked off the wall, keeps whatever runs along it
  const n = S.wallN, wd = moveDir(), al = wd ? wd.addScaledVector(n, -wd.dot(n)) : new THREE.Vector3(); S.wallN = null; S.climbing = false; S.climbUsed = true;
  S.vel.set(n.x * MV.wbOut + al.x * 2.5, 0, n.z * MV.wbOut + al.z * 2.5); S.vy = MV.wbUp; S.airT = 0; S.jumped = true; S.jumpT = S.time;
  FEEL.bounce(Math.sign(-n.x * Math.cos(S.yaw) + n.z * Math.sin(S.yaw)) || 1); sfxMove('jump', 1.1, 0.95); sfxMove('land', 0.5, 1.2); FFX.kick(man.position, n); }
// keyboard first; a controller gives the nearest of the eight leg directions (0, 1), the exact travel direction (2, 3) and how far the stick is pushed (4)
function moveAxes() { const f = (keys.KeyW ? 1 : 0) - (keys.KeyS ? 1 : 0), r = (keys.KeyD ? 1 : 0) - (keys.KeyA ? 1 : 0); return f || r || !PAD || !PAD.mag ? [f, r, f, r, 1] : [PAD.f, PAD.r, PAD.vy, PAD.vx, PAD.mag]; }
function lurch() {                             // fresh direction press within 0.4 s of a jump: bends the momentum toward it (full strength 0.2 s, then fades)
  const t = S.time - (S.jumpT ?? -9), sp = hsp(); if (!S.airborne || S.fly || S.wr || S.climbing || S.mantle || t > MV.lurEnd || sp < 1 || sp > 30) return; const d = moveDir(); if (!d) return;
  const k = MV.lurK * Math.min(1, (MV.lurEnd - t) / (MV.lurEnd - MV.lurFull)), x = S.vel.x / sp + d.x * k, z = S.vel.z / sp + d.z * k, l = Math.hypot(x, z); if (l < 0.05) return;
  const turn = 1 - (x * S.vel.x + z * S.vel.z) / (l * sp), ns = sp * (1 - MV.lurLoss * k - 0.25 * Math.max(0, turn - 0.6)); S.vel.x = x / l * ns; S.vel.z = z / l * ns;
  FEEL.lurch((-d.x * Math.cos(S.yaw) + d.z * Math.sin(S.yaw)) * k); sfxMove('cloth', 0.35 * k, 1.15); }
function superglide() {                        // Apex superglide: jump off the top of a mantle -> fast, low hop in the mantle direction
  const M = S.mantle; if (!M) return; man.position.copy(M.b); S.mantle = null; S.climbing = false;
  S.vel.set(M.d.x * MV.sgSpeed, 0, M.d.z * MV.sgSpeed); S.airborne = true; S.jumped = true; S.vy = MV.jumpV * 0.45; S.airT = 0; S.jumpT = S.time; FEEL.jump(0.8); S.crouch = false; S.land = 0; sfxMove('jump', 1.1, 1.08); sfxMove('cloth', 0.8); }
// ---- Destiny 2-style flight ----
S.fly = null; function refuel() { S.flyFuel = MV.flyFuel; S.flyGl = MV.flyGlide; S.flyUsed = false; } refuel();
function startFly() {
  if (S.fly || S.climbing || S.dead || S.airT < MV.flyDelay || S.time - (S.flyEndT ?? -9) < MV.flyCD || (S.flyFuel < 0.05 && S.flyGl < 0.15)) return;
  const g = groundAt(man.position.x, man.position.z, man.position.y); 
  const e = S.flyFuel / MV.flyFuel, first = !S.flyUsed; S.flyUsed = true;
  if (S.vy < 0) S.vy *= MV.flyCatch;                                                            // catches a fall instead of ignoring it
  const wd = moveDir(), fw = new THREE.Vector3(Math.sin(S.yaw), 0, Math.cos(S.yaw)), d = wd || fw;
  S.fly = { t: 0, thrust: 0, out: e < 0.05, held: true, glide: 0, bt: e < 0.05 ? 0 : MV.flyBurstT, up: Math.max(0, MV.flyBurstV * Math.sqrt(e) - S.vy), dx: d.x, dz: d.z, h: first ? MV.flyBurstH : MV.flyBurstH * 0.3 * e };
  const k = first ? 1 : 0.35 + 0.4 * e;
  sfxMove('fly_ign', 0.85 * k); sfxMove('fly_push', 0.6 * k, 1.15); if (first) sfxMove('fly_pass', 0.35, 1.05); if (e >= 0.05) FFX.burst(man.position, g, k); FEEL.ignite(k); S.flyKick = k; S.land = 0; }
// the meter is lift fuel first, then float; a dash takes half a bar from what is showing and the rest from the next one
function burnJet(c) { const a = S.flyFuel / MV.flyFuel, b = S.flyGl / MV.flyGlide; if (a + b < c + 0.04) return false; const u = Math.min(a, c); S.flyFuel = Math.max(0, (a - u) * MV.flyFuel); S.flyGl = Math.max(0, (b - (c - u)) * MV.flyGlide); return true; }
function airDash() { const F = S.fly; if (!F || F.dash || S.dead || S.climbing || S.mantle || S.time - (S.dashAt ?? -9) < MV.dashCD) return false;
  if (!burnJet(MV.dashCost)) { S.dashNo = S.time; sfx('dry'); PAD.pulse(0, 0.4, 60); return false; }
  const d = moveDir() || new THREE.Vector3(Math.sin(S.yaw), 0, Math.cos(S.yaw)), side = -d.x * Math.cos(S.yaw) + d.z * Math.sin(S.yaw), fw = d.x * Math.sin(S.yaw) + d.z * Math.cos(S.yaw);
  F.dash = { t: 0, x: d.x, z: d.z, out: Math.max(MV.dashOut, Math.min(hsp(), MV.dashV)) }; F.bt = 0; F.out = S.flyFuel <= 0; S.dashAt = S.time; S.dashN = (S.dashN || 0) + 1;
  FFX.dash(man.position, d); S.flyKick = 0.9; FEEL.dash(side, fw); sfxMove('fly_push', 0.95, 1.4); sfxMove('fly_ign', 0.6, 1.55); sfxMove('fly_pass', 0.6, 1.35); PAD.pulse(0.8, 0.6, 220); return true; }
function dashStep(F, dt) { const D = F.dash; D.t += dt; const u = Math.min(1, Math.max(0, (D.t - MV.dashT) / MV.dashEase)), e = u * u * (3 - 2 * u), v = MV.dashV + (D.out - MV.dashV) * e;      // full speed, then eases into the glide
  S.vel.x = D.x * v; S.vel.z = D.z * v; D.v = v; S.vy = THREE.MathUtils.damp(S.vy, 0.4, 16, dt); F.thrust = 1 - 0.5 * e; if (u >= 1) F.dash = null; }
function flyStep(F, dt, wd) {
  if (F.dash) { F.t += dt; dashStep(F, dt); return; }
  F.t += dt; if (F.held && !keys.Space) { F.held = false; if (F.t > 0.28) { S.vy -= MV.grav * dt; endFly(false); return; } }   // held then released = cut; a short tap latches the flight on
  // launch impulse spread over 0.1 s, not a velocity jump
  if (F.bt > 0) { const h = Math.min(dt, F.bt), u = h / MV.flyBurstT; F.bt -= h; S.vy += F.up * u;
    const sp = hsp(), x = S.vel.x + F.dx * F.h * u, z = S.vel.z + F.dz * F.h * u, n = Math.hypot(x, z), cap = Math.max(MV.flyH + 1.4, sp), k = n > cap ? cap / n : 1; S.vel.x = x * k; S.vel.z = z * k; }
  // air control: momentum is kept (light drag), input steers it like a thruster - no instant turns, no speed above what you brought in
  if (wd.lengthSq()) { const tg = Math.max(MV.flyH, hsp() - 1.6 * dt), ex = wd.x * tg - S.vel.x, ez = wd.z * tg - S.vel.z, l = Math.hypot(ex, ez), st = Math.min(l, MV.flySteer * dt); if (l > 1e-4) { S.vel.x += ex / l * st; S.vel.z += ez / l * st; } }
  else S.vel.multiplyScalar(Math.exp(-MV.flyDrag * dt));
  const alt = man.position.y - groundAt(man.position.x, man.position.z, man.position.y), room = THREE.MathUtils.clamp((MV.flyMaxH - alt) / 2.5, 0, 1);
  if (S.flyFuel > 0) {                                                                           // lift: climb rate is front-loaded and eases off with the energy left
    S.flyFuel = Math.max(0, S.flyFuel - dt); const e = S.flyFuel / MV.flyFuel, to = (MV.flyClimbEnd + (MV.flyClimb - MV.flyClimbEnd) * e * e) * room;
    if (F.bt <= 0) S.vy = THREE.MathUtils.damp(S.vy, to, 4.5, dt); F.thrust = THREE.MathUtils.damp(F.thrust, 0.45 + 0.55 * e, 22, dt);
    if (S.flyFuel <= 0) { F.out = true; sfxMove('fly_glide', 0.5); } }
  else if (S.flyGl > 0) {                                                                        // float: crests the arc, hangs, then sinks faster as it empties
    F.out = true; S.flyGl = Math.max(0, S.flyGl - dt); const e = S.flyGl / MV.flyGlide; F.glide = MV.flyGlide - S.flyGl; F.thrust = THREE.MathUtils.damp(F.thrust, 0, 5, dt);
    S.vy = THREE.MathUtils.damp(S.vy, (MV.flyFloat1 + (MV.flyFloat0 - MV.flyFloat1) * Math.sqrt(e)) + 0.22 * Math.sin(F.glide * 2.6) * e, 2.6, dt); }
  else { sfxMove('fly_out', 0.55); FFX.flameout(footPos(0)); endFly(false); } }
function endFly(landed) { if (!S.fly) return; S.fly = null; S.flyEndT = S.time; if (!landed) { S.flySoft = MV.flySoft; FEEL.cut(); sfxMove('cloth', 0.5); } }
// ---- third-person body in the air: the hips lean with the acceleration, the legs trail the motion, one knee leads; breathes while floating
const FP_ = { w: 0, fl: 0, lf: 0, ls: 0, pf: 0, ps: 0, t: 0, u: null }, _fpq = new THREE.Quaternion(), _fax = new THREE.Vector3(), _faz = new THREE.Vector3();
const FPB = ['mixamorigHips', 'mixamorigSpine', 'mixamorigLeftUpLeg', 'mixamorigRightUpLeg', 'mixamorigLeftLeg', 'mixamorigRightLeg', 'mixamorigLeftFoot', 'mixamorigRightFoot'];
function flyUndo() { if (!FP_.u) return; for (const [b, q] of FP_.u) b.quaternion.copy(q); FP_.u = null; }
function flyPose(dt) {
  const D = THREE.MathUtils.damp, yaw = man.rotation.y, sy = Math.sin(yaw), cy = Math.cos(yaw), f = S.vel.x * sy + S.vel.z * cy, r = -S.vel.x * cy + S.vel.z * sy, F = S.fly;
  const on = S.airborne && !S.wr && !S.climbing && !S.mantle && !S.dead; FP_.w = D(FP_.w, on ? (F ? 1 : 0.45) : 0, on ? 9 : 14, dt); FP_.fl = D(FP_.fl, F ? 1 : 0, 6, dt); FP_.t += dt;
  const af = dt ? (f - FP_.pf) / dt : 0, as = dt ? (r - FP_.ps) / dt : 0; FP_.pf = f; FP_.ps = r;
  const dk = F && F.dash ? 1 : 0;
  FP_.lf = D(FP_.lf, THREE.MathUtils.clamp(f * 0.03 + THREE.MathUtils.clamp(af, -14, 14) * 0.012, -0.3 - 0.16 * dk, 0.38 + 0.24 * dk), 6 + 12 * dk, dt); FP_.ls = D(FP_.ls, THREE.MathUtils.clamp(r * 0.028 + THREE.MathUtils.clamp(as, -14, 14) * 0.012, -0.32 - 0.2 * dk, 0.32 + 0.2 * dk), 6 + 12 * dk, dt);
  if (FP_.w < 0.01) return; FP_.u = FPB.map((n) => [bones[n], bones[n].quaternion.clone()]); man.updateMatrixWorld(true);
  _fax.set(-cy, 0, sy); _faz.set(sy, 0, cy); const w = FP_.w, k = FP_.fl, R = (n, p, s) => { if (p) rotWorld(bones['mixamorig' + n], _fpq.setFromAxisAngle(_fax, p * w)); if (s) rotWorld(bones['mixamorig' + n], _fpq.setFromAxisAngle(_faz, s * w)); };
  const th = F ? F.thrust : 0, br = Math.sin(FP_.t * 2.3) * 0.05 * k, fl = k * (1 - th), lean = FP_.lf, side = FP_.ls;
  R('Hips', -lean, side); R('Spine', lean * 0.6, -side * 0.6);                                   // chest stays near the aim
  const tr = THREE.MathUtils.clamp(f * 0.03, -0.2, 0.28) * (0.4 + 0.6 * k);                      // legs drag behind the travel direction
  R('LeftUpLeg', -tr + 0.1 * k + br, side * 0.5 + 0.05 * k); R('RightUpLeg', 0.34 * fl + 0.2 * k - tr * 0.6 - br, side * 0.5 - 0.06 * k);
  R('LeftLeg', 0.3 * k * th + 0.12 * fl - 0.15 * tr - br); R('RightLeg', 0.15 * k * th - 0.42 * fl - 0.15 * tr + br * 0.6);
  R('LeftFoot', -0.35 * k); R('RightFoot', -0.28 * k); }
const _fp0 = new THREE.Vector3(), _fp1 = new THREE.Vector3();
function footPos(i) {                          // boot soles: bone positions in third person, body-relative estimate in first person (body hidden)
  const b = bones[i ? 'mixamorigRightFoot' : 'mixamorigLeftFoot'], o = i ? _fp1 : _fp0;
  if (b && !S.fp) { b.getWorldPosition(o); o.y -= 0.06; return o; }
  const s = i ? -1 : 1; return o.set(man.position.x + Math.cos(S.yaw) * 0.13 * s, man.position.y + 0.12, man.position.z - Math.sin(S.yaw) * 0.13 * s); }
async function equip(name) {
  if (GRIP[name] && !gunReady(name)) {                       // not in memory yet: keep the current gun in hand, fetch, then swap. Scrolling past a gun does not download it
    S.loadWant = name; hud(); if (S.gun) await new Promise((res) => setTimeout(res, 140)); if (S.loadWant !== name) return;
    try { await ensureGun(name); } catch (e) { if (S.loadWant === name) { S.loadWant = null; hud(); } return; } if (S.loadWant !== name) return; }
  S.loadWant = null; if (LAZY[name]) LAZY[name].use = ++lazyN;
  try { sfxCls(gunCls(name), !!GUNS[name] && sciOf(name), name); sfx('equip'); } catch (e) {}
  if (!GRIP[name] || !bones[name + '_muzzle']) { console.warn('equip: ' + name + ' not loaded'); return; }   // GLB missing / failed: never switch to a gun with no model
  if (S.busy) { S.want = name; return; }                     // remember the last pick while a draw/put-away plays
  if (name === S.gun) return; S.busy = true; S.incoming = name; S.ads = false;   // incoming: must not be unloaded while the old gun is being put away
  const from = slotOf[name] || freeSlot(name);
  if (S.gun) {                                               // put the old gun away into a free slot (released at the clip's holster frame)
    const old = S.gun, to = freeSlot(old, from); S.curSlot = to; S.drawing = false;
    const u = playMove(old, 'unequip', 0.1); sfx('cloth'); await finished(u); holsterTo(old, to); }
  if (occ[from] && occ[from] !== name) delete slotOf[occ[from]];   // both slots full: the gun there makes way (never two guns in one slot)
  delete slotOf[name]; occ[from] = name;                     // stays in its holster until the hand closes on it
  S.gun = name; S.curSlot = from; S.drawing = true; hW = 0; sfx('cloth');
  const e = playMove(name, 'equip', 0.08); setTimeout(() => sfx('click'), 380);
  await finished(e); if (occ[from] === name) occ[from] = null;
  S.busy = false; S.incoming = null; S.drawing = false; toBase(0.15); hud(); trimGuns(); preloadNear();
  if (S.want && S.want !== S.gun) { const w = S.want; S.want = null; equip(w); } else S.want = null;
}
const waitT = (d) => new Promise((res) => S.timers.push([S.time + d, res]));        // game-time wait (pauses with the game)
const HTS = 1.15;   // HARROW reload clip speed (mag out ~0.52 s, mag in ~1.3 s)
function fill(g, n) { const a = S.ammo[g]; if (!brOn()) { S.ammo[g] = n; return; } const k = Math.max(0, Math.min(n - a, BR.reserve(g))); S.ammo[g] = a + k; BR.spend(g, k); }      // battle royale: rounds come out of what you carry
let PMAX = 0.6; const lack = (g, n) => (brOn() ? Math.min(n, BR.reserve(g)) : n);
async function reload() {
  const g = S.gun, cfg = GUNS[g]; if (S.busy || !g || S.act) return; if (brOn() && (BR.reserve(g) <= 0 || BR.air())) return;
  const rst = reloadSpec(g, gunCls(g), true, cfg, (p) => meshIn(bones[g + '_' + p])).st;   // same style the first-person hands play (one source of truth)
  const tube = g === 'shotgun' || g === 'revolver' || g === 'srk' || !!cfg.rk || rst === 'shells', full = cfg.mag + (tube || FLAME[g] ? 0 : 1); if (S.ammo[g] >= full) return;
  S.busy = true; S.ads = false; const empty = S.ammo[g] === 0;
  // timings come from the first-person choreography (fp.js reloadSpec / RL_SHELL / RL_HC, measured off the user's D2 reference video),
  // so the third-person clip, the ammo refill and every sound land on the same beats as the hands
  const t0 = S.time, rid = S.rid = (S.rid || 0) + 1, at = (t) => waitT(Math.max(0, t0 + S.frz + t - S.time)); S.frz = 0;
  if (g === 'shotgun' || cfg.rk === 'shells' || rst === 'shells') {                                     // shell by shell into the tube, fire to stop early, rack at the end
    const { T0, per, tail } = RL_SHELL;
    S.reloadKind = g; S.reloadT = S.time; S.reloadEmpty = empty; S.reloadN = lack(g, cfg.mag - S.ammo[g]); S.reloadDur = T0 + S.reloadN * per + tail; sfx('cloth');
    for (let i = 0; i < S.reloadN; i++) { await at(T0 + (i + 0.62) * per); fill(g, S.ammo[g] + 1); sfx(cfg.rk ? 'shell' : 'click'); hud();
      if (S.trigger && i < S.reloadN - 1) { S.reloadN = i + 1; S.reloadDur = T0 + S.reloadN * per + tail; break; } }
    await at(T0 + S.reloadN * per + 0.3); sfx(cfg.rk ? 'pump' : 'rack'); await at(S.reloadDur);
  } else if (rst === 'slots') {                             // CANT STOP WINNING: flick the three reels one by one, verdict gesture
    const { D, spin, ges } = RL_SLOT, from = (S.slotIdx ||= [0, 0, 0]).slice(), to = from.map(() => Math.floor(Math.random() * 8));
    const sym = to.map((n, i) => CSW_STRIP[i][n]), best = Math.max(...sym.map((a) => sym.filter((b) => b === a).length));
    const forced = window.__slotForce;                                  // QA hook: true = win, false = lose
    if (forced !== undefined && (best >= 2) !== forced) { to[2] = forced ? CSW_STRIP[2].indexOf(sym[0]) : CSW_STRIP[2].findIndex((s2) => s2 !== sym[0] && s2 !== sym[1]); sym[2] = CSW_STRIP[2][to[2]]; }
    const good = Math.max(...sym.map((a) => sym.filter((b) => b === a).length)) >= 2;
    S.reloadKind = g; S.reloadT = S.time; S.reloadEmpty = empty; S.reloadDur = D;
    S.slot = window.__slot = { t0: S.time, from, to, sym, good, turns: [3, 4, 5] }; sfx('cloth');
    for (let i = 0; i < 3; i++) { await at(spin[i][0] - 0.02); sfx('flick'); await at(spin[i][1]); sfx('stop'); S.slotIdx[i] = to[i]; }
    fill(g, cfg.mag); hud(); await at(ges[0]); sfx(good ? 'win' : 'lose'); await at(D);
  } else if (cfg.rk === 'drum') {                           // drum: thumb the release, feed grenades through the gate one by one (indexing each), snap shut
    S.reloadKind = g; S.reloadT = S.time; S.reloadEmpty = empty; S.reloadN = lack(g, cfg.mag - S.ammo[g]); S.reloadDur = 0.45 + S.reloadN * 0.4 + 0.5;
    sfx('click'); await waitT(0.45);
    for (let i = 0; i < S.reloadN; i++) { await waitT(0.4); fill(g, S.ammo[g] + 1); S.idx[g] = (S.idx[g] || 0) + 1; sfx('ratchet'); hud(); }
    sfx('rack'); await waitT(0.5);
  } else if (cfg.rk === 'cells') {                          // energy cylinder: latch, eject the spent cells upright, fresh cells from below, close pointing left
    S.reloadKind = g; S.reloadT = S.time; S.reloadEmpty = empty; S.reloadDur = RL_HC; const spent = cfg.mag - S.ammo[g]; sfx('cloth');
    await at(0.1); sfx('click'); await at(0.28); sfx('servo'); for (let i = 0; i < Math.min(spent, 6); i++) casing(g);
    await at(0.95); for (let i = 0; i < 3; i++) setTimeout(() => sfx('cell'), i * 110); fill(g, cfg.mag); hud(); await at(1.45); sfx('rack'); await at(RL_HC);
  } else if (g === 'revolver' || cfg.rk === 'swing') {                             // swing the cylinder out, eject upright, speedloader from below, flick it shut
    S.reloadKind = g; S.reloadT = S.time; S.reloadEmpty = empty; S.reloadDur = RL_HC; const spent = cfg.mag - S.ammo[g]; sfx('cloth');
    await at(0.1); sfx('click'); await at(0.28); sfx('drop'); for (let i = 0; i < Math.min(spent, 6); i++) casing(g);
    await at(0.95); sfx('magin'); fill(g, cfg.mag); hud(); await at(1.45); sfx('rack'); await at(RL_HC);
  } else {
    const sp = reloadSpec(g, gunCls(g), empty, cfg, (p) => meshIn(bones[g + '_' + p])), cl = clips['mx_' + K(g) + '_reload'];
    const D = g === 'slj' ? 2.7 : g === 'harrow' || !(sp.D > 0) ? cl.duration / (g === 'harrow' ? HTS : 1) : sp.D, a = playUpper('mx_' + K(g) + '_reload', 0.12, true, true); a.timeScale = cl.duration / D;
    S.reloadKind = g; S.reloadT = S.time; S.reloadEmpty = empty; S.reloadDur = D;
    for (const [t, k] of sp.ev) at(t * D / (sp.D || D)).then(() => { if (S.rid === rid && S.reloadKind === g) sfx(k); });
    if (g === 'slj') for (const [t, k] of [[1.98, 'rack'], [2.36, 'magin']]) at(t * D / 2.7).then(() => { if (S.rid === rid && S.reloadKind === g) sfx(k); });   // bolt back, bolt locked
    await finished(a); fill(g, cfg.mag + (empty || FLAME[g] || g === 'srk' || gunCls(g) === 'hcannon' || gunCls(g) === 'launcher' || cfg.burst ? 0 : 1)); hud();   // revolvers / burst cell guns have no chamber round
    if (g === 'sniper') { toBase(0.15); S.shotAt = S.time - 0.3; await waitT(0.95); }   // work the bolt to chamber
    else if ((g === 'rifle' || g === 'harrow' || g === 'reissue') && empty) { S.shotAt = S.time; S.kicks.length = 0; }   // bolt release (third-person bolt cycle)
    else if (g === 'peb') { sfx('vent'); S.shotAt = S.time - 0.15; }
    else if (g === 'amr') S.shotAt = S.time - 0.5;
  }
  S.reloadKind = null; S.busy = false; window.__mrl = null; toBase(0.12); hud();
}
// ---- Mixamo full-body moves (hit react, death): layered over everything, then fade back
S.crouch = false; S.dead = false;
async function playFull(name, { fade = 0.15, hold = false, force = false } = {}) {
  if ((S.busy && !force) || !clips[name]) return; S.busy = true; S.ads = false; toBase(fade);
  if (S.fullAct && W.get(S.fullAct)) W.get(S.fullAct).t = 0;
  const a = mixer.clipAction(clips[name]); a.reset(); a.setLoop(THREE.LoopOnce, 1); a.clampWhenFinished = true; a.timeScale = 1; a.play();
  W.set(a, Object.assign(W.get(a) || { w: 0 }, { g: 'full', t: 1, rate: 3 / fade })); S.fullAct = a;
  await finished(a);
  if (S.fullAct !== a) return;                   // overridden (e.g. killed mid-hit)
  if (hold) return;                              // death: stay down until the player gets up
  endFull(a, 0.25);
}
function endFull(a, fade) { const e = W.get(a); if (e) Object.assign(e, { t: 0, rate: 3 / fade }); S.fullAct = null; S.busy = false; }
function die() { if (S.dead) { S.dead = false; S.busy = false; if (S.fullAct) endFull(S.fullAct, 0.4); return; } S.dead = true; sfx('drop'); playFull('mx_rifle_death', { fade: 0.1, hold: true, force: true }); }
const RATE = { reissue: 0.16, defender: 0.8, trusted: 0.75, peb: 0.9, response: 0.42, hvr: 0.6, vpr: 0.075, amr: 1.6, rifle: 0.095, shotgun: 0.85, sniper: 1.3, charge: 1.1, pistol: 0.17, revolver: 0.5 };
// recoil per gun: [push back m, chest kick rad, wrist flip rad, roll rad, settle time s] - a critically damped kick, summed over shots
const REC = { fbe: [0.004, 0.006, 0.006, 0.003, 0.05], reissue: [0.03, 0.05, 0.07, 0.02, 0.045], defender: [0.07, 0.12, 0.14, 0.04, 0.07], trusted: [0.055, 0.1, 0.09, 0.02, 0.09],
  peb: [0.035, 0.1, 0.05, 0.03, 0.08], response: [0.045, 0.05, 0.55, 0.06, 0.075], hvr: [0.06, 0.07, 0.7, 0.08, 0.09], vpr: [0.016, 0.022, 0.04, 0.012, 0.028], amr: [0.08, 0.14, 0.12, 0.02, 0.1], rifle: [0.018, 0.025, 0.045, 0.012, 0.03], shotgun: [0.065, 0.11, 0.13, 0.035, 0.065], sniper: [0.05, 0.09, 0.08, 0, 0.075],
  charge: [0.04, 0.14, 0.06, 0.05, 0.09], pistol: [0.02, 0.012, 0.24, 0.025, 0.035], revolver: [0.045, 0.05, 0.62, 0.07, 0.075] };
for (const g of ORDER) { if (GUNS[g].rate) RATE[g] = GUNS[g].rate >= 2 ? 1 / GUNS[g].rate : GUNS[g].rate;   /* rate >= 2 = shots per second (legendary table), else seconds between shots */ if (!REC[g]) REC[g] = g === 'cqc' ? REC.shotgun : REC[GUNS[g].base === 'pistol' ? 'pistol' : GUNS[g].pistolClass ? 'revolver' : GUNS[g].base] || REC.rifle; }
// ---- Apex-style gunplay. Every bullet is a projectile (muzzle speed + gravity drop, hit lands after its flight time);
// each class has a spray pattern that moves the real aim (climb + S-curve sideways, resets after a pause), hip fire is a cone that
// blooms with speed / air / sustained fire, ADS is near pin-point, shotguns fire a fixed pellet pattern that tightens in ADS.
// [muzzle speed hu/s, gravity scale, hip cone deg, ADS cone deg, climb deg/shot, side sway deg, sway period shots, pattern reset s]
const BAL = { ar: [28000, 1, 2.2, 0.12, 0.32, 0.18, 9, 0.3], pulse: [31500, 1, 2.0, 0.1, 0.3, 0.12, 8, 0.3], carbine: [27000, 1, 2.0, 0.1, 0.38, 0.15, 10, 0.3],
  battle: [30000, 1, 2.6, 0.12, 0.55, 0.2, 8, 0.35], smg: [18000, 1, 1.6, 0.25, 0.24, 0.3, 7, 0.25], lmg: [26000, 1, 3.0, 0.2, 0.28, 0.25, 12, 0.35],
  marksman: [33000, 1, 3.5, 0, 1.1, 0.15, 4, 0.4], sniper: [36000, 1, 6, 0, 3.0, 0.3, 2, 0.6], pump: [17000, 1, 0, 0, 2.2, 0.4, 2, 0.5],
  hcannon: [21000, 1, 1.8, 0.08, 2.4, 0.5, 3, 0.45], sidearm: [19000, 1, 1.6, 0.08, 0.9, 0.3, 4, 0.35], launcher: [3000, 1, 1.5, 0.3, 2.5, 0.3, 2, 0.6], fusion: [24000, 1, 2.0, 0.2, 1.2, 0.3, 3, 0.4] };
window.__BAL = BAL;
const adsAmt = () => (S.fp && window.__fp && window.__fp.state ? window.__fp.state.ads : (S.ads ? 1 : 0));
function coneDeg(g) { const B = BAL[gunCls(g)] || BAL.ar, sp = hsp(), m = Math.min(1.5, sp / MV.sprint);
  const hip = B[2] * (1 + m * 0.7 + (S.airborne ? 0.9 : 0) - (S.crouch ? 0.2 : 0)) * (1 + (S.bloom || 0) * 0.5);
  const ad = B[3] * (1 + (S.airborne ? 2 : 0) + m); return hip + (ad - hip) * adsAmt(); }
function dirAt(f, deg, th) { if (deg <= 0) return f.clone(); const a = THREE.MathUtils.degToRad(deg), u = new THREE.Vector3().crossVectors(f, Y_UP).normalize(), w = new THREE.Vector3().crossVectors(u, f);
  return f.clone().multiplyScalar(Math.cos(a)).addScaledVector(u, Math.sin(a) * Math.cos(th)).addScaledVector(w, Math.sin(a) * Math.sin(th)).normalize(); }
const _bR = new THREE.Raycaster(), _bD = new THREE.Vector3();
function segHit(p, n) { _bD.subVectors(n, p); const L = _bD.length(); if (L < 1e-5) return null; _bR.set(p, _bD.normalize()); _bR.far = L; const hit = _bR.intersectObjects(targets, false)[0];   // one flight step against the world
  if (hit) return { point: hit.point.clone(), h: hit }; if (n.y <= 0 && p.y > 0 && !(CITY && CITY.H)) return { point: p.clone().lerp(n, p.y / (p.y - n.y)), h: null, ground: true }; return null; }
function flight(o, d, spd, gs) {             // integrate the bullet (1/120 s steps, swept ray per step) to its first hit
  const p = o.clone(), v = d.clone().multiplyScalar(spd), h = 1 / 120, G = 750 * HU * gs;
  for (let t = 0; t < 2; t += h) { const n = p.clone().addScaledVector(v, h); n.y -= 0.5 * G * h * h; v.y -= G * h;
    _bD.subVectors(n, p); const L = _bD.length(); _bR.set(p, _bD.normalize()); _bR.far = L; const hit = _bR.intersectObjects(targets, false)[0];
    if (hit) return { point: hit.point.clone(), t: t + h * hit.distance / L, h: hit };
    if (n.y <= 0 && p.y > 0 && !(CITY && CITY.H)) { const k = p.y / (p.y - n.y); return { point: p.clone().lerp(n, k), t: t + h * k, h: null, ground: true }; }
    p.copy(n); }
  return { point: p, t: 2, h: null }; }
function kickAim(g) {                        // spray pattern: moves where you are actually aiming (pull down to control it)
  const B = BAL[gunCls(g)] || BAL.ar; if (S.time - (S.sprayT ?? -9) > B[7] + (RATE[g] || 0.1)) S.sprayN = 0; S.sprayT = S.time; const n = S.sprayN++;
  const up = B[4] * (n < 4 ? 1.25 : 0.85) * (0.92 + Math.random() * 0.16), side = B[5] * Math.sin(n / B[6] * Math.PI * 2 + 0.6) * (n < 2 ? 0.3 : 1) + B[5] * 0.2 * (Math.random() * 2 - 1);
  S.pitch = THREE.MathUtils.clamp(S.pitch + up * Math.PI / 180, -PMAX, PMAX); S.yaw -= side * Math.PI / 180;
  S.bloom = Math.min(1, (S.bloom || 0) + 0.15); S.bloomT = S.time; }
// Damage model (PvPvE extraction tuning): players 100 HP + 100 shield = 200 effective.
// [body dmg, head mult, falloff start m, falloff end m, min fraction]; pump = per pellet (9), launcher = direct hit (+splash).
const DMG = { smg: [16, 1.5, 12, 30, 0.6], ar: [24, 1.6, 25, 55, 0.7], pulse: [21, 1.6, 25, 55, 0.7], carbine: [26, 1.6, 22, 50, 0.7],
  battle: [42, 1.7, 35, 70, 0.75], lmg: [25, 1.5, 30, 60, 0.7], marksman: [62, 1.8, 50, 100, 0.8], sniper: [110, 2.0, 80, 200, 0.85],
  pump: [15, 1.25, 8, 20, 0.3], hcannon: [58, 1.75, 20, 45, 0.6], sidearm: [22, 1.6, 15, 35, 0.6], launcher: [120, 1.0, 999, 999, 1], fusion: [16, 1.3, 15, 35, 0.6] };
for (const g of 'ae9 tkd ddn ped bal hmb wkb cyc hgl jir mna spz vgd kgc lsk bct cpk hlj smr smw sdr sgn obr tmu nhk cif csw gbl bmx vk3 sam rfd rew rat phm pdw pkp kgp gti gdn dgm art sgf hol pkh lhu icn'.split(' ')) if (GUNS[g]) GUNS[g].wrap = 1;   // two-handed handgun hold
{ const DROP = { tkd: -28, ddn: -28, ped: -27, bal: -20, hmb: -22, wkb: -18, hgl: -14, jir: -28, spz: -6, vgd: -28, kgc: -3, lsk: -13, bct: -11, cpk: -28, hlj: -24, smr: -28, smw: -28, sdr: -26, sgn: -27, obr: -27, nhk: -9, cif: -28, csw: -7, gbl: -7, bmx: -14, vk3: -12, rfd: -8, rat: -18, phm: -25, pdw: -4, kgp: -3, gdn: -24, dgm: -28, hol: -28, pkh: -14 };   // mm the wrapped hand sits lower so the thumb clears that gun's trigger guard (measured: qa_keep/handqa.js __guard)
  for (const g in DROP) if (GUNS[g]) GUNS[g].wo = [0, 0, DROP[g] / 1000];
  for (const g of ['bal', 'hmb', 'vgd', 'jir', 'dgm', 'hol', 'icn', 'spz', 'wkb', 'hgl', 'smw', 'lhu']) if (GUNS[g]) GUNS[g].wo = [0.018, 0, -0.012]; }   // guard too deep to go under: thumb lies along its outside
if (GUNS.hlj) GUNS.hlj.ltf = [-0.0130, 0.2701, -0.0491];   // Hallelujah v2: support hand on the bone grip
if (GUNS.sdr) GUNS.sdr.ltf = [-0.0160, 0.2701, -0.0491];
if (GUNS.sgn) GUNS.sgn.ltf = [-0.0130, 0.2701, -0.0491];   // Sungun: support hand moved inward onto the carbon grip
if (GUNS.rgl) GUNS.rgl.rk = 'shells';   // RO9UEL1KE: double-barrel shotgun - shells loaded by hand
const TIER = { sgn: 'mythic', spd: 'mythic', sdr: 'mythic', smw: 'mythic', sep: 'mythic', smr: 'mythic', rhg: 'mythic', rmp: 'mythic', pbl: 'mythic', plt: 'mythic', msd: 'mythic', mgd: 'mythic', mdw: 'mythic', mgc: 'mythic', lsw: 'mythic', lnh: 'mythic', ltl: 'mythic', kgk: 'mythic', jjr: 'mythic', hlj: 'mythic', gsx: 'mythic', gry: 'mythic', fac: 'mythic', fwk: 'mythic', fex: 'mythic', elk: 'mythic', eac: 'mythic', xrr: 'mythic', dyb: 'mythic', djd: 'mythic', dch: 'mythic', ddg: 'mythic', dmf: 'mythic', cpk: 'mythic', bdx: 'mythic', bct: 'mythic', asg: 'mythic', aac: 'mythic', fbe: 'mythic', rgl: 'mythic', old: 'mythic', twl: 'mythic', pbx: 'mythic', ppc: 'mythic', lsk: 'mythic', fsk: 'mythic', obr: 'mythic', tmu: 'mythic', mbz: 'mythic', vld: 'mythic', nhk: 'mythic', slj: 'mythic', kgc: 'mythic', hhr: 'mythic', ems: 'mythic', dlt: 'mythic', bhn: 'mythic', cif: 'mythic', csw: 'mythic', ckm: 'mythic', mlw: 'mythic', gbl: 'mythic', cqc: 'mythic', bjx: 'mythic', bnm: 'mythic', bmx: 'mythic', bzg: 'mythic', abc: 'mythic', bok: 'mythic', srk: 'mythic', defender: 'common', response: 'common', hvr: 'common', vpr: 'common', amr: 'common', cba: 'common', ae9: 'common', utr: 'common', hxr: 'common', cmp: 'common', bps: 'common', c6: 'common', cga: 'common', cgs: 'common', odr: 'common', src: 'common', omn: 'common', cgu: 'common', cdb: 'common', fam: 'common', lch: 'common', b11: 'uncommon', ol2: 'uncommon', grd: 'uncommon', clm: 'uncommon', lmu: 'uncommon', hts: 'uncommon', hpp: 'uncommon', tkd: 'uncommon', six: 'uncommon', aru: 'uncommon', c45: 'uncommon', dby: 'uncommon', dnd: 'uncommon', ddn: 'uncommon', bfb: 'uncommon', dgs: 'uncommon', dio: 'uncommon', fen: 'uncommon', gig: 'uncommon', hak: 'uncommon', irb: 'uncommon', ked: 'uncommon', mag: 'uncommon', nby: 'uncommon', ots: 'uncommon', ped: 'uncommon', ryu: 'uncommon', smx: 'uncommon', bal: 'uncommon', hmb: 'uncommon', tim: 'uncommon', trw: 'uncommon', ttt: 'uncommon', wmc: 'uncommon', wkb: 'uncommon', wkl: 'uncommon', wdc: 'uncommon', ykz: 'uncommon', dsh: 'uncommon', ran: 'uncommon', anr: 'rare', atm: 'rare', bby: 'rare', bdg: 'rare', cob: 'rare', cyc: 'rare', dog: 'rare', dom: 'rare', fal: 'rare', fng: 'rare', hgl: 'rare', hns: 'rare', hyl: 'rare', jir: 'rare', kbl: 'rare', lot: 'rare', ltm: 'rare', lzb: 'rare', mam: 'rare', mna: 'rare', mse: 'rare', ops: 'rare', pat: 'rare', pnk: 'rare', rbz: 'rare', rwb: 'rare', shi: 'rare', spz: 'rare', thc: 'rare', tmk: 'rare', vgd: 'rare', vsp: 'rare', wdm: 'rare', wke: 'rare', wnf: 'legendary', vk3: 'legendary', upc: 'legendary', ttr: 'legendary', tok: 'legendary', tgm: 'legendary', sam: 'legendary', skm: 'legendary', sho: 'legendary', rfd: 'legendary', rk3: 'legendary', rew: 'legendary', rat: 'legendary', rsh: 'legendary', pru: 'legendary', phm: 'legendary', prd: 'legendary', pdw: 'legendary', ptb: 'legendary', ptl: 'legendary', pkp: 'legendary', otb: 'legendary', nmg: 'legendary', nob: 'legendary', mmv: 'legendary', mtd: 'legendary', mgj: 'legendary', mgm: 'legendary', lkc: 'legendary', lbt: 'legendary', kgp: 'legendary', jsm: 'legendary', jkg: 'legendary', imc: 'legendary', hgg: 'legendary', gti: 'legendary', gdn: 'legendary', fou: 'legendary', ftl: 'legendary', fcb: 'legendary', dkh: 'legendary', ddo: 'legendary', dgm: 'legendary', cnb: 'legendary', brb: 'legendary', bdl: 'legendary', bkc: 'legendary', bab: 'legendary', bcb: 'legendary', ana: 'legendary', asr: 'legendary', art: 'legendary', vov: 'legendary', sgf: 'legendary', snp: 'legendary', sht: 'legendary', stn: 'legendary', abd: 'legendary', azz: 'legendary', bel: 'legendary', bls: 'legendary', hol: 'legendary', ezm: 'legendary', crs: 'legendary', cel: 'legendary', asm: 'legendary', hpt: 'legendary', pain: 'legendary', ofb: 'legendary', mxs: 'legendary', lcf: 'legendary', r3v: 'legendary', pcm: 'legendary', pkh: 'legendary', lhu: 'legendary', lbs: 'legendary', knm: 'legendary', krk: 'legendary', irbk: 'legendary', icn: 'legendary', reissue: 'common', trusted: 'common', peb: 'common', sniper: 'common', shotgun: 'uncommon', rifle: 'common', charge: 'common', pistol: 'common', revolver: 'common', harrow: 'common' }, TIERM = { common: 1, uncommon: 1.03, rare: 1.06, legendary: 1.09, mythic: 1.12 };   // TIER[g] = 'mythic' etc.
window.__DMG = DMG; window.__TIER = TIER; window.__dmgAt = dmgAt;
function dmgAt(g, dist, crit) { const D = DMG[gunCls(g)] || DMG.ar, t = Math.min(1, Math.max(0, (dist - D[2]) / Math.max(1, D[3] - D[2])));
  return Math.round(D[0] * (TIERM[TIER[g]] || 1) * (1 - t * (1 - D[4])) * (crit ? D[1] : 1)); }
const BRK = 0.8;                                           // battle royale: a little less damage per hit, so fights last
function dmgPop(n, crit) { const e = document.createElement('div'); e.textContent = n; e.style.cssText = 'position:fixed;left:calc(50% + ' + (14 + Math.random() * 20) + 'px);top:calc(50% - ' + (20 + Math.random() * 14) + 'px);font:bold 15px monospace;color:' + (crit ? '#ffd040' : '#fff') + ';text-shadow:0 0 3px #000;pointer-events:none;transition:all .6s;z-index:9';
  document.body.appendChild(e); requestAnimationFrame(() => { e.style.transform = 'translateY(-18px)'; e.style.opacity = '0'; }); setTimeout(() => e.remove(), 700); }
function impact(g, R) { const cfg = GUNS[g];
  if (R.h) { const wld = R.h.object.userData.world, crit = R.h.point.y > R.h.object.position.y + 0.22, ff = R.h.object.userData.f, d = Math.round(dmgAt(g, R.h.distance != null ? R.h.point.distanceTo(camera.position) : 20, crit) * (ff ? BRK : 1)); if (ff && ff.dead) return; if (!wld) { S.lastDmg = d; S.dmgLog = (S.dmgLog || []).concat([[g, d, crit]]).slice(-50); dmgPop(d, crit); S.hitT = S.time; S.hitCrit = crit; R.h.object.userData.hit = 1; }
    if (ff) { const n = R.h.face.normal; sfxTick(crit); BR.hurt(ff, d, BR.me, g, crit); const D = R.point.distanceTo(camera.position); sfxHit('metal', D, panOf(R.point), 0.8); HITFX(R.point, n, 'metal', { k: 0.8, dist: D, energy: isEnergy(g), col: isEnergy(g) ? shotCol(g) || 0 : 0, pel: gunCls(g) === 'pump', q: 0.7 }); return; }
    const nrm = R.h.face ? R.h.face.normal.clone().transformDirection(R.h.object.matrixWorld) : new THREE.Vector3(0, 1, 0), myth = TIER[g] === 'mythic', col = cfg.fcol || cfg.gcol || (cfg.purple ? 0xc080ff : 0);
    if (!wld && R.h.object.userData.surface === 'wood') sfxTick(crit);
    landHit(g, R.point, nrm, R.h.object.userData.surface || 'metal', { obj: R.h.object, myth, col }); }
  else if (R.ground) landHit(g, R.point, new THREE.Vector3(0, 1, 0), 'concrete', { myth: TIER[g] === 'mythic' });
  else sfxWorld('whiz', 4, 0.9 + Math.random() * 0.3); }   // miss: the round cracks away downrange
// where a round lands: surface sound from that spot + flash, sparks, dust, chips and a bullet hole. Explosives bring their own blast.
const HITK = { smg: 0.85, sidearm: 0.9, pump: 0.72, sniper: 1.5, marksman: 1.3, hcannon: 1.35, battle: 1.2, lmg: 1.1, fusion: 0.9 };
function landHit(g, p, n, surf, o = {}) {
  const cl = gunCls(g), ex = GL_IDS.includes(g) || MICRO.includes(g) || cl === 'launcher' || MAGMA[g] || VOID[g] || SOLAR[g] || FLAME[g] || g === 'trusted', d = p.distanceTo(camera.position), k = HITK[cl] || 1, en = isEnergy(g);
  if (!ex) sfxHit(surf, d, panOf(p), k);
  if (!ex) HITFX(p, n, surf, { k, dist: d, energy: en, col: en ? (shotCol(g) || o.col) : 0, pel: cl === 'pump', q: (cl === 'pump' ? 0.6 : 1) * (o.myth ? 1.25 : 1) });
  GFX.impact(scene, p.clone(), n, surf, { obj: o.obj, k: cl === 'pump' ? 0.8 : k, dust: 0, sparks: 0, chips: cl === 'pump' ? 3 : 6 }); }
S.idx = {}; S.reachW = 0; S.time = 0; S.timers = []; S.shotAt = -99; S.reloadT = -99; S.kicks = []; S.cyl = 0; S.relM = new THREE.Matrix4(); S.freeW = 0; S.rhW = 0; S.lhW = 0; S.pumpY = 0; S.cfix = 0; S.tilt = 0; S.roll = 0;
// degrees between the third-person barrel and the line from its tip to the crosshair point (about 30 m out)
const _bo1 = new THREE.Vector3(), _bo2 = new THREE.Vector3(), _boq = new THREE.Quaternion();
function barrelOff(g) { const rt = bones[g + '_root']; if (!rt) return 0; _bo1.set(0, -1, 0).applyQuaternion(rt.getWorldQuaternion(_boq));
  camera.getWorldDirection(_bo2).multiplyScalar(30).add(camera.getWorldPosition(v2)).sub(muzzle(g, v1)); return _bo1.angleTo(_bo2) * 57.2958; }
window.__barrelOff = barrelOff;
async function fire() { if (S.act || (brOn() && BR.gunHidden())) return;
  const g = S.gun, cfg = GUNS[g], now = performance.now() / 1000;
  if (!g || S.busy || S.raising || menuOn() || (brOn() && (BR.air() || S.dead || BR.phase === 'over'))) return;
  if (S.sprint) { S.noSprint = now + 0.9; S.sprint = false; }                 // shooting while sprinting drops to a jog
  if (now - S.lastShot < RATE[g]) return;
  if (!cfg.auto) S.trigger = false;
  if (S.ammo[g] <= 0) { sfx('dry'); S.trigger = false; return reload(); }
  S.lastShot = now;
  if (!S.fp && barrelOff(g) > 8) {                           // third person, gun still held low: bring it up first (a few frames) so the round leaves the barrel toward the crosshair, not sideways
    S.raising = true; const t0 = S.time; while (S.time - t0 < 0.28 && barrelOff(g) > 8) await waitT(0.001); S.raising = false;
    if (S.gun !== g || S.busy) return; S.lastShot = performance.now() / 1000; }
  if (cfg.fireAt) {                                          // charge rifle: brace while it spools up, then a heavy shove
    S.busy = true; S.charging = true; S.chargeT = S.time; sfx(cfg.up || 'charge_up'); await waitT(cfg.fireAt / FPS); S.charging = false; S.busy = false; S.lastShot = performance.now() / 1000; if (S.gun !== g) return; }
  S.shotAt = S.time; S.shotN = (S.shotN || 0) + 1; music.shot(); S.kicks.push(S.time); if (g === 'revolver') S.cyl++; S.idx[g] = (S.idx[g] || 0) + 1;
  shot(g); if (!FLAME[g]) kickAim(g);
  if (cfg.burst) { S.lastShot = 1e9; for (let k = 1; k < cfg.burst[0]; k++) {   // burst: the rest of the volley follows on its own
      await waitT(cfg.burst[1]); if (S.gun !== g || S.ammo[g] <= 0) break;
      S.shotAt = S.time; S.kicks.push(S.time); S.idx[g] = (S.idx[g] || 0) + 1; shot(g); kickAim(g); }
    S.lastShot = performance.now() / 1000; }
  if (g === 'shotgun') setTimeout(() => { sfx('rack'); casing(g); }, 330);
  if (g === 'sniper') setTimeout(() => { sfx('rack'); casing(g); }, 760);
  if (g === 'pistol') casing(g);
  if (g === 'defender') setTimeout(() => { sfx('pump'); casing(g); }, 300);
  if (g === 'reissue') casing(g);
  if (g === 'trusted') { setTimeout(() => sfx('ratchet'), 260); grenade(); }
  if (g === 'peb') setTimeout(() => sfx('vent'), 200);
  if (g === 'response') setTimeout(() => sfx('servo'), 110);
  if (g === 'vpr') casing(g);
  { const m = cfg.mech; if (m === 'pump') setTimeout(() => { sfx('pump'); casing(g); }, 300); else if (m === 'boltaction') setTimeout(() => { sfx('rack'); casing(g); }, 650); else if (m && m !== 'revolver' && g !== 'srk' && cfg.cls !== 'hcannon' && cfg.rk !== 'shells' && !cfg.beam && !FLAME[g]) casing(g); }
  if (g === 'amr') setTimeout(() => { sfx('rack'); casing(g); }, 650);
  if (S.ammo[g] === 0) waitT(VOID[g] ? 1.95 : g === 'sniper' ? 1.35 : g === 'shotgun' || g === 'defender' ? 0.7 : 0.35).then(() => { if (S.gun === g) reload(); });   // game time, not wall time
}
function setAds(on) { if (!S.gun || S.ads === on || (on && S.act)) return; if (on && (S.busy || S.sprint)) return; S.ads = on; }

// ---------------------------------------------------------------- per-gun mechanics (procedural, on the gun's own part bones)
const PR = {}, AXX = new THREE.Vector3(1, 0, 0), AXY = new THREE.Vector3(0, 1, 0), _qpart = new THREE.Quaternion();
function part(n, dy = 0, axis = null, ang = 0) {           // part bone = rest pose + slide along the barrel axis (+Y = rearward) + turn
  const b = bones[n]; if (!b) return; const r = PR[n] || (PR[n] = { p: b.position.clone(), q: b.quaternion.clone() });
  b.position.copy(r.p); b.position.y += dy; b.quaternion.copy(r.q); if (axis && ang) b.quaternion.multiply(_qpart.setFromAxisAngle(axis, ang)); }
function partZ(n, dz) { const b = bones[n]; if (!b) return; const r = PR[n] || (PR[n] = { p: b.position.clone(), q: b.quaternion.clone() }); b.position.copy(r.p); b.position.z += dz; }
const ramp = (t, a, b) => THREE.MathUtils.clamp((t - a) / (b - a), 0, 1), bump = (t, a, m, b) => (t < m ? ramp(t, a, m) : 1 - ramp(t, m, b));
const _w1 = new THREE.Vector3(), _w2 = new THREE.Vector3();
function rootPt(g, x, y, z, out) { return out.set(x, y, z).applyMatrix4(GRIP[g].root.matrixWorld); }
function pouch(out) { bones.mixamorigHips.getWorldPosition(out); return out.add(_w1.set(0.15, -0.02, 0.1).applyQuaternion(man.quaternion)); }   // left front belt pouch
function boltHandle(out) {                                  // bolt knob sticks out on the gun's right
  const r = GRIP.sniper.root, b = bones.sniper_bolt; b.getWorldPosition(out); _w1.setFromMatrixColumn(r.matrixWorld, 0).normalize();
  const right = _w2.set(-Math.cos(man.rotation.y), 0, Math.sin(man.rotation.y)); out.addScaledVector(_w1, _w1.dot(right) > 0 ? 0.085 : -0.085);              // wrist sits beside the knob so the fingers close on it
  return out.addScaledVector(_w2.setFromMatrixColumn(r.matrixWorld, 1).normalize(), 0.03).addScaledVector(_w1.setFromMatrixColumn(r.matrixWorld, 2).normalize(), -0.015); }
function procFrame() {
  const g = S.gun, t = S.time - S.shotAt, R = S.time - S.reloadT, rk = S.reloadKind;
  S.freeW = 0; S.rhW = 0; S.lhW = 0; S.tilt = 0; S.roll = 0;
  // rifle: bolt carrier cycles with every round
  part('rifle_bolt', g === 'rifle' ? 0.045 * bump(t, 0, 0.012, 0.05) : 0);
  // HARROW AR-9: bolt carrier cycles 45 mm with each round and locks back 50 mm on an empty mag (released by the reload);
  // reload: the canted mag slides out along its own axis, tumbles and falls to the floor, a fresh one rides up into the well
  part('harrow_bolt', g === 'harrow' ? Math.max(0.045 * bump(t, 0, 0.012, 0.05), S.ammo.harrow === 0 ? 0.05 : 0) : 0);
  { const b = bones.harrow_mag; if (b) { const r = PR.harrow_mag || (PR.harrow_mag = { p: b.position.clone(), q: b.quaternion.clone() }); b.position.copy(r.p); b.quaternion.copy(r.q);
    if (g === 'harrow' && rk === 'harrow') { const tR = 0.6 / HTS, tUp = 1.15 / HTS, tIn = 1.5 / HTS; let d = 0, tumble = 0;
      if (R > tR && R < tUp) { const f = R - tR; d = Math.min(1.05, 0.06 * ramp(f, 0, 0.06) + 0.5 * 9.8 * f * f); tumble = 0.9 * ramp(f, 0.06, 0.4); }
      else if (R >= tUp && R < tIn) { d = 0.14 * (1 - ramp(R, tUp, tIn)); tumble = -0.25 * (1 - ramp(R, tUp, tIn)); }   // fresh mag rocks in front-first
      b.position.y -= 0.164 * d; b.position.z -= 0.986 * d; if (tumble) b.quaternion.multiply(_qpart.setFromAxisAngle(AXX, tumble)); } } }
  // pistol: slide cycles, locks back on an empty mag until the reload drops it
  part('pistol_slide', g === 'pistol' ? Math.max(0.026 * bump(t, 0, 0.015, 0.07), S.ammo.pistol === 0 ? 0.026 : 0) : 0);
  // shotgun: rack the pump after each shot (left hand rides the forend); reload: shells into the port one at a time, gun rolled
  let pump = g === 'shotgun' ? bump(t, 0.26, 0.4, 0.56) : 0;
  if (g === 'shotgun' && rk === 'shotgun') {
    const { T0: sT0, per: sPer } = RL_SHELL, end = sT0 + S.reloadN * sPer, u = (R - sT0) % sPer, on = R > sT0 && R < end;
    S.lhW = ramp(R, 0, 0.2) - ramp(R, end - 0.05, end + 0.15); S.roll = -0.55 * S.lhW;
    const toPouch = on ? bump(u / sPer * 0.55, 0, 0.2, 0.42) : 0;
    S.lhF = (out) => rootPt('shotgun', 0, -0.1, -0.075, out).lerp(pouch(_w2.clone()), toPouch);
    pump = Math.max(pump, bump(R, end, end + 0.15, end + 0.35));
  }
  if (g === 'defender') {                                    // Home Defender: pump stroke after each shot, ejector slider follows; shell reload like the shotgun
    pump = bump(t, 0.24, 0.38, 0.54);
    if (rk === 'defender') { const { T0: sT0, per: sPer } = RL_SHELL, end = sT0 + S.reloadN * sPer, u = (R - sT0) % sPer, on = R > sT0 && R < end;
      S.lhW = ramp(R, 0, 0.2) - ramp(R, end - 0.05, end + 0.15); S.roll = -0.55 * S.lhW; const toPouch = on ? bump(u / sPer * 0.55, 0, 0.2, 0.42) : 0;
      S.lhF = (out) => rootPt('defender', 0, -0.12, -0.06, out).lerp(pouch(_w2.clone()), toPouch); pump = Math.max(pump, bump(R, end, end + 0.15, end + 0.35)); }
  }
  S.pumpY = 0.085 * pump; part('shotgun_pump', g === 'shotgun' ? S.pumpY : 0); part('defender_pump', g === 'defender' ? S.pumpY : 0);
  part('defender_aux2', g === 'defender' ? 0.04 * pump : 0);
  // triggers on every new gun: pulled on the shot
  const MG = S.mechG && S.mechG !== g && GUNS[S.mechG] ? [g, S.mechG] : [g]; S.mechG = g;   // the held gun, plus the one just put away (back to rest once)
  for (const n of MG) if (GUNS[n] && GUNS[n].base) part(n + '_trigger', 0, AXX, g === n ? -0.35 * bump(t + (S.charging && g === n ? 0.05 : 0), 0, 0.02, 0.1) : 0);
  // First Reissue: piston-driven bolt cycles fast and returns, charging handle locks back on empty
  part('reissue_bolt', g === 'reissue' ? Math.max(0.05 * bump(t, 0, 0.018, 0.08), S.ammo.reissue === 0 && rk !== 'reissue' ? 0.05 : 0) : 0);
  // All-Trusted: drum indexes 60 deg after each shot (ratchet), and per grenade loaded; charging handle snaps on reload end
  part('trusted_cylinder', 0, AXY, ((S.idx.trusted || 0) - 1 + (g === 'trusted' ? ramp(t, 0.22, 0.4) : 1)) * Math.PI / 3);
  part('trusted_bolt', g === 'trusted' && rk === 'trusted' ? 0.03 * bump(R, S.reloadDur - 0.55, S.reloadDur - 0.4, S.reloadDur - 0.25) : 0);
  // P.E.B: coil spins up while charging and coasts down after the shot; heat vents pop open after firing and close
  { const spin = S.charging && g === 'peb' ? (S.time - S.chargeT) * 12 : 0; S.pebSpin = (S.pebSpin || 0) + (spin ? 0.6 + (S.time - S.chargeT) * 2.2 : Math.max(0, 1.4 - t) * 0.6) * 0.016;
    part('peb_cylinder', 0, AXY, g === 'peb' ? S.pebSpin * 10 : 0);
    const vent = g === 'peb' ? bump(t, 0.1, 0.25, 1.1) : 0; partZ('peb_aux', 0.012 * vent); partZ('peb_aux2', -0.012 * vent); }
  // First Response: cylinder indexes (servo) after each pulse; reload spins it out and back, latch flips
  if (g === 'response') {
    let spin = ((S.idx.response || 0) - 1 + ramp(t, 0.1, 0.28)) * Math.PI / 3;
    if (rk === 'response') { spin += 4 * Math.PI * ramp(R, 0.35, 0.95); S.tilt = 0.8 * (ramp(R, 0.1, 0.35) - ramp(R, 0.6, 0.8)) - 0.35 * (ramp(R, 0.7, 0.9) - ramp(R, 1.35, 1.55));
      S.lhW = ramp(R, 0, 0.15) - ramp(R, 1.45, 1.7); const pw = ramp(R, 0.75, 0.9) - ramp(R, 1.0, 1.2); S.lhF = (out) => bones.response_cylinder.getWorldPosition(out).lerp(pouch(_w2.clone()), pw); }
    part('response_cylinder', 0, AXY, spin); part('response_aux', 0, AXX, rk === 'response' ? -0.5 * (ramp(R, 0, 0.2) - ramp(R, 1.45, 1.6)) : 0);
  }
  // series 3 generic mechanics
  for (const n of MG) { const m = GUNS[n] && GUNS[n].mech; if (!m) continue; const on = g === n;
    if (m === 'slide') part(n + '_slide', on ? Math.max(0.026 * bump(t, 0, 0.02, 0.07), S.ammo[n] === 0 && rk !== n ? 0.026 : 0) : 0);
    if (m === 'revolver') { part(n + '_cylinder', 0, AXY, ((S.idx[n] || 0) - 1 + (on ? ramp(t, 0.08, 0.26) : 1)) * Math.PI * 2 / (GUNS[n].chambers || 6) + (on && rk === n ? 4 * Math.PI * ramp(R, 0.4, 1.1) : 0));
      part(n + '_aux', 0, AXX, on && t < 0.3 ? 0.6 * (1 - ramp(t, 0.12, 0.3)) : 0); }
    if (m === 'pump' && on && pgOf(n)) { const w3 = (x, a, b, c, d) => ramp(x, a, b) - ramp(x, c, d); S.pw = Math.max(w3(t, 0.05, 0.22, 0.54, 0.72), rk === n ? w3(R, S.reloadDur - 0.75, S.reloadDur - 0.52, S.reloadDur - 0.15, S.reloadDur) : 0); }
    if (m === 'pump') part(n + '_pump', on ? (GUNS[n].pumpT || 0.085) * Math.max(bump(t, 0.26, 0.4, 0.56), rk === n ? bump(R, S.reloadDur - 0.5, S.reloadDur - 0.35, S.reloadDur - 0.15) : 0) : 0);
    if (m === 'bolt') part(n + '_bolt', on ? (GUNS[n].boltT || 0.04) * bump(t, 0, 0.02, 0.08) : 0);
    if (m === 'boltaction') part(n + '_bolt', on ? 0.09 * bump(t, 0.5, 0.65, 0.85) : 0);
    if (GUNS[n].parts.Bipod && n !== 'cga' && n !== 'cgs') part(n + '_aux', 0, AXX, on && S.ads ? -0.9 : 0);
  }
  // HV-50: hammer falls and re-cocks, cylinder indexes 60 deg; latch thumbed on reload
  part('hvr_cylinder', 0, AXY, ((S.idx.hvr || 0) - 1 + (g === 'hvr' ? ramp(t, 0.08, 0.26) : 1)) * Math.PI / 3 + (g === 'hvr' && rk === 'hvr' ? 4 * Math.PI * ramp(R, 0.4, 1.1) : 0));
  part('hvr_aux', 0, AXX, g === 'hvr' ? 0.6 * (1 - ramp(t, 0.12, 0.3)) * (t < 0.3 ? 1 : 0) : 0);
  part('hvr_aux2', g === 'hvr' && rk === 'hvr' ? -0.006 * (ramp(R, 0, 0.15) - ramp(R, 1.6, 1.8)) : 0);
  // SAGE: bolt cycles back after the shot settles, monopod folds down while aiming
  part('amr_bolt', g === 'amr' ? 0.09 * bump(t, 0.5, 0.65, 0.85) : 0);
  part('amr_aux', 0, AXX, g === 'amr' && S.ads ? -0.9 : 0);
  // sniper: lift, pull, push, drop the bolt - the right hand leaves the grip, the chest holds the rifle
  if (g === 'sniper') { const lift = ramp(t, 0.5, 0.6) - ramp(t, 0.98, 1.08), pull = ramp(t, 0.62, 0.76) - ramp(t, 0.8, 0.94);
    part('sniper_bolt', 0.085 * pull, AXY, -1.25 * lift); S.freeW = ramp(t, 0.3, 0.5) - ramp(t, 1.08, 1.28); S.rhW = S.freeW; S.rhF = boltHandle; }
  else part('sniper_bolt');
  // revolver: hammer falls on the shot and re-cocks while the cylinder indexes 60 deg; reload swings the crane out
  if (g === 'revolver') {
    const cocked = t < 0.03 ? ramp(t, 0.03, 0) : ramp(t, 0.16, 0.34);
    part('revolver_hammer', 0, AXX, -0.6 * cocked);
    part('revolver_cylinder', 0, AXY, (S.cyl - 1 + ramp(t, 0.16, 0.34)) * Math.PI / 3);
    const open = rk === 'revolver' ? ramp(R, 0.15, 0.35) - ramp(R, 1.5, 1.68) : 0;
    part('revolver_crane', 0, AXY, 1.35 * open);
    if (rk === 'revolver') {
      S.tilt = 0.9 * (ramp(R, 0.15, 0.4) - ramp(R, 0.5, 0.7)) - 0.45 * (ramp(R, 0.6, 0.8) - ramp(R, 1.35, 1.55));
      S.lhW = ramp(R, 0, 0.15) - ramp(R, 1.6, 1.85); const pw = ramp(R, 0.5, 0.68) - ramp(R, 0.85, 1.05);
      S.lhF = (out) => bones.revolver_cylinder.getWorldPosition(out).lerp(pouch(_w2.clone()), pw);
    }
  }
}
const _fw = new THREE.Vector3(), _upax = new THREE.Vector3(), _bx = new THREE.Vector3(), _qr = new THREE.Quaternion();
function upAxis(dir, out) { return out.crossVectors(dir, Y_UP).normalize(); }   // rotating about this turns 'dir' upward
function wrist() {                                          // reload tilt / roll and the charge-rifle brace, applied once per frame
  const sp = S.wSpr || (S.wSpr = { t: 0, tv: 0, r: 0, rv: 0, at: S.time }), dt = Math.min(0.05, Math.max(0, S.time - sp.at)); sp.at = S.time;
  { const k = 140, c = 2 * Math.sqrt(k) * 0.6, h = dt / 2; for (let i = 0; i < 2; i++) { sp.tv += (k * (S.tilt - sp.t) - c * sp.tv) * h; sp.t += sp.tv * h; sp.rv += (k * (S.roll - sp.r) - c * sp.rv) * h; sp.r += sp.rv * h; } }
  let tilt = Math.abs(sp.t) < 1e-4 ? 0 : sp.t, roll = Math.abs(sp.r) < 1e-4 ? 0 : sp.r, chest = 0;   // reload tilt/roll sprung: the gun has weight
  if (S.charging) { chest = -0.07; tilt += (Math.random() - 0.5) * 0.014; roll += (Math.random() - 0.5) * 0.014; }
  if (!tilt && !roll && !chest) return;
  _fw.set(Math.sin(man.rotation.y), 0, Math.cos(man.rotation.y)); upAxis(_fw, _upax);
  if (chest) rotWorld(bones.mixamorigSpine2, _qr.setFromAxisAngle(_upax, chest));
  const rh = bones.mixamorigRightHand; if (tilt) rotWorld(rh, _qr.setFromAxisAngle(_upax, tilt)); if (roll) rotWorld(rh, _qr.setFromAxisAngle(_fw, roll));
}
// ---- body motion layered on the clips: every term is a damped spring, small angles, spread over Spine/Spine1/Spine2 so no single joint bends hard.
// Hands are re-locked to the gun afterwards (applyGrips / aimAtCrosshair), so the model never tears.
const BM = { yv: 0, lag: 0, lagV: 0, lean: 0, leanV: 0, ads: 0, rk: 0, rkV: 0, py: 0 }, _bq = new THREE.Quaternion(), _bl = new THREE.Vector3(), _bf = new THREE.Vector3();
function spr(v, vv, tgt, k, z, dt) { const c = 2 * Math.sqrt(k) * z; vv += (k * (tgt - v) - c * vv) * dt; return [v + vv * dt, vv]; }
// slide: the root faces the aim, the pelvis + legs swing toward the way the body travels. sin() keeps it continuous all the way round:
// 0 when sliding along or straight against the aim, most when sliding sideways. chestFix then turns the chest back onto the aim.
const SL_LEG = 0.7, _slQ = new THREE.Quaternion(); let slOn = false;
function slideUndo() { if (slOn) { bones.mixamorigHips.quaternion.copy(_slQ); slOn = false; } }   // the mixer skips bones whose clip value didn't change: take last frame's turn off first or it piles up
function slideLegs(dt) {
  const on = S.move === 'slide' && !S.airborne, h = bones.mixamorigHips; S.slW = THREE.MathUtils.damp(S.slW || 0, on ? 1 : 0, on ? 14 : 10, dt); if (S.slW < 0.002) { S.slW = S.slOff = 0; return; }
  if (on && hsp() > 0.3) { const k = Math.sin(Math.atan2(S.vel.x, S.vel.z) - man.rotation.y); S.slOff = THREE.MathUtils.damp(S.slOff || 0, SL_LEG * k * (k < 0 ? 0.7 : 1), 14, dt); }   // the slide pose already sits turned to one side: less that way keeps the waist under ~40 deg
  if (h && Math.abs(S.slOff) > 1e-3) { _slQ.copy(h.quaternion); slOn = true; man.updateMatrixWorld(true); rotWorld(h, _bq.setFromAxisAngle(Y_UP, S.slOff * S.slW)); }
}
function bodyMotion(dt) {
  if (!dt || S.dead || !bones.mixamorigSpine) return; dt = Math.min(dt, 1 / 30);
  let dy = S.yaw - (BM.py ?? S.yaw); dy = Math.atan2(Math.sin(dy), Math.cos(dy)); BM.py = S.yaw; BM.yv = THREE.MathUtils.damp(BM.yv, dy / dt, 14, dt);
  const ground = !S.airborne && S.move === 'normal', hv = S.vel ? S.vel.length() : 0;
  [BM.lag, BM.lagV] = spr(BM.lag, BM.lagV, THREE.MathUtils.clamp(-BM.yv * 0.045, -0.22, 0.22), 90, 0.55, dt);          // chest leads a fast turn, hips follow
  _bf.set(Math.sin(man.rotation.y), 0, Math.cos(man.rotation.y)); _bl.crossVectors(Y_UP, _bf);
  const side = S.vel ? (S.vel.x * _bl.x + S.vel.z * _bl.z) : 0;
  [BM.lean, BM.leanV] = spr(BM.lean, BM.leanV, ground ? THREE.MathUtils.clamp(-side * 0.022, -0.1, 0.1) : 0, 60, 0.6, dt);   // lean into strafes
  BM.ads = THREE.MathUtils.damp(BM.ads, S.ads && S.gun ? 1 : 0, 10, dt);
  const fwdLean = BM.fl = THREE.MathUtils.damp(BM.fl || 0, 0.05 * BM.ads + 0.09 * (S.ck || 0) + (ground ? Math.min(hv, 7) * 0.008 : 0), 12, dt);                          // shoulders into the gun / crouch hunch / run lean
  let shot = 0; const P = S.gun && REC[S.gun]; if (P && S.kicks.length) { for (const t0 of S.kicks) { const x = Math.max(0, S.time - t0) / P[4]; shot += x * Math.exp(1 - x); } shot = Math.min(shot, 1.6) * P[1]; }
  [BM.rk, BM.rkV] = spr(BM.rk, BM.rkV, shot * 0.6, 220, 0.38, dt);                                                       // lower spine takes some of the kick, with a little overshoot
  const W_ = [0.3, 0.35, 0.35];
  ['mixamorigSpine', 'mixamorigSpine1', 'mixamorigSpine2'].forEach((n, i) => { const b = bones[n]; if (!b) return; const w = W_[i];
    if (BM.lag) rotWorld(b, _bq.setFromAxisAngle(Y_UP, BM.lag * w));
    const pitch = (fwdLean - BM.rk) * w; if (Math.abs(pitch) > 1e-4) rotWorld(b, _bq.setFromAxisAngle(_bl, pitch));
    if (Math.abs(BM.lean) > 1e-4) rotWorld(b, _bq.setFromAxisAngle(_bf, BM.lean * w)); });
  if (bones.mixamorigHips && (S.ck || 0) > 0 && (S.ck || 0) < 1) {                                                          // knees give a touch mid-transition (soft settle, not a pop)
    const h = bones.mixamorigHips, d = 0.035 * Math.sin(Math.PI * S.ck); h.getWorldPosition(_bl); _bl.y -= d; h.position.copy(h.parent.worldToLocal(_bl)); h.updateMatrixWorld(true); }
}
function recoil() {
  const g = S.gun, P = REC[g]; if (!g || !S.kicks.length) return;
  S.kicks = S.kicks.filter((t0) => S.time - t0 < P[4] * 8); let k = 0;
  for (const t0 of S.kicks) { const x = Math.max(0, S.time - t0) / P[4]; k += x * Math.exp(1 - x); }
  k = Math.min(k, 1.6); if (k < 0.003) return;
  _fw.set(Math.sin(man.rotation.y), 0, Math.cos(man.rotation.y)); upAxis(_fw, _upax);
  rotWorld(bones.mixamorigSpine2, _qr.setFromAxisAngle(_upax, P[1] * k));                    // chest rocks back
  const rh = bones.mixamorigRightHand, D = barrel(g).clone();
  rotWorld(rh, _qr.setFromAxisAngle(upAxis(D, _bx), P[2] * k));                               // muzzle flips up about the wrist
  if (P[3]) rotWorld(rh, _qr.setFromAxisAngle(D, -P[3] * k));                                 // and rolls a little
  const hq = rh.getWorldQuaternion(new THREE.Quaternion()), tp = rh.getWorldPosition(new THREE.Vector3()).addScaledVector(D, -P[0] * k);
  twoBoneIK(bones.mixamorigRightArm, bones.mixamorigRightForeArm, rh, tp, 1);                // arm absorbs the push
  rh.quaternion.copy(rh.parent.getWorldQuaternion(new THREE.Quaternion()).invert().multiply(hq)); rh.updateMatrixWorld(true);
  applyGrips(0, S.upperAct && S.upperAct.getClip().name, S.upperAct);                        // gun + left hand follow
}

// ---------------------------------------------------------------- fx
const flashTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'); const gr = x.createRadialGradient(32, 32, 0, 32, 32, 32);
  gr.addColorStop(0, 'rgba(255,250,220,1)'); gr.addColorStop(0.3, 'rgba(255,190,80,0.9)'); gr.addColorStop(1, 'rgba(255,90,0,0)'); x.fillStyle = gr; x.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); })();
const flash = new THREE.Sprite(new THREE.SpriteMaterial({ map: flashTex, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true })); flash.visible = false; scene.add(flash);
const flashLight = new THREE.PointLight(0xffb060, 0, 6); scene.add(flashLight);
const LPOOL = [0, 1, 2].map(() => { const L = new THREE.PointLight(0xffa040, 0, 16); scene.add(L); L.userData.busy = 0; return L; });   // fixed light count: no shader recompiles mid-fight
const lightGet = () => { const L = LPOOL.find((l) => !l.userData.busy) || LPOOL.reduce((m, l) => (l.userData.busy < m.userData.busy ? l : m)); L.userData.busy = performance.now(); return L; };
const lightPut = (L) => { if (L && LPOOL.includes(L)) { L.intensity = 0; L.userData.busy = 0; } else if (L) scene.remove(L); };
let flashT = 0;
const casings = [], caseGeo = new THREE.CylinderGeometry(0.006, 0.006, 0.03, 8), caseMat = new THREE.MeshStandardMaterial({ color: 0xc9a040, metalness: 1, roughness: 0.3 });
const sparks = []; const GFX = window.__gfx = createGunFX(); const FFX = window.__ffx = createFlightFX(scene); const FEEL = S.feel = createMoveFeel(); const _fv = new THREE.Vector3();
const FUEL = document.createElement('div'); FUEL.id = 'flyfuel'; FUEL.innerHTML = '<i></i>'; document.body.appendChild(FUEL);
{ const st = document.createElement('style'); st.textContent = '#flyfuel{position:fixed;left:50%;top:calc(50% + 54px);width:96px;height:5px;margin-left:-48px;border-radius:3px;background:rgba(20,10,40,.55);box-shadow:0 0 8px rgba(120,80,255,.5);opacity:0;transition:opacity .25s;pointer-events:none;z-index:5;overflow:hidden}#flyfuel i{display:block;height:100%;width:100%;background:linear-gradient(90deg,#9a4dff,#46e8ff 70%,#f4fbff);box-shadow:0 0 10px #46e8ff}#flyfuel.glide i{background:linear-gradient(90deg,#ff5ad8,#9a4dff)}'; document.head.appendChild(st); }
const v1 = new THREE.Vector3(), v2 = new THREE.Vector3(), q1 = new THREE.Quaternion();
const ray = new THREE.Raycaster();
function muzzle(g, out) { return bones[g + '_muzzle'].getWorldPosition(out); }
// laser beams: bright core + soft additive glow from the muzzle to the hit point (or 80 m out), fading over cfg.beam[1] s.
// First person starts at the viewmodel muzzle (projected from the viewmodel camera into the world camera).
const beams = [], beamGeo = new THREE.CylinderGeometry(1, 1, 1, 10, 1, true).translate(0, 0.5, 0).rotateX(Math.PI / 2);
const beamGeoFP = new THREE.CylinderGeometry(14, 1, 1, 10, 1, true).translate(0, 0.5, 0).rotateX(Math.PI / 2);   // first person: far end wider so it keeps a steady width on screen
function beamStart(g, out) {
  if (S.fp && fp && fp.vb[g + '_muzzle']) { const p = fp.vb[g + '_muzzle'].getWorldPosition(new THREE.Vector3()).project(fp.vmCam);
    return out.set(p.x, p.y, 0.5).unproject(camera).sub(camera.getWorldPosition(v2)).normalize().multiplyScalar(0.55).add(v2); }
  return muzzle(g, out);
}
function beam(g, end) {
  const cfg = GUNS[g], [w, life] = cfg.beam, vmb = S.fp && fp && fp.vb[g + '_muzzle'];
  // first person: draw in the viewmodel scene (it renders over the world), muzzle -> crosshair point 18 m out on the viewmodel camera axis
  const sc = vmb ? fp.vmScene : scene, a = vmb ? vmb.getWorldPosition(new THREE.Vector3()) : muzzle(g, new THREE.Vector3());
  if (vmb) end = fp.vmCam.getWorldPosition(new THREE.Vector3()).add(fp.vmCam.getWorldDirection(new THREE.Vector3()).multiplyScalar(18));
  const len = a.distanceTo(end);
  const mk = (col, r, op) => { const m = new THREE.Mesh(vmb ? beamGeoFP : beamGeo, new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: op, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
    m.position.copy(a); m.lookAt(end); m.scale.set(r, r, len); m.renderOrder = 5; m.frustumCulled = false; sc.add(m); return m; };
  const W = vmb ? w * 1.6 : w; beams.push({ t: 0, life, w: W, parts: [mk(0xffffff, W * 0.35, 1), mk(cfg.fcol, W, 0.75), mk(cfg.fcol, W * 3, 0.22)] });
}
// ---- weapon tracers, one look per archetype (D2 pattern: kinetic = hot yellow-white streak, energy = the gun's glow colour).
// [speed m/s, streak length m, core radius m, colour (kinetic), pellets, spread rad, smoke trail life s, glow scale]
const TRC = { ar: [300, 3.2, 0.007, 0xffd27a, 1, 0, 0, 3], pulse: [360, 2.4, 0.006, 0xfff0b0, 1, 0, 0, 3], carbine: [330, 2.8, 0.0065, 0xffe39a, 1, 0, 0, 3],
  battle: [300, 3.6, 0.009, 0xffb860, 1, 0, 0, 3.2], smg: [280, 1.8, 0.005, 0xffe08a, 1, 0.012, 0, 2.8], lmg: [280, 4.2, 0.009, 0xff9a40, 1, 0.006, 0, 3.4],
  marksman: [420, 5, 0.006, 0xffffff, 1, 0, 0.25, 3], sniper: [600, 9, 0.008, 0xffffff, 1, 0, 0.7, 3.5], pump: [240, 1.4, 0.004, 0xffc870, 9, 0.05, 0, 2.6],
  hcannon: [320, 3, 0.0085, 0xffc040, 1, 0, 0, 3.6], sidearm: [300, 2, 0.006, 0xffe6a0, 1, 0, 0, 3], launcher: [70, 1.1, 0.07, 0xffa040, 1, 0, 1.6, 5],
  fusion: [260, 2.2, 0.008, 0xd090ff, 7, 0.03, 0, 3.4] };
const tracers = window.__tracers = [], trcGeo = new THREE.CylinderGeometry(1, 1, 1, 12, 1, true).translate(0, 0.5, 0).rotateX(Math.PI / 2);
// streak material: a cylinder whose two ends have their own radius and brightness, so one mesh can run from the barrel at arm's length to a target far away and keep an even width on screen
const TVS = 'uniform vec2 uR; uniform vec2 uO; varying float vO; varying vec3 vN; varying vec3 vP; void main(){ vec3 p = position; p.xy *= mix(uR.x, uR.y, position.z); vO = mix(uO.x, uO.y, position.z); vec4 q = modelViewMatrix * vec4(p, 1.0); vP = q.xyz; vN = normalize((modelViewMatrix * vec4(normal.xy, 0.0, 0.0)).xyz); gl_Position = projectionMatrix * q; }';
const TFS = 'uniform vec3 uC; uniform float uS; varying float vO; varying vec3 vN; varying vec3 vP; void main(){ float r = abs(dot(normalize(vN), normalize(-vP))); gl_FragColor = vec4(uC, vO * mix(1.0, pow(r, 2.4), uS));\n#include <colorspace_fragment>\n}';
const TMAT = [THREE.NormalBlending, THREE.AdditiveBlending].map((b) => new THREE.ShaderMaterial({ vertexShader: TVS, fragmentShader: TFS, uniforms: { uR: { value: new THREE.Vector2(1, 1) }, uO: { value: new THREE.Vector2(1, 1) }, uC: { value: new THREE.Color() }, uS: { value: b === THREE.AdditiveBlending ? 1 : 0 } }, transparent: true, depthWrite: false, blending: b, toneMapped: false }));
const TRAIL_S = 0.075, TRAIL_M = 26;                    // the streak stays joined to the barrel, then its tail follows the bullet: always several frames on screen, never late for the hit
function tracer(g, end) {
  const cfg = GUNS[g], cl = gunCls(g), [spd, len, r, kcol, n, spr, smoke, gs] = TRC[cl] || TRC.ar, col = shotCol(g) || kcol, en = isEnergy(g);
  const a = beamStart(g, new THREE.Vector3()), dir0 = end.clone().sub(a), dist = dir0.length(); dir0.normalize();
  for (let i = 0; i < n; i++) {
    const d = dir0.clone(); if (spr) d.add(new THREE.Vector3((Math.random() - 0.5) * 2, (Math.random() - 0.5) * 2, (Math.random() - 0.5) * 2).multiplyScalar(spr)).normalize();
    const mk = (c, rr, op, basic) => { const m = new THREE.Mesh(trcGeo, basic ? new THREE.MeshBasicMaterial({ color: c, transparent: true, opacity: op, depthWrite: false, toneMapped: false }) : TMAT[op > 0.5 ? 0 : 1].clone());
      if (!basic) m.material.uniforms.uC.value.set(c); m.userData.op = op; m.frustumCulled = false; m.renderOrder = op > 0.95 ? 5 : 4; m.userData.r = rr; scene.add(m); return m; };   // solid core + colour: readable on a bright sky
    const R0 = r * 2.6, parts = [mk(en ? 0xffffff : 0xfff6dc, R0 * 0.45, 1), mk(col, R0, 0.9), mk(col, R0 * gs * 1.5, 0.5)];   // readable at range: hot core + coloured streak + wide soft glow
    const trail = smoke ? mk(cl === 'launcher' ? 0xb0aaa2 : 0xdfe6ee, r * (cl === 'launcher' ? 3.2 : 1.2), cl === 'launcher' ? 0.55 : 0.22, true) : null;
    if (trail) { trail.material.blending = THREE.NormalBlending; }
    tracers.push({ g, a: a.clone(), d, dist: n > 1 ? dist * (0.85 + Math.random() * 0.3) : dist, spd: Math.min(spd, dist / (cl === 'launcher' ? 0.35 : 0.09)) * (n > 1 ? 0.8 + Math.random() * 0.4 : 1), /* every streak stays on screen >= ~5 frames */ len, parts, trail, smoke, s: 0, done: -1, t: 0 });
  }
}
function tickTracers(dt) {
  for (let i = tracers.length - 1; i >= 0; i--) { const T = tracers[i]; T.t += dt;
    if ((T.f || 0) < 4 && T.g === S.gun) { T.end ??= T.a.clone().addScaledVector(T.d, T.dist); const u = T.s / T.dist, sp = T.spd / T.dist; beamStart(T.g, T.a); T.d.copy(T.end).sub(T.a); T.dist = Math.max(0.05, T.d.length()); T.d.normalize(); T.s = u * T.dist; T.spd = sp * T.dist; }   // the near end rides the live barrel tip while the gun kicks
    T.f = (T.f || 0) + 1; if (T.done < 0) { T.s = Math.min(T.dist, T.s + T.spd * dt); if (T.s >= T.dist) T.done = T.t; }
    const head = T.s, fl = T.dist / T.spd, w = T.f <= 2 ? 0 : Math.max(0, T.t - 0.02) / (Math.min(fl, 0.2) + TRAIL_S), tailS = T.f <= 2 ? 0 : Math.min(T.dist, fl > 0.2 ? Math.max(T.t < 0.06 ? 0 : head - TRAIL_M, 0) + (T.done >= 0 ? TRAIL_M * (T.t - T.done) / TRAIL_S : 0) : T.dist * Math.min(1, w * w * 0.6 + w * 0.4));
    const p0 = T.a.clone().addScaledVector(T.d, tailS), p1 = T.a.clone().addScaledVector(T.d, head), L = Math.max(0.001, head - tailS), k = L > 0.02 ? 1 : 0;
    const ce = camera.getWorldPosition(v2), wd = (p) => Math.max(S.fp ? 0.16 : 0.5, p.distanceTo(ce) / 2.8), r0 = wd(p0), r1 = wd(p1), hot = Math.max(0, 1 - T.t / 0.05);   // even width on screen at both ends
    for (const m of T.parts) { m.position.copy(p0); m.lookAt(p1); m.scale.set(1, 1, L); const u = m.material.uniforms, r = m.userData.r; u.uR.value.set(r * r0 * (0.35 + 0.65 * hot), r * r1); u.uO.value.set(m.userData.op * (0.12 + 0.88 * hot), m.userData.op * (T.done < 0 ? 1 : 0.8)); m.visible = k > 0; }
    if (T.trail) { const m = T.trail; m.position.copy(T.a); m.lookAt(p1); const rr = m.userData.r * (1 + T.t * 3); m.scale.set(rr, rr, Math.max(0.001, head)); const fade = T.done < 0 ? 1 : Math.max(0, 1 - (T.t - T.done) / T.smoke); m.material.opacity = (m.userData.op ??= m.material.opacity) * fade; }
    if (T.slug) { T.slug.position.copy(p1); T.slug.lookAt(p1.clone().add(T.d)); T.slug.scale.copy(T.slug.userData.s0).multiplyScalar(Math.max(1, p1.distanceTo(camera.getWorldPosition(v2)) / T.slugK)); T.slug.visible = T.done < 0; }
    const gone = T.done >= 0 && T.t - T.done > Math.max(0.1, T.smoke) && T.f > 3;
    if (gone) { for (const m of [...T.parts, T.trail, T.slug]) if (m) { m.removeFromParent(); m.material.dispose(); } tracers.splice(i, 1); } }
}
// ---- real projectiles (on top of the per-class tracer streaks):
//  kinetic guns  -> a brass slug with a hot glowing tip riding the streak head
//  energy guns   -> laser bolts: long glowing capsule in the gun's glow colour
//  shoulder launchers -> a finned rocket with a flame plume + smoke puffs, explodes on impact
//  grenade launchers  -> a lobbed grenade on an arc (any gun in GL_IDS), explodes on impact
const GL_IDS = ['c45', 'bby', 'kbl', 'thc', 'bdl'];
// solar firework-bomb shotguns: every pellet flies as a burning sun-bomb and bursts into firework sparks where it lands
const SOLAR = { fwk: [0xffb020, 0xff5a10, 0xfff0a0, 0xff2a3a] };
const solars = window.__solars = [], solarCore = (() => { const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'); const gr = x.createRadialGradient(32, 32, 0, 32, 32, 32);
  gr.addColorStop(0, 'rgba(255,255,235,1)'); gr.addColorStop(0.3, 'rgba(255,190,60,0.95)'); gr.addColorStop(0.6, 'rgba(255,80,20,0.5)'); gr.addColorStop(1, 'rgba(120,10,0,0)'); x.fillStyle = gr; x.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); })();
function solarBomb(g, a, r) {
  const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: solarCore, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, toneMapped: false }));
  sp.scale.setScalar(0.34); sp.position.copy(a); sp.frustumCulled = false; scene.add(sp);
  solars.push({ g, sp, a: a.clone(), end: r.point.clone(), T: Math.max(r.t, 0.05) * 2.2, t: 0, trailT: 0 });
}
let solarSfxT = -1;
const shells = window.__shells = [];
function solarBurst(g, p) {                                // aerial firework shell: big flash + light, a sphere of drag/gravity stars that twinkle out, gold glitter ring
  if (S.time - solarSfxT > 0.15) { solarSfxT = S.time; sfxMyth(g, 'impact'); }
  const C = SOLAR[g]; const fb = new THREE.Sprite(new THREE.SpriteMaterial({ map: flashTex, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, color: C[0] }));
  fb.position.copy(p); scene.add(fb); const L = lightGet(); L.color.setHex(C[1]); L.intensity = 320; L.position.copy(p).add(v2.set(0, 0.3, 0)); booms.push({ fb, L, t: 0, size: 1.0 });
  const N = 64, pos = new Float32Array(N * 3), col = new Float32Array(N * 3), vel = [], c = new THREE.Color(), hue = C[(Math.random() * C.length) | 0];
  for (let k = 0; k < N; k++) { const glit = k >= 48; const u = Math.random() * 2 - 1, th = Math.random() * 6.283, s = Math.sqrt(1 - u * u), sp = glit ? 2.2 : 4.5 + Math.random() * 1.5;
    vel.push(new THREE.Vector3(s * Math.cos(th) * sp, u * sp + 1.2, s * Math.sin(th) * sp)); pos.set([p.x, p.y, p.z], k * 3);
    c.setHex(glit ? 0xffe8a0 : (k % 3 ? hue : C[(k >> 2) % C.length])); col.set([c.r, c.g, c.b], k * 3); }
  const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); geo.setAttribute('color', new THREE.BufferAttribute(col, 3));
  const pts = new THREE.Points(geo, new THREE.PointsMaterial({ size: 0.45, map: solarCore, vertexColors: true, transparent: true, opacity: 1, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
  pts.frustumCulled = false; scene.add(pts); shells.push({ pts, vel, t: 0, life: 1.5 });
  for (let k = 0; k < 18; k++) spark(p, v2.set((Math.random() - 0.5) * 2, Math.random() * 1.6 + 0.2, (Math.random() - 0.5) * 2).normalize(), C[k % C.length]);
}
function stepShells(dt) {
  for (let i = shells.length - 1; i >= 0; i--) { const S2 = shells[i]; S2.t += dt; const a = S2.pts.geometry.attributes.position, drag = Math.exp(-dt * 2.6);
    for (let k = 0; k < S2.vel.length; k++) { const v = S2.vel[k]; v.multiplyScalar(drag); v.y -= 3.2 * dt; a.setXYZ(k, a.getX(k) + v.x * dt, a.getY(k) + v.y * dt, a.getZ(k) + v.z * dt); }
    a.needsUpdate = true; const u = S2.t / S2.life; S2.pts.material.opacity = Math.max(0, 1 - u * u) * (u > 0.45 ? 0.55 + 0.45 * Math.random() : 1);   // twinkle as it dies
    S2.pts.material.size = 0.45 * (1 - 0.45 * u);
    if (u >= 1) { scene.remove(S2.pts); S2.pts.geometry.dispose(); S2.pts.material.dispose(); shells.splice(i, 1); } }
}
function stepSolars(dt) {
  for (let i = solars.length - 1; i >= 0; i--) { const B = solars[i]; B.t += dt; const u = Math.min(1, B.t / B.T);
    B.sp.position.lerpVectors(B.a, B.end, u); B.sp.position.y += Math.sin(u * Math.PI) * 0.12; B.sp.material.rotation += dt * 9; B.sp.scale.setScalar(0.3 + Math.random() * 0.12);
    B.trailT -= dt; if (B.trailT <= 0) { B.trailT = 0.02; spark(B.sp.position.clone(), v2.set((Math.random() - 0.5), -0.3, (Math.random() - 0.5)).normalize(), SOLAR[B.g][(Math.random() * 3) | 0]); }
    if (u >= 1) { scene.remove(B.sp); B.sp.material.dispose(); solars.splice(i, 1); solarBurst(B.g, B.end); if (S.time - (S.solB || -9) > 0.12) { S.solB = S.time; blast(B.end, B.g, 0.5, { quiet: 1 }); } } }
}
const MICRO = ['srk'];   // micro-rocket rifles: small self-propelled rockets with a small blast
// what leaves the barrel: energy when the gun is one (sciOf) or its shot colour isn't a fire colour; a small coloured light on the gun (gcol) alone still means bullets
const fireHue = (c) => { const h = new THREE.Color(c).getHSL({}).h; return h < 0.15 || h > 0.985; };
function isEnergy(g) { const c = GUNS[g] || {}; return sciOf(g) || !!(c.fcol && !fireHue(c.fcol)); }
const shotCol = (g) => { const c = GUNS[g] || {}; return isEnergy(g) ? c.fcol || c.gcol || 0xb070ff : c.fcol || 0; };
const slugGeo = new THREE.CapsuleGeometry(1, 3, 3, 8).rotateX(Math.PI / 2), slugMat = new THREE.MeshStandardMaterial({ color: 0xc8963c, metalness: 1, roughness: 0.25, emissive: 0xff7a20, emissiveIntensity: 0.6 });
function projectile(g, end) {
  const cfg = GUNS[g], cl = gunCls(g);
  if (GL_IDS.includes(g)) return lob(g, end);
  if (cl === 'launcher') return rocket(g, end);
  if (MICRO.includes(g)) return rocket(g, end, 0.32);
  const n0 = tracers.length; tracer(g, end);
  for (const t of tracers.slice(n0)) {
    let m;
    if (isEnergy(g)) { const c = shotCol(g); m = new THREE.Mesh(slugGeo, new THREE.MeshBasicMaterial({ color: c, toneMapped: false })); m.scale.set(0.012, 0.012, 0.09 * (cl === 'sniper' ? 2 : 1)); t.slugK = 2.2; }
    else { const k = cl === 'pump' ? 0.5 : cl === 'hcannon' || cl === 'sniper' || cl === 'lmg' ? 1.3 : 1; m = new THREE.Mesh(slugGeo, slugMat); m.scale.set(0.0045 * k, 0.0045 * k, 0.006 * k); t.slugK = 3.5; }
    m.frustumCulled = false; m.userData.s0 = m.scale.clone(); scene.add(m); t.slug = m;
  }
}
const rockets = [], puffs = [], smokeTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'); const gr = x.createRadialGradient(32, 32, 0, 32, 32, 32);
  gr.addColorStop(0, 'rgba(220,215,205,0.9)'); gr.addColorStop(0.6, 'rgba(160,155,150,0.35)'); gr.addColorStop(1, 'rgba(120,120,120,0)'); x.fillStyle = gr; x.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); })();
function rocket(g, end, k = 1) {
  const a = beamStart(g, new THREE.Vector3()), grp = new THREE.Group(), bm = new THREE.MeshStandardMaterial({ color: 0x4a4d38, metalness: 0.5, roughness: 0.5 });
  grp.add(new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.035, 0.32, 10).rotateX(Math.PI / 2), bm));
  grp.add(new THREE.Mesh(new THREE.ConeGeometry(0.035, 0.12, 10).rotateX(Math.PI / 2).translate(0, 0, 0.22), new THREE.MeshStandardMaterial({ color: 0x8a2a1a, metalness: 0.4, roughness: 0.4 })));
  for (let k = 0; k < 4; k++) { const f = new THREE.Mesh(new THREE.BoxGeometry(0.004, 0.06, 0.07), bm); f.position.set(0, 0, -0.14); f.rotation.z = k * Math.PI / 2; f.translateY(0.04); grp.add(f); }
  const fl = new THREE.Sprite(new THREE.SpriteMaterial({ map: flashTex, color: 0xffa040, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, toneMapped: false })); fl.position.set(0, 0, -0.24); fl.scale.setScalar(0.35); grp.add(fl);
  grp.scale.setScalar(k); grp.position.copy(a); grp.lookAt(end); grp.traverse((o) => { o.frustumCulled = false; }); scene.add(grp);
  rockets.push({ g, k, grp, fl, a: a.clone(), end: end.clone(), d: end.clone().sub(a).normalize(), dist: a.distanceTo(end), s: 0, v: 18, puffT: 0 });
}
function lob(g, end) {
  const a = beamStart(g, new THREE.Vector3()), big = g === 'thc' || g === 'kbl' || g === 'bdl', gc = GUNS[g].gcol;
  const m = new THREE.Mesh(new THREE.CapsuleGeometry(big ? 0.028 : 0.022, 0.04, 4, 10), new THREE.MeshStandardMaterial({ color: g === 'thc' ? 0x2a3a48 : 0x5e6040, metalness: 0.5, roughness: 0.45, emissive: gc || 0x000000, emissiveIntensity: gc ? 0.6 : 0 }));
  m.castShadow = false; scene.add(m); grenades.push({ g, m, from: a.clone(), end: end.clone(), T: Math.max(0.25, a.distanceTo(end) / 32), t0: S.time, glow: gc });
}
function splash(g, p, direct, rad = 3) {                     // blast damage: full at the centre, none at the edge
  for (const t of targets) { if (t === direct || t.userData.world || t.userData.surface !== 'wood') continue; const d = t.position.distanceTo(p); if (d >= rad) continue;
    const n = Math.round(dmgAt(g, 0, false) * 0.8 * (1 - d / rad)); if (n < 1) continue; if (t.userData.f) { if (!t.userData.f.dead) { dmgPop(n, false); BR.hurt(t.userData.f, n, BR.me, g, false); } continue; } t.userData.hit = 1; dmgPop(n, false); S.dmgLog = (S.dmgLog || []).concat([[g, n, 'splash']]).slice(-50); } }
// every explosive goes through here (rockets, grenades, micro-rockets, firework bombs): boomfx.js draws it
const BOOM = window.__boom = createBoomFX(scene, camera, { ground: groundAt, sun, light: lightGet, free: lightPut, low: () => QUAL === 'low' });
const MAGMA = { mgc: 1 };                                  // guns that throw globs of molten rock: they arc, drip fire, explode and leave cooling lava (magmafx.js)
const LAVA = window.__lava = createMagmaFX(scene, { ground: groundAt, boom: BOOM, light: lightGet, free: lightPut, glow: solarCore, low: () => QUAL === 'low', hit: segHit });
let lavaT = -9;
function magmaShot(g, o, fwd) { const a = beamStart(g, new THREE.Vector3()), spd = 38, gs = 0.5; LAVA.spit(a, fwd);
  for (let i = 0; i < 5; i++) { const d = i ? dirAt(fwd, (3.0 - 1.1 * adsAmt()) * (0.8 + 0.4 * Math.random()), (i - 1) / 4 * 6.283 + 0.785 + (Math.random() - 0.5) * 0.5) : fwd.clone(), sp = spd * (i ? 0.9 + 0.2 * Math.random() : 1) , K = i ? 0.42 : 0.8;   // the big glob goes where you aim, four small ones around it
    LAVA.fire({ o: o.clone(), d, spd: sp, g: 750 * HU * gs, a, r: i ? 0.075 + 0.025 * Math.random() : 0.16, lit: !i, done: (r) => { const p = r.point, n = hitN(r) || (r.ground ? new THREE.Vector3(0, 1, 0) : null), dist = p.distanceTo(camera.position), first = S.time - lavaT > 0.1; if (first) lavaT = S.time;
      blast(p, g, K, { n, quiet: i > 0, snd: null }); if (n) LAVA.splat(p, n, K * 1.15, !!r.ground || !!(r.h && r.h.object.userData.world)); if (first || !i) sfxSplat(dist, BPV.copy(p).applyMatrix4(camera.matrixWorldInverse).x / Math.max(1, dist), i ? 0.6 : 1);
      impact(g, r); if (!i) for (let k = 0; k < 3; k++) if (r.h && !r.h.object.userData.world) impact(g, r); splash(g, p, r.h && r.h.object, i ? 1.6 : 3); } }); } }
// flamethrowers: while the trigger is held a stream of burning fuel pours out of the nozzle (flamefx.js); every fuel tick burns what it touches and sets it alight
const FLAME = { fbe: 1 }, FLM = window.__flame = createFlameFX({ boom: BOOM, ground: groundAt, light: lightGet, free: lightPut, hit: (p, n) => { const r = segHit(p, n); if (r) r.n = hitN(r) || new THREE.Vector3(0, 1, 0); return r; }, low: () => QUAL === 'low', thin: () => adsAmt(), burn: (q) => { if (q.ob && !q.ob.userData.world) flameHurt('fbe', q.ob, 11); } });
let flameHit = null, flameT = -9, flameN = 0;
function flameHurt(g, ob, n) { if (ob.userData.f) { if (ob.userData.f.dead) return; n = Math.round(n * BRK); BR.hurt(ob.userData.f, n, BR.me, g, false); } ob.userData.hit = 1; dmgPop(n, false); S.lastDmg = n; S.hitT = S.time; S.hitCrit = false; S.dmgLog = (S.dmgLog || []).concat([[g, n, 'burn']]).slice(-50); }
function flameShot(g) { flameT = performance.now(); flameN++; const r = flameHit; SHK.a = Math.max(SHK.a, 0.0032); SHK.f = Math.max(SHK.f, 0.5); if (!r) return; const ob = r.h && r.h.object, soft = ob && !ob.userData.world;
  if (flameN % 3 === 0) { if (soft) flameHurt(g, ob, Math.round(26 * (1 - 0.4 * r.dist / 17))); for (const t of targets) if (t !== ob && !t.userData.world && t.userData.surface === 'wood' && t.position.distanceTo(r.point) < 1.1) { flameHurt(g, t, 12); FLM.ignite(t.position.clone(), r.n, t, 0.7); } }
  if (flameN % 2 === 0) FLM.ignite(r.point, r.n, soft ? ob : null, soft ? 1 : 0.8); }
document.addEventListener('visibilitychange', () => { if (document.hidden) { sfxFlame(null); if (FLAME[S.gun]) S.trigger = false; } });   // tabbing away mid-burst must not leave the roar running
const FLv = new THREE.Vector3(), FLo = new THREE.Vector3(), FLd = new THREE.Vector3();
function flameTick(dt) { const g = S.gun, on = !!(g && FLAME[g] && S.trigger && S.ammo[g] > 0 && !S.busy && performance.now() - flameT < 260);
  if (on && dt > 0) { camera.updateMatrixWorld(); camera.getWorldPosition(FLo); camera.getWorldDirection(FLd); if (!S.fp) FLo.addScaledVector(FLd, Math.max(0, FLv.copy(man.position).sub(FLo).dot(FLd))); const r = FLM.feed(beamStart(g, new THREE.Vector3()), FLo, FLd, S.vel || FLv.set(0, 0, 0), dt); flameHit = r; } else if (!on) flameHit = null;
  sfxFlame(on ? g : null); FLM.tick(dt); }
const VOID = { pbl: 1 };                                   // guns that throw a black hole: it drags in everything loose for a second, then goes off as antimatter (voidfx.js)
const VPV = new THREE.Vector3(), VHOLD = new Map();
function voidPull(H, R, k, dt) {                             // range boards tear loose and spiral in, smoke, sparks, shards and sparkles bend toward the hole, and you feel it too
  for (const t of targets) { if (t.userData.world || t.userData.surface !== 'wood' || t.userData.f || H.st !== 'open') continue; let h = VHOLD.get(t); if (h && h.H !== H) continue; const d = (h ? h.p0 : t.position).distanceTo(H.p); if (!h) { if (d > R) continue; h = { H, p0: t.position.clone(), q0: t.quaternion.clone(), s0: t.scale.clone(), u: 0, wait: 0 }; VHOLD.set(t, h); }
    h.u = Math.min(1, h.u + dt * k * 3.4 / (0.5 + d * 0.28)); const e = h.u * h.u * h.u, a = e * 5; VPV.copy(h.p0).sub(H.p).multiplyScalar(1 - e); const c = Math.cos(a), s = Math.sin(a), x = VPV.x * c - VPV.z * s, z = VPV.x * s + VPV.z * c; t.position.set(H.p.x + x, H.p.y + VPV.y, H.p.z + z); t.quaternion.copy(h.q0); t.rotateZ(e * 9); t.rotateX(Math.sin(h.u * 40) * 0.12 * h.u + e * 4); t.scale.copy(h.s0).multiplyScalar(Math.max(0.02, 1 - e * 0.97)); t.scale.y *= 1 + 0.9 * e * (1 - e) * 4; }
  const f = 60 * k * dt; for (const L of [BOOM.parts, BOOM.chunks]) for (const p of L) { const q = p.p || p, w = p.v || null, x = H.p.x - q.x, y = H.p.y - q.y, z = H.p.z - q.z, d = Math.hypot(x, y, z); if (d > R || d < 0.05) continue; const a = f * (1 - d / R) / d; if (w) { w.x += x * a; w.y += y * a; w.z += z * a; } else { p.vx += x * a; p.vy += y * a; p.vz += z * a; } }
  for (const b of LAVA.bits) { const d = b.p.distanceTo(H.p); if (d < R && !(b.stuck && b.r > 0.15)) { b.stuck = 0; b.v.addScaledVector(VPV.copy(H.p).sub(b.p), f * (1 - d / R) / Math.max(d, 0.2)); } }
  if (H.st === 'open') { const x = H.p.x - man.position.x, z = H.p.z - man.position.z, d = Math.hypot(x, z); if (d < R && d > 0.6) { const a = 9 * k * (1 - d / R) * dt / d; S.vel.x += x * a; S.vel.z += z * a; } SHK.a = Math.max(SHK.a, 0.007 * k * Math.max(0, 1 - d / 20)); } }
function voidLet(H) { for (const [t, h] of VHOLD) if (h.H === H) { h.H = null; h.wait = 1.4; t.visible = h.u < 0.6; if (h.u > 0.25) t.scale.setScalar(1e-4); } }
function voidBack(dt) { for (const [t, h] of VHOLD) { if (h.H) continue; h.wait -= dt; if (h.wait < 0.35) { t.visible = true; const u = THREE.MathUtils.clamp(1 - h.wait / 0.35, 0, 1), e = 1 - Math.pow(1 - u, 3); t.position.copy(h.p0); t.quaternion.copy(h.q0); t.scale.copy(h.s0).multiplyScalar(Math.max(0.01, e)); if (u >= 1) VHOLD.delete(t); } } }
const HOLE = window.__void = createVoidFX(scene, { ground: groundAt, boom: BOOM, light: lightGet, free: lightPut, low: () => QUAL === 'low', hit: segHit, pull: voidPull, let: voidLet });
const HITFX = createHitFX(BOOM, () => QUAL === 'low');
const panOf = (p) => BPV.copy(p).applyMatrix4(camera.matrixWorldInverse).x / Math.max(1, p.distanceTo(camera.position));
function voidShot(g, o, fwd) { const a = beamStart(g, new THREE.Vector3()), fly = sfxVoid('fly', 2, 0, 0.55);
  HOLE.fire({ o: o.clone(), d: dirAt(fwd, coneDeg(g) * Math.sqrt(Math.random()), Math.random() * 6.283), spd: 19, a, r: 0.17, R: 0.62, K: 1.35, pullT: 1.15,
    open: (H) => { fly && fly(); sfxVoid('pull', H.p.distanceTo(camera.position), panOf(H.p), 1); },
    done: (H) => { const p = H.p, d = p.distanceTo(camera.position); sfxVoid('blast', d, panOf(p), 1.15); if (d < 26) shakeBlast((1 - d / 26) * 1.5); if (H.r1.h) impact(g, H.r1); const D = H.r1.h && H.r1.h.object; if (brOn()) BR.area(p, 7 * H.K, 130, BR.me, g); for (const t of targets) { const h = VHOLD.get(t); if (h && t !== D && h.p0.distanceTo(p) < 7 * H.K) { const n = Math.round(dmgAt(g, 0, false) * 0.9 * (1 - 0.5 * h.p0.distanceTo(p) / (7 * H.K))); dmgPop(n, false); S.dmgLog = (S.dmgLog || []).concat([[g, n, 'void']]).slice(-50); } } } }); }
const BPV = new THREE.Vector3();
function blast(p, g, K = 1, o = {}) { const d = p.distanceTo(camera.position), pan = BPV.copy(p).applyMatrix4(camera.matrixWorldInverse).x / Math.max(1, d);
  const b = sfxBoom(d, pan, K, o.quiet ? 0.7 : 1); if (b && b.du) music.duck(b.du, b.at); else if (!b && !o.quiet) { if (o.snd) sfx(o.snd); else sfxMyth(g, 'impact'); }   // real layered blast; the old sound only covers the first seconds of loading
  BOOM.blast(p, K, o); const R = 14 + 6 * K; if (d < R) { const kk = (1 - d / R) * Math.min(1.3, 0.5 + 0.5 * K); shakeBlast(kk); PAD.boom(kk); } }
window.__blast = blast; window.__sfxQA = { sfx, sfxGun, sfxBoom };
const BOOMK = (g) => (gunCls(g) === 'launcher' ? 1.35 : MICRO.includes(g) ? 0.85 : 1.05);
const hitN = (R) => (R && R.h && R.h.face ? R.h.face.normal.clone().transformDirection(R.h.object.matrixWorld) : null);
function shakeBlast(k) { SHK.a = Math.min(0.035, SHK.a + 0.03 * k); SHK.f = Math.max(SHK.f, 2.4 * k); }
function puff(p, s0, life) { const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: smokeTex, transparent: true, depthWrite: false, opacity: 0.55 })); sp.position.copy(p); sp.scale.setScalar(s0); scene.add(sp); puffs.push({ sp, s0, life, t: 0 }); }
function stepRockets(dt) { BOOM.tick(dt);
  for (let i = rockets.length - 1; i >= 0; i--) { const R = rockets[i]; R.v = R.k < 1 ? Math.min(150, R.v + dt * 420) : Math.min(70, R.v + dt * 160); R.s = Math.min(R.dist, R.s + R.v * dt);
    R.grp.position.copy(R.a).addScaledVector(R.d, R.s); R.grp.rotateZ(dt * 12); R.fl.scale.setScalar(0.3 + Math.random() * 0.2);
    R.puffT -= dt; if (R.puffT <= 0) { R.puffT = 0.012; puff(R.grp.position.clone().addScaledVector(R.d, -0.3 * (R.k || 1)), 0.12 * (R.k || 1), 0.9); }
    if (R.s >= R.dist) { scene.remove(R.grp); rockets.splice(i, 1); blast(R.end, R.g, BOOMK(R.g), { n: hitN(R.res), snd: R.k < 1 ? null : 'boom' }); if (R.res) { impact(R.g, R.res); splash(R.g, R.end, R.res.h && R.res.h.object, R.k < 1 ? 3 : 4.5); } } }
  for (let i = puffs.length - 1; i >= 0; i--) { const P = puffs[i]; P.t += dt; const u = P.t / P.life; P.sp.scale.setScalar(P.s0 * (1 + u * 4)); P.sp.material.opacity = 0.55 * (1 - u); P.sp.position.y += dt * 0.3;
    if (u >= 1) { scene.remove(P.sp); P.sp.material.dispose(); puffs.splice(i, 1); } }
}
function tickBeams(dt) {
  for (let i = beams.length - 1; i >= 0; i--) { const b = beams[i]; b.t += dt; const k = Math.max(0, 1 - b.t / b.life);
    b.parts.forEach((m, j) => { m.material.opacity = [1, 0.75, 0.22][j] * k; const r = [0.35, 1, 3][j] * b.w * (0.4 + 0.6 * k); m.scale.x = m.scale.y = r; });
    if (b.t >= b.life) { b.parts.forEach((m) => { m.removeFromParent(); m.material.dispose(); }); beams.splice(i, 1); } }
}
function shot(g) { shot0(g); PAD.shot(gunCls(g), !!FLAME[g]); if (window.__shotHook) window.__shotHook(g); if (brOn()) { BR.myShot(); if (BR.net) BR.net.fired(g); } }
function shot0(g) { if (LFX[g]) LFX[g].surge = 0.9; if (FLAME[g]) { S.ammo[g]--; hud(); return flameShot(g); } fireBurst(g);
  const cfg = GUNS[g]; S.ammo[g]--; hud();
  muzzle(g, v1); flash.position.copy(v1); flash.scale.setScalar(cfg.flash); flash.material.color.set(cfg.fcol || (cfg.purple ? 0xb070ff : 0xffffff)); flash.visible = !S.fp;   // first person: the viewmodel draws its own flash
  flashLight.position.copy(v1); flashLight.color.set(cfg.fcol || (cfg.purple ? 0x9a50ff : 0xffb060)); flashLight.intensity = 25 * cfg.flash; flashT = cfg.purple || cfg.energy ? 0.12 : 0.05;
  flash.visible = false; flashLight.intensity = 0; gfxShot(g);
  sfxGun(g, gunCls(g), sciOf(g)); shakeShot(g); if (EJECT_EVERY(g)) casing(g);
  // Apex-style shot: from the eye through the crosshair, inside the current spread cone, flown as a real projectile
  camera.updateMatrixWorld(); const o = camera.getWorldPosition(new THREE.Vector3()), fwd = camera.getWorldDirection(new THREE.Vector3());
  const cl = gunCls(g), B = BAL[cl] || BAL.ar, shotgun = cl === 'pump' || g === 'shotgun' || g === 'defender';
  if (cfg.beam) {                                            // lasers stay hitscan
    ray.set(o, dirAt(fwd, coneDeg(g) * Math.sqrt(Math.random()), Math.random() * 6.283)); const h = ray.intersectObjects(targets, false)[0];
    beam(g, h ? h.point.clone() : ray.ray.at(80, new THREE.Vector3())); if (h) impact(g, { h, point: h.point }); return; }
  if (g === 'trusted') return;
  if (MAGMA[g]) return magmaShot(g, o, fwd);
  if (VOID[g]) return voidShot(g, o, fwd);
  const n = shotgun ? 9 : 1, R = [];                         // shotguns: fixed pattern (centre + ring of 8), tighter in ADS
  for (let i = 0; i < n; i++) { const d = shotgun ? dirAt(fwd, i ? 3.2 - 1.0 * adsAmt() : 0, (i - 1) / 8 * 6.283) : dirAt(fwd, coneDeg(g) * Math.sqrt(Math.random()), Math.random() * 6.283);
    R.push(flight(o, d, B[0] * HU, B[1])); }
  if (SOLAR[g]) { const a0 = beamStart(g, new THREE.Vector3()); for (const r of R) { solarBomb(g, a0, r); waitT(r.t * 2.2).then(() => impact(g, r)); } return; }
  const n0 = tracers.length; projectile(g, R[0].point.clone());
  if (shotgun) tracers.slice(n0).forEach((t, i) => { const q = R[i % R.length]; t.d.copy(q.point).sub(t.a); t.dist = t.d.length(); t.d.normalize(); });   // one streak per real pellet, muzzle -> where that pellet lands
  for (const t of tracers.slice(n0)) t.spd = t.dist / Math.max(R[0].t, 1 / 90);   // streak flies at the bullet's real speed
  if (GL_IDS.includes(g)) { const K = grenades[grenades.length - 1]; if (K && K.g === g) K.res = R[0]; }
  else if (MICRO.includes(g) || cl === 'launcher') { const K = rockets[rockets.length - 1]; if (K && K.g === g) { K.res = R[0]; if (K.k < 1) K.v = 55; } }   // the rocket carries its damage and detonates on arrival
  else if (!GL_IDS.includes(g) && cl !== 'launcher') for (const r of R) waitT(r.t).then(() => impact(g, r));
}
const cellMat = new THREE.MeshStandardMaterial({ color: 0x30383c, emissive: 0x30e0d0, emissiveIntensity: 0.8, metalness: 0.6, roughness: 0.4 });
// All-Trusted: a real lobbed round (arc to the crosshair point), detonation = fireball sprite + light + debris + delayed boom
const grenades = [], booms = [];
function grenade() {
  ray.setFromCamera(new THREE.Vector2(0, 0), camera); const h = ray.intersectObjects(targets, false)[0]; beamStart('trusted', v1);
  const end = h ? h.point.clone() : camera.getWorldPosition(new THREE.Vector3()).add(camera.getWorldDirection(new THREE.Vector3()).multiplyScalar(30));
  const m = new THREE.Mesh(new THREE.CapsuleGeometry(0.02, 0.03, 4, 8), new THREE.MeshStandardMaterial({ color: 0x5e6040, metalness: 0.4, roughness: 0.5 })); m.castShadow = false; scene.add(m);
  if (h && !h.object.userData.world) h.object.userData.hit = 1;
  grenades.push({ g: 'trusted', m, from: v1.clone(), end, T: Math.max(0.2, v1.distanceTo(end) / 40), t0: S.time }); if (window.__shotHook) window.__shotHook('trusted');
}
function stepGrenades(dt) {
  for (let i = grenades.length - 1; i >= 0; i--) { const g = grenades[i], u = Math.min((S.time - g.t0) / g.T, 1);
    g.m.position.lerpVectors(g.from, g.end, u); g.m.position.y += Math.sin(u * Math.PI) * g.T * 1.2; g.m.rotation.x += dt * 20;
    if (u >= 1) { scene.remove(g.m); grenades.splice(i, 1); blast(g.end, g.g, BOOMK(g.g), { n: hitN(g.res), snd: 'boom', tint: g.glow && !fireHue(g.glow) ? 1 : 0 }); if (g.res) { impact(g.g, g.res); splash(g.g, g.end, g.res.h && g.res.h.object, 4); } } }
  for (let i = booms.length - 1; i >= 0; i--) { const b = booms[i]; b.t += dt; b.fb.scale.setScalar((1.6 + 7 * Math.sqrt(b.t)) * (b.size || 1)); b.fb.material.opacity = Math.max(0, 1 - b.t * 1.8); b.L.intensity = 400 * Math.max(0, 1 - b.t * 2.5);
    if (b.t > 0.6) { scene.remove(b.fb); b.fb.material.dispose(); lightPut(b.L); booms.splice(i, 1); } }
}
window.__targets = targets; window.__GRIPF = (s) => (s === 'Left' ? GRIPS.pistol.F : RIGHT_FINGERS).Thumb.map((q) => new THREE.Quaternion(...q)); window.__GRIPT = GRIP; window.__HOLDT = HOLDT; window.__shots = { rockets, grenades, beams, solars, tracers, muzzle, GFX };
const NOEJ = ['srk', 'shotgun', 'sniper', 'pistol', 'defender', 'reissue', 'trusted'];
function EJECT_EVERY(g) { const cl = gunCls(g), c = GUNS[g]; return !NOEJ.includes(g) && !c.energy && !c.beam && !c.pistolClass && !['pump', 'launcher', 'hcannon', 'fusion', 'sniper'].includes(cl); }
// guns whose design is sci-fi (energy / plasma / void / laser / arc) but have no energy flag: real shot + sci-fi layer
const SCIFI = new Set(['bfb', 'dio', 'anr', 'atm', 'dom', 'hns', 'lzb', 'mam', 'pat', 'tok', 'tgm', 'sam', 'rew', 'prd', 'pdw', 'ptl', 'pkp', 'otb', 'nob', 'mtd', 'mgm', 'lkc', 'lbt', 'kgp', 'gdn', 'fou', 'fcb', 'ddo', 'dgm', 'cnb', 'brb', 'ana', 'asr', 'sgf', 'stn', 'abd', 'azz', 'bel', 'bls', 'cel', 'hpt', 'lcf', 'pkh']);
// sound family: sci-fi when the gun is an energy weapon, hand-listed, or its name says so; a glow colour alone doesn't make a gun sci-fi
const SCI_RX = /energy|laser|plasma|pulse rifle|fusion|\brail|\bion\b|\barc\b|beam|photon|tesla|coil|sci-?fi|void|blaster|anti-matter|antimatter|particle|quantum|gauss|emitter/i;
function sciOf(g) { const c = GUNS[g] || {}; return !!(c.energy || c.beam || c.purple || SCIFI.has(g) || SCI_RX.test(c.label || '')); }
window.__sciOf = sciOf;
function gfxShot(g) {
  const cfg = GUNS[g], cl = gunCls(g), dir = camera.getWorldDirection(new THREE.Vector3()), en = isEnergy(g), col = shotCol(g), myth = TIER[g] === 'mythic', pump = cl === 'pump' || g === 'shotgun' || g === 'defender', heavy = pump || ['sniper', 'marksman', 'hcannon', 'launcher', 'lmg'].includes(cl) || g === 'amr';
  const k = THREE.MathUtils.clamp((cfg.flash || 0.4) * 0.18, 0.062, 0.092) * (heavy ? 1.3 : 1), rk = cl === 'launcher' || GL_IDS.includes(g) || SOLAR[g] || g === 'trusted' || MICRO.includes(g) || !!MAGMA[g] || !!VOID[g];
  const o = { k, col, energy: en, big: heavy, brake: ['sniper', 'marksman'].includes(cl) || g === 'amr', sparks: (pump ? 9 : 5) + (myth ? 4 : 0), ads: S.fp ? adsAmt() : 0, sparkCol: col || 0xffb050, needles: pump ? 7 : cl === 'fusion' ? 5 : 1, fan: cl === 'fusion' ? 0.14 : 0.26, noNeedle: rk || !!cfg.beam, nlen: heavy ? 0.5 : 0.38, nw: heavy ? 0.0036 : 0.0028 };
  if (S.fp && fp && fp.vb[g + '_muzzle']) { const mb = fp.vb[g + '_muzzle'], vp = mb.getWorldPosition(new THREE.Vector3()), vd = fp.vmCam.getWorldPosition(new THREE.Vector3()).addScaledVector(fp.vmCam.getWorldDirection(new THREE.Vector3()), 18).sub(vp).normalize(); GFX.muzzle(fp.vmScene, vp, vd, { ...o, k: k * (1 - 0.55 * o.ads), fp: 1, at: (v) => mb.getWorldPosition(v) }); }
  else { const mb = bones[g + '_muzzle']; muzzle(g, v1); GFX.muzzle(scene, v1.clone(), dir, { ...o, k: k * 1.5, nlen: o.nlen * 2, nw: o.nw * 1.6, at: (v) => mb.getWorldPosition(v) }); }
  const wp = beamStart(g, new THREE.Vector3());
  GFX.smoke(scene, wp, dir, { k: k * 1.5, n: heavy ? 5 : 3, op: en ? 0.2 : 0.32, col: en ? new THREE.Color(col).lerp(new THREE.Color(0xe8e8f0), 0.72).getHex() : 0xd8d6d0 });
  S.heat = Math.min(6, (S.heat || 0) + 1); S.heatT = S.time;
}
function casing(g) {
  const b = bones[g + '_root']; if (!b) return; b.getWorldPosition(v1); b.getWorldQuaternion(q1);
  if (!GUNS[g].energy) { const cl = gunCls(g), kind = g === 'shotgun' || g === 'defender' || cl === 'pump' ? 'shell' : ['sniper', 'marksman', 'battle', 'lmg', 'hcannon'].includes(cl) || g === 'amr' ? 'big' : GUNS[g].pistolClass || g === 'pistol' || cl === 'sidearm' || cl === 'smg' ? 'pistol' : 'rifle';
    const right = new THREE.Vector3(1, 0, 0).applyQuaternion(camera.quaternion), up = new THREE.Vector3(0, 1, 0), back = camera.getWorldDirection(new THREE.Vector3()).negate();
    const p = S.fp ? camera.getWorldPosition(new THREE.Vector3()).addScaledVector(right, 0.2).addScaledVector(back, -0.55).addScaledVector(up, -0.14) : v1.clone().add(v2.set(0, 0.05, 0));
    GFX.shell(scene, p, S.fp ? right : new THREE.Vector3(-1, 0, 0).applyQuaternion(man.quaternion), up, back, kind, { ...(S.fp ? { pow: 0.8 } : {}), onBounce: (n, v) => { if (n <= 2 && v > 0.6) sfxWorld(kind === 'shell' ? 'cas_s' : Math.random() < 0.5 ? 'cas_a' : 'cas_b', S.fp ? 1.5 : 3, kind === 'big' ? 0.85 : kind === 'pistol' ? 1.15 : 1); } }); if (GUNS[g].belt) GFX.shell(scene, p.clone().addScaledVector(up, -0.03), S.fp ? right : new THREE.Vector3(-1, 0, 0).applyQuaternion(man.quaternion), up, back, 'link', { pow: S.fp ? 0.5 : 0.7, life: 3 }); return; }   // belt guns also drop the empty link
  const m = new THREE.Mesh(caseGeo, g === 'shotgun' || g === 'defender' ? new THREE.MeshStandardMaterial({ color: g === 'defender' ? 0x203a70 : 0xa02018, roughness: 0.5 }) : GUNS[g].energy ? cellMat : caseMat); m.position.copy(v1).add(v2.set(0, 0.05, 0));
  if (g === 'shotgun' || g === 'defender') m.scale.set(2.2, 2, 2.2); if (g === 'reissue') m.scale.set(1.25, 1.6, 1.25); if (GUNS[g].energy) m.scale.set(1.5, 1.3, 1.5); m.castShadow = false; scene.add(m);
  const side = new THREE.Vector3(-1, 0, 0).applyQuaternion(man.quaternion);
  casings.push({ m, v: side.multiplyScalar(1.6 + Math.random()).add(v2.set(0, 2 + Math.random(), 0)), w: new THREE.Vector3(Math.random() * 20, Math.random() * 20, 0), t: 0 });
}
const SPK = { g: new THREE.SphereGeometry(0.012, 4, 4), m: {} };
function spark(p, n, col) {
  const c = typeof col === 'number' ? col : col ? 0xc080ff : 0xffc060, m = new THREE.Mesh(SPK.g, SPK.m[c] ??= new THREE.MeshBasicMaterial({ color: c, toneMapped: false }));   // shared geometry + per-colour material (was 2 GPU allocations per spark, never freed)
  m.position.copy(p); scene.add(m); sparks.push({ m, v: n.clone().multiplyScalar(2 + Math.random() * 3).add(new THREE.Vector3(Math.random() - 0.5, Math.random(), Math.random() - 0.5).multiplyScalar(2)), t: 0 });
}
// procedural audio: layered per-gun recipes live in sfx.js
let AC = null;
function sfx(k) { SFXP(k); }

// ---------------------------------------------------------------- input
const keys = {};
// melee: a left-handed punch with the gun still in the right hand, or a boot when your feet are off the ground. Works walking, sprinting, sliding, in the range and in a match.
const MEL = { punch: { T: 0.58, hit: 0.17, reach: 2.3, dmg: 35, push: 3.5 }, kick: { T: 0.72, hit: 0.2, reach: 2.8, dmg: 50, push: 8 } };
function melee() { if (S.dead || S.fullAct || menuOn() || INS.on || S.mantle || S.climbing || (S.act && !(brOn() && BR.use)) || S.time < (S.melT || 0) || (S.busy && S.reloadKind === null) || !S.gun) return false; if (brOn() && (BR.air() || BR.phase !== 'live' || BR.me.down)) return false;
  const k = S.airborne && !S.wr ? 'kick' : 'punch', M = MEL[k]; if (brOn()) BR.stopUse(); S.act = { k, t: 0, T: M.T, hit: false, n: S.punchN = (S.punchN || 0) + 1 }; S.melT = S.time + M.T; S.ads = false; S.trigger = false; S.noSprint = performance.now() / 1000 + 0.35; sfxBR('swing', { rate: k === 'kick' ? 0.82 : 1 });
  const q = meleeAim(M.reach + 1.4); if (q && q.d > 1.1) { const f = Math.min(4.5, (q.d - 0.9) * 5); S.vel.x += q.x * f; S.vel.z += q.z * f; } if (brOn()) BR.acted(k); return true; }
// what the swing connects with: a fighter in front (forgiving cone), else whatever the crosshair touches
function meleeAim(reach) { if (!brOn()) return null; let b = null, bd = reach; for (const e of BR.E) { if (e.me || e.dead || e.st !== 'play' || BR.ally(e, BR.me)) continue; const x = e.pos.x - man.position.x, z = e.pos.z - man.position.z, d = Math.hypot(x, z), y = e.pos.y - man.position.y; if (d > bd || Math.abs(y) > 1.9) continue; const dt = (x * Math.sin(S.yaw) + z * Math.cos(S.yaw)) / Math.max(0.01, d); if (dt < 0.72 && d > 0.6) continue; const c0 = camera.position, see = (h) => { const v = new THREE.Vector3(e.pos.x, e.pos.y + h, e.pos.z).sub(c0), l = v.length(), w = CITY.cast(c0.clone(), v.divideScalar(l), 0.03, l); return !w || w.t > l - 0.35; }; if (!see(1.3) && !see(0.8) && !see(1.65)) continue; b = e; bd = d; } return b ? { e: b, d: bd, x: (b.pos.x - man.position.x) / Math.max(0.01, bd), z: (b.pos.z - man.position.z) / Math.max(0.01, bd) } : null; }
function meleeHit(A) { const M = MEL[A.k], q = meleeAim(M.reach), o = camera.getWorldPosition(new THREE.Vector3()), f = camera.getWorldDirection(new THREE.Vector3()); if (q) { const p = q.e.pos.clone(); p.y += 1.25; HITFX(p, f.clone().negate(), 'metal', { k: 0.8, dist: q.d, energy: false, col: 0, q: 0.6 }); BR.hurt(q.e, M.dmg, BR.me, A.k, false); BR.shove(q.e, f.x * M.push, f.z * M.push); dmgPop(M.dmg, false); S.hitT = S.time; S.hitCrit = false; sfxBR(A.k); SHK.a = Math.min(0.03, SHK.a + 0.016); SHK.f = 2; PAD.pulse(0.9, 0.5, 130); return; }
  const rc = new THREE.Raycaster(o, f, 0, M.reach), h = rc.intersectObjects(targets, true)[0]; if (!h) return; const t = h.object, n = h.face ? h.face.normal.clone().transformDirection(t.matrixWorld) : f.clone().negate(); HITFX(h.point, n, t.userData.surface || 'concrete', { k: 0.7, dist: h.distance, energy: false, col: 0, q: 0.5 }); SHK.a = Math.min(0.03, SHK.a + 0.012); PAD.pulse(0.7, 0.4, 110); if (!t.userData.world && 'hit' in t.userData) { t.userData.hit = 1; dmgPop(M.dmg, false); S.hitT = S.time; S.hitCrit = false; } sfxBR(t.userData.world ? 'thud' : A.k); }
function actTick(dt) { const A = S.act; if (S.pz && (!A || !A.pz)) { S.pz.paused = false; S.pz = null; } if (!A) return; if (S.dead || S.fullAct) { S.act = null; return; } if (A.k === 'down') { S.noSprint = performance.now() / 1000 + 0.2; S.sprint = false; S.ads = false; } A.t += dt; const M = MEL[A.k]; if (A.k !== 'down') { if (S.busy && S.reloadKind) { S.reloadT += dt; S.frz = (S.frz || 0) + dt; for (const t of S.timers) t[0] += dt; if (S.upperAct) { S.upperAct.paused = true; A.pz = S.pz = S.upperAct; } } if (M && !A.hit && A.t >= M.hit) { A.hit = true; meleeHit(A); } } if (A.t >= A.T) { if (A.pz) A.pz.paused = false; if (S.act === A) S.act = null; } }
function crouchTap() { if (S.wr) { const n = S.wr.n; endWall(); S.wrC = null; S.vel.x += n.x * 1.5; S.vel.z += n.z * 1.5; } else if (S.fly) airDash(); else if (S.move === 'slide') { S.move = 'normal'; S.crouch = false; } else if (!S.airborne && hsp() >= MV.slideMin * 0.97) startSlide(); else if (S.move === 'normal' && !S.airborne) S.crouch = !S.crouch; }
function padOwn(hit, B) { if (!brOn()) return false; if (hit(B.BACK)) BR.hud.toggleMap(); const m = BR.me; if (!m || m.dead || m.down || m.st !== 'play' || BR.phase !== 'live') return true; if (hit(B.X)) { if (BR.near) BR.pick(); else reload(); } if (hit(B.Y) || hit(B.LB)) BR.step(1); if (hit(B.RB)) BR.throw(); if (hit(B.UP) && !S.ads) BR.heal('cell'); if (hit(B.DOWN) && !S.ads) BR.heal('med'); if (hit(B.LEFT)) BR.heal('kit'); if (hit(B.RIGHT)) brPing(); if (hit(B.R3)) melee(); if (S.ads) { if (hit(B.UP)) zoomStep(1); if (hit(B.DOWN)) zoomStep(-1); } return true; }
const wake = () => { if (AC && AC.state === 'suspended') AC.resume().catch(() => {}); };      // a controller press may not start sound in every browser; the first click or key does
for (const t of ['mousedown', 'keydown']) addEventListener(t, wake, true);
const gunStep = (n) => { if (ORDER.length) equip(ORDER[(ORDER.indexOf(S.loadWant || S.want || S.gun) + n + ORDER.length * 2) % ORDER.length]); };
PAD = window.__pad = createPad({ S, keys, toast: (t) => toast(t), hud: () => hud(), lurch, jump: () => { if (brOn() && BR.air()) BR.jump(); else if (!brOn() || !S.dead) jump(); }, fire, reload, die: () => { if (!brOn()) die(); }, setAds, zoom: zoomStep, gun: gunStep, own: padOwn, start: () => MENU && MENU.pause(), crouch: crouchTap, lookK, over: () => _xhOver, hero: () => HERO && HERO.next(),
  audio: () => { if (!AC) { AC = audioStart(); music.start(AC); } wake(); }, melee: () => melee(), inspect: () => { if (S.fp && fp) fp.inspect(); }, blocked: () => menuOn() || INS.on || !!(DBG.on && DBG.cam), unsprint: () => { S.noSprint = performance.now() / 1000 + 0.25; S.sprint = false; },
  look: (yaw, pit) => { S.yaw += yaw; S.pitch = THREE.MathUtils.clamp(S.pitch + pit, -PMAX, PMAX); } });
SFXHOOK.f = (k) => PAD.tick(k);
const SET = window.__set = { sens: 1, adsSens: 1, invert: false, fov: 0, vol: 1, hud: 1, film: true, keymap: {} }; try { Object.assign(SET, JSON.parse(localStorage.getItem('mr_set') || '{}')); } catch (_) {}
const keyOf = (c) => SET.keymap[c] || c;
// battle royale keys. true = the key is used up here (the range's weapon list, test and music keys are off during a match)
function brKey(e, k) { const play = BR.me && BR.me.st === 'play' && !BR.me.dead && BR.phase === 'live', one = !e.repeat; if (k === 'KeyM' && one) { BR.hud.toggleMap(); return true; } if (k === 'Tab') { e.preventDefault(); if (one) BR.hud.toggleMap(); return true; }
  if (k === 'Space') { e.preventDefault(); if (BR.air()) { if (one) BR.jump(); return true; } return !play; } if (!play || BR.me.down) return true;
  if (one) switch (k) { case 'Digit1': BR.sel(0); return true; case 'Digit2': BR.sel(1); return true; case 'Digit3': BR.heal('cell'); return true; case 'Digit4': BR.heal('med'); return true; case 'Digit5': BR.heal('kit'); return true; case 'KeyH': BR.bestHeal(); return true; case 'KeyE': BR.pick(); return true; case 'KeyG': BR.nadeHold(); return true; case 'KeyQ': brPing(); return true; case 'KeyV': melee(); return true; }
  return !(k === 'KeyR' || k === 'KeyC' || k === 'ControlLeft' || k === 'ShiftLeft' || k === 'KeyF' || k === 'KeyV'); }
function brPing() { const o = camera.getWorldPosition(new THREE.Vector3()), d = camera.getWorldDirection(new THREE.Vector3()), h = CITY.cast(o, d, 0.5, 900); if (!h) return; const p = o.addScaledVector(d, h.t); BR.hud.ping(p); sfx('click'); }
addEventListener('keydown', (e) => { if (!mixer || (e.target && e.target.tagName === 'INPUT')) return; const kc = keyOf(e.code); if (menuOn()) return;   // still loading
  const fresh = !keys[kc]; keys[kc] = true; if (fresh && (kc === 'KeyW' || kc === 'KeyA' || kc === 'KeyS' || kc === 'KeyD')) lurch();
  if (brOn() && brKey(e, kc)) return;
  if (kc.startsWith('Digit') || kc === 'Minus') { const i = kc === 'Minus' ? 10 : (+kc.slice(5) + 9) % 10; if (ORDER[i]) equip(ORDER[i]); }
  if (kc === 'KeyR') { if (S.dead) die(); else reload(); }
  if ((kc === 'KeyC' || kc === 'ControlLeft') && !S.dead && !e.repeat) crouchTap();
  if (kc === 'ShiftLeft' && !e.repeat && S.fly && !INS.on) airDash();
  if (kc === 'Space' && !INS.on) { e.preventDefault(); if (!S.dead && !e.repeat) jump(); }
  if (kc === 'KeyH' && !S.dead) { sfx('drop'); playFull('mx_hit_react', { fade: 0.06 }); }
  if (kc === 'KeyK') die();
  if (kc === 'KeyB' && HERO && !e.repeat) HERO.next();
  if (kc === 'KeyG') setQuality(QN[(QN.indexOf(QUAL) + 1) % 3]);
  if (kc === 'KeyL') { const o = [60, 90, 120, 0, 30]; LIM = o[(o.indexOf(LIM) + 1) % o.length]; try { localStorage.setItem('mr_fps', LIM); } catch (_) {} toast(LIM ? 'FRAME LIMIT ' + LIM : 'FRAME LIMIT OFF'); hud(); }
  if (kc === 'KeyM' && !e.repeat) toast(music.toggle()); if (kc === 'Comma' || kc === 'Period') toast(music.nudge(kc === 'Comma' ? -0.1 : 0.1));
  if (kc === 'KeyV' && !e.repeat) melee();
  if (kc === 'KeyF' && S.fp && fp) fp.inspect();
  if (kc === 'KeyQ') equip(ORDER[(ORDER.indexOf(S.loadWant || S.want || S.gun) + ORDER.length - 1) % ORDER.length]);
  if (kc === 'KeyE') equip(ORDER[(ORDER.indexOf(S.loadWant || S.want || S.gun) + 1) % ORDER.length]);
});
addEventListener('keyup', (e) => { const k = keyOf(e.code); keys[k] = false; if (k === 'KeyG' && brOn()) BR.nadeGo(); });
canvas.addEventListener('mousedown', (e) => { if (e.button === 3 || e.button === 4) { e.preventDefault(); if (document.pointerLockElement) melee(); return; }
  if (INS.on || menuOn()) return;
  if (!AC) { AC = audioStart(); music.start(AC); }
  if (document.pointerLockElement !== canvas) { try { const p = canvas.requestPointerLock(); if (p && p.catch) p.catch(() => {}); } catch (_) {} return; }
  if (e.button === 0) { S.trigger = true; fire(); }
  if (e.button === 2) setAds(true);
});
addEventListener('mouseup', (e) => { if (e.button === 0) S.trigger = false; if (e.button === 2) setAds(false); });
canvas.addEventListener('contextmenu', (e) => e.preventDefault());
addEventListener('mousemove', (e) => { if (document.pointerLockElement !== canvas) return; if (menuOn()) return; const ms = 0.0022 * lookK() * SET.sens * (S.ads ? SET.adsSens : 1); S.yaw -= e.movementX * ms; S.pitch = THREE.MathUtils.clamp(S.pitch - e.movementY * ms * (SET.invert ? -1 : 1), -PMAX, PMAX); });
// zoomed views turn slower by the same factor the picture is magnified, so a flick covers the same distance on screen at every zoom level
function lookK() { return S.ads ? Math.min(1, Math.tan(camera.fov * Math.PI / 360) / Math.tan((S.fp ? 72 : 55) * Math.PI / 360)) : 1; }
S.zoomLv = {}; let zoomEl = null, zoomTo = 0;
function zoomStep(d) { const n = THREE.MathUtils.clamp((S.zoomLv[S.gun] || 0) + d, 0, ZLV.length - 1); if (n === (S.zoomLv[S.gun] || 0)) return; S.zoomLv[S.gun] = n; sfx('cloth');
  if (!zoomEl) { zoomEl = document.createElement('div'); zoomEl.style.cssText = 'position:fixed;left:50%;bottom:16%;transform:translateX(-50%);z-index:6;font:600 15px monospace;color:#fff;background:rgba(0,0,0,.45);padding:4px 10px;border-radius:4px;transition:opacity .25s;pointer-events:none'; document.body.appendChild(zoomEl); }
  zoomEl.textContent = 'ZOOM ' + ((S.fp ? FP_TUNING[S.gun].zoom : 1.4) * ZLV[n]).toFixed(1) + 'x'; zoomEl.style.opacity = 1; clearTimeout(zoomTo); zoomTo = setTimeout(() => { zoomEl.style.opacity = 0; }, 900); }
addEventListener('wheel', (e) => menuOn() || (brOn() && !S.ads) ? (brOn() && !menuOn() && BR.me && BR.me.st === 'play' && BR.step(1)) : !INS.on && (S.ads && S.gun) ? zoomStep(e.deltaY < 0 ? 1 : -1) : !INS.on && equip(ORDER[(ORDER.indexOf(S.loadWant || S.want || S.gun) + (e.deltaY > 0 ? 1 : ORDER.length - 1)) % ORDER.length]));

let toastEl = null, toastT = 0;
function toast(t) { if (!toastEl) { toastEl = document.createElement('div'); toastEl.style.cssText = 'position:fixed;left:50%;top:24px;transform:translateX(-50%);background:#000b;padding:7px 14px;border-radius:6px;font-size:15px;pointer-events:none;transition:opacity .25s'; document.body.append(toastEl); } toastEl.textContent = t; toastEl.style.opacity = 1; clearTimeout(toastT); toastT = setTimeout(() => { toastEl.style.opacity = 0; }, 1300); }
window.__music = music;
let hudA = '', hudB = null;
function hud() {
  if (!S.gun) return; const c = GUNS[S.gun];
  const h = `<b>${c.label}</b><span>${S.ammo[S.gun]} / ${c.mag}${S.loadWant ? ' · loading ' + GUNS[S.loadWant].label.split(' — ')[0] : ''}</span><div class=k>${PAD && PAD.on ? PAD.help() + ' · graphics: ' + QUAL : `M: ambient sound on/off · , . ambient volume · I: animation inspector · 1-9 0 - / Q E / wheel: weapon (wheel while aiming: zoom level) · LMB fire${c.auto ? ' (hold)' : ''} · RMB aim · R reload · WASD move · Shift sprint (any direction) · C crouch / slide while sprinting · Space jump · Space again in the air: FLY (hold = fly while held, tap = on / off, floats when empty, lands = refill) · C or Shift while flying: AIR DASH in the direction you move (burns half the jet meter) · jump at a wall while running along it: WALL RUN (Space = jump off, C = drop) · Space while climbing: wall bounce · new direction right after a jump: lurch · jump at the top of a mantle: superglide · jump into a ledge + W: mantle · W into a wall in the air: climb · H hit · K die/get up · V melee (in the air: kick) · F inspect · F2 developer tools · G graphics: ${QUAL} · L frame limit: ${LIM || 'off'}`}</div>`;
  if (h !== hudA || !hudB || !hudB.isConnected) { hudA = h; hudEl.innerHTML = h + '<div class=k></div>'; hudB = hudEl.lastChild; }   // only touch the page when the text really changed
  const d = `arms: ${S.upperAct ? S.upperAct.getClip().name.replace('_up', '') : ''} | ${S.vel.length().toFixed(1)} m/s`; if (hudB.textContent !== d) hudB.textContent = d;
}

// ---------------------------------------------------------------- loop
const clock = new THREE.Clock(); let hudT = 0;
const camPos = new THREE.Vector3(), camLook = new THREE.Vector3();
let HERO = null, lastDt = 0; const EXPO = 1.0;
const heroTick = (dt) => { if (HERO) HERO.update(dt, man.visible, S.time); };
const draw = () => { heroTick(lastDt); if (DBG.on) return DBG.draw(); if (!POST || window.__noR) return renderer.render(scene, camera); POST.begin(); renderer.render(scene, camera); POST.ao(camera, S.fp && fp && !window.__cam); };
const drawEnd = () => { if (POST && !DBG.on && !window.__noR) POST.end(); };
// nobody playing = no reason to run flat out: 30 frames a second on the "click to play" screen, 15 when another window is in front
let rafT = 0, rafP = 16.7, rafK = 0, skipN = 1, lastIn = 0, gapF = 0; for (const t of ['keydown', 'mousedown', 'mousemove', 'wheel', 'touchstart']) addEventListener(t, () => { lastIn = performance.now(); }, { passive: true, capture: true });
function frameGap(now) { const lim = LIM ? 1000 / LIM : 0; if (window.__full || DBG.on || INS.on || PAD.on || brOn() || document.pointerLockElement === canvas) return gapF = lim; return gapF = Math.max(lim, !document.hasFocus() ? 1000 / 15 : now - lastIn > 3000 ? 1000 / 30 : 0); }
const STEPS = [1, 0.8, 0.7, 0.62, 0.56, 0.5, 0.45];   // the first step is a real one: rebuilding the picture costs ~1.5 ms, so 0.9 would save nothing
function frame() {
  requestAnimationFrame(frame);
  { const now = performance.now(), d = now - rafT; rafT = now; if (d > 2 && d < 100) rafP += (d - rafP) * 0.04; const iv = frameGap(now); { const w = iv / rafP; if (!iv) skipN = 1; else if (Math.abs(w - skipN) > 0.7) skipN = Math.max(1, Math.round(w)); }   // every 2nd / 3rd ... screen refresh, so a limit never stutters
    if (skipN > 1 && !window.__hold && !window.__pause) { if (++rafK < skipN) return; rafK = 0; } }
  if (window.__hold || window.__pause) { clock.getDelta(); return; }        // test harness drives step() instead (__pause keeps the per-gun hold, __hold overrides it)
  if (brOn() && BR.paused && !BR.net) { clock.getDelta(); return; }
  const dt = clock.getDelta(), t0 = performance.now();
  if (DBG.on && !INS.on) { const d = DBG.time(dt); if (d >= 0) { step(d); lfxTick(t0 / 1000, d); tfxTick(t0 / 1000, d); fireTick(t0 / 1000, d); movTick(t0 / 1000, d); slotTick(); } else { if (CITY && DBG.cam) { CITY.tick(DBG.cam, S.time); if (ISL) ISL.tick(DBG.cam, man.position); } draw(); if (S.fp && window.__fp) DBG.drawFP(); } DBG.tick(performance.now() - t0); return; }   // developer tools: slow motion, pause, free camera
  step(Math.min(dt, 0.05)); lfxTick(performance.now() / 1000, Math.min(dt, 0.05)); tfxTick(performance.now() / 1000, Math.min(dt, 0.05)); fireTick(performance.now() / 1000, Math.min(dt, 0.05)); movTick(performance.now() / 1000, Math.min(dt, 0.05)); slotTick();
  // dynamic resolution: if frames run long, drop the render scale (down to 0.7) and creep back up when there is headroom
  DYN.cpu = DYN.cpu * 0.95 + (performance.now() - t0) * 0.05;
  const tgt = Math.max(16.7, LIM ? skipN * rafP : 0);
  if (!HQ && dt < 0.25 && !STREAM && gapF <= (LIM ? 1000 / LIM : 0) + 0.1 && performance.now() > DYN.skip) { DYN.ft = DYN.ft * 0.95 + dt * 1000 * 0.05; if (++DYN.n > 30) { const pr = rScale(), k = STEPS.reduce((b, v, i) => Math.abs(v - pr) < Math.abs(STEPS[b] - pr) ? i : b, 0);
    const lo = QUAL === 'low' ? 0.45 : 0.56, now = performance.now();   // a 60 Hz screen never reports less than 16.7 ms, so "close to the target for a while" is the sign of headroom
    if (DYN.ft > tgt + 2.3 && DYN.cpu < DYN.ft * 0.75 && pr > lo + 0.01) { setScale(Math.max(lo, STEPS[Math.min(STEPS.length - 1, k + (DYN.ft > tgt * 1.6 && now - DYN.up > 6000 ? 2 : 1))])); DYN.n = 0; if (now - DYN.up < 6000) { DYN.wait = Math.min(120000, DYN.wait * 2); } DYN.dn = now; }
    else if (DYN.ft < tgt + 0.7 && pr < 1 && DYN.n > 90 && now - DYN.dn > DYN.wait) { setScale(STEPS[Math.max(0, k - 1)]); DYN.n = 0; DYN.up = now; } } }
}
const DBG = window.__dbg = createDebug({ S, GUNS, ORDER, TIER, DMG, MV, scene, camera, renderer, targets, tracers, sun, keys, HQ, build: BUILD, hud: hudEl, toast, fire, reload, equip, man: () => man, fp: () => window.__fp, near: colsNear, ground: groundAt, muzzle: beamStart, cls: gunCls, dmg: dmgAt, ready: gunReady, root: (g) => gunRoots[g] && gunRoots[g].root, qual: () => QUAL, inspecting: () => INS.on, inspector: () => insToggle(true), get DYN() { return DYN; } });
const DYN = { ft: 16, n: 0, cpu: 5, skip: 0, up: -1e9, dn: -1e9, wait: 4000 }; window.__DYN = DYN;
let XH = null; { const el = document.getElementById('x'); if (el && el.getContext) XH = createCrosshair(el); }
const _xhRay = new THREE.Raycaster(), _xhC = new THREE.Vector2(0, 0); let _xhN = 0, _xhOver = false;
function xhExtra() {   // crosshair state: ADS amount, over-target tint (ray every 3rd frame), ammo, reload progress
  const fp = window.__fp, g = S.gun, cfg = GUNS[g] || {}; if (g && fp && fp.FPG && fp.FPG[g] && fp.FPG[g].ucClass && !cfg.ucClass) cfg.ucClass = fp.FPG[g].ucClass;
  if ((_xhN++ % 3) === 0 && targets.length) { camera.updateMatrixWorld(); _xhRay.setFromCamera(_xhC, camera); _xhRay.far = 120; _xhOver = _xhRay.intersectObjects(targets, true).some((h) => !h.object.userData.world); }
  const rl = S.busy && S.reloadKind === g && S.reloadDur > 0 ? Math.min(1, (S.time - S.reloadT) / S.reloadDur) : -1;
  const cone = g ? THREE.MathUtils.degToRad(coneDeg(g)) : 0, conePx = Math.tan(cone) / Math.tan(THREE.MathUtils.degToRad(camera.fov / 2)) * innerHeight / 2;
  return { conePx, ads: S.fp && fp && fp.state ? fp.state.ads : (S.ads ? 1 : 0), over: _xhOver, ammo: S.ammo && S.ammo[g], mag: cfg.mag, reload: rl };
}
let shN = 0;
function brDead(dt) { tickBeams(dt); tickTracers(dt); stepRockets(dt); LAVA.tick(dt); GFX.tick(dt); BR.tick(dt); if (!brOn()) return; BR.cam(dt); if (menuOn()) MENU.cam(dt); if (ISL && ISL.on) { CITY.tick(camera, S.time); ISL.tick(camera, camera.position); } }
function step(dt) {
  if (!mixer) return; lastDt = dt; PAD.poll(dt);
  // the shadow map is the most expensive pass on weak GPUs: first person has no moving caster in view, so every 4th frame is plenty
  shN++; renderer.shadowMap.autoUpdate = INS.on || !(S.fp || QUAL === 'low') || shN % (S.fp ? 4 : 2) === 0;
  if (INS.on) { inspectorFrame(dt); man.visible = true; draw(); drawEnd(); return; }
  S.time += dt; for (let i = S.timers.length - 1; i >= 0; i--) if (S.time >= S.timers[i][0]) { const res = S.timers[i][1]; S.timers.splice(i, 1); res(); }
  if (!menuOn() && !INS.on && !(DBG.on && DBG.cam) && !S.fp) S.fp = true;      // first person only
  actTick(dt); const [f, r, mf, mr, mk] = moveAxes();
  if (S.dead || S.fullAct) { if (brOn()) brDead(dt); S.wr = null; S.wrW = 0; wallUndo(); shoulderUndo(); slideUndo(); S.vel.multiplyScalar(Math.exp(-dt * 8)); locomotion(dt, 0, 0); blend(dt); mixer.update(dt); placeHolstered(); enforceGun(); if (brOn()) { man.visible = !BR.hideMan; if (S.fp && fp) fp.hide(); } draw(); drawEnd(); if (XH && brOn()) XH.update(dt, S, GUNS, true, xhExtra()); return; }
  const moving = f || r;
  const sprint = S.move === 'normal' && !S.fly && !S.wr && keys.ShiftLeft && f > 0 && !S.ads && !S.crouch && !(S.trigger && S.gun) && !(performance.now() / 1000 < (S.noSprint || 0));
  S.sprintFwd = f > 0 && !r;
  if (sprint !== S.sprint) { S.sprint = sprint; if (sprint) S.ads = false; }
  const fw = new THREE.Vector3(Math.sin(S.yaw), 0, Math.cos(S.yaw)), rt = new THREE.Vector3(-Math.cos(S.yaw), 0, Math.sin(S.yaw));
  const dir = fw.clone().multiplyScalar(mf).addScaledVector(rt, mr); if (moving) dir.normalize();
  man.rotation.y = S.yaw;                                   // the body always faces the aim, slides included; slideLegs() leans the legs into the travel direction
  S.ck = THREE.MathUtils.damp(S.ck || 0, S.crouch && S.move === 'normal' ? 1 : 0, 9, dt); if (Math.abs(S.ck - (S.crouch ? 1 : 0)) < 0.004) S.ck = S.crouch ? 1 : 0;
  const speed = locomotion(dt, f, r);                       // ground speed the leg clips are playing at (= Apex wish speed)
  if (brOn() && BR.air()) BR.moveAir(dt); else apexMove(dt, dir, moving ? speed * (S.sprint ? 1 : mk) * (brOn() ? BR.mul : 1) : 0); { const tl = brOn() && BR.air() && BR.me.st === 'fall' ? (BR.chute ? 0.22 : 0.95 + 0.35 * Math.min(1, -S.pitch)) : 0; S.dive = THREE.MathUtils.damp(S.dive || 0, tl, 4, dt); man.rotation.order = 'YXZ'; man.rotation.x = S.dive < 0.004 ? 0 : S.dive; }
  if (S.time - (S.bloomT || 0) > 0.12) S.bloom = Math.max(0, (S.bloom || 0) - dt * 2.5);
  if (S.trigger && S.gun && GUNS[S.gun].auto) fire();
  climbUndo(); wallUndo(); flyUndo(); slideUndo(); shoulderUndo();
  blend(dt);
  mixer.update(dt); shoulderSave();
  if (S.airborne && !S.wr) {                                // physics owns the height: keep the clip's hips from adding its own rise
    const h = bones.mixamorigHips; man.updateMatrixWorld(true); const wp = h.getWorldPosition(new THREE.Vector3());
    const dy = wp.y - (man.position.y + 0.93); if (dy > 0) { wp.y -= dy; h.position.copy(h.parent.worldToLocal(wp)); h.updateMatrixWorld(true); }
  }
  if (!S.fp || FP_.w > 0.01) flyPose(dt);
  wallSense(dt); wallPose(); S.wrH = THREE.MathUtils.damp(S.wrH, wallHandOn() ? 1 : 0, wallHandOn() ? 12 : 16, dt);
  procFrame();
  S.cfix = THREE.MathUtils.damp(S.cfix, S.cfixT, 10, dt); cfDt = dt; slideLegs(dt);
  chestFix(Math.max(S.cfix, S.slW || 0), S.one ? S.one.getClip().name.replace('_up', '') : S.poseName);
  bodyMotion(dt);                                           // weight: turn lag, strafe lean, ADS lean, crouch hunch (springs, before the hands lock on)
  lookForward(THREE.MathUtils.clamp(S.pitch, -0.6, 0.6));                                     // lean/look first, then lock the hands onto the gun
  wrist(); shoulderFix();
  hW = THREE.MathUtils.damp(hW, handTarget(), 30, dt);
  applyGrips(dt, S.upperAct && S.upperAct.getClip().name, S.upperAct);
  aimAtCrosshair(dt);
  recoil(); wallHand();
  placeHolstered();
  enforceGun();
  // fx
  if (flashT > 0) { flashT -= dt; if (S.gun) { muzzle(S.gun, v1); flash.position.copy(v1); flashLight.position.copy(v1); } if (flashT <= 0) { flash.visible = false; flashLight.intensity = 0; } }
  if (S.charging && S.gun && !S.fp) { muzzle(S.gun, v1); flash.position.copy(v1); flash.visible = true; flash.material.color.set(0x9050ff); flash.scale.setScalar(0.08 + Math.random() * 0.12); }
  tickBeams(dt); tickTracers(dt); flameTick(dt); stepRockets(dt); stepSolars(dt); LAVA.tick(dt); HOLE.tick(dt); voidBack(dt); stepShells(dt); GFX.tick(dt);
  { const F = S.fly, th = F ? F.thrust : brOn() && BR.air() && BR.chute ? 0.9 : 0, gl = F && F.out ? 0.25 + 0.75 * S.flyGl / MV.flyGlide : 0;
    S.flyKick = Math.max(0, (S.flyKick || 0) - dt * 2.2);
    FFX.tick(dt, { dash: Math.max(0, 1 - (S.time - (S.dashAt ?? -9)) / 0.4), fp: S.fp, slide: S.move === 'slide' ? hsp() : 0, thrust: th, glide: gl, feet: [footPos(0).clone(), footPos(1).clone()], pos: man.position, vel: _fv.set(S.vel.x, S.vy, S.vel.z), ground: groundAt(man.position.x, man.position.z, man.position.y), camera, res: renderer.domElement.height });
    sfxFly(th, Math.hypot(S.vel.x, brOn() && BR.air() ? BR.vy || 0 : S.vy, S.vel.z), gl);
    if (th > 0) SHK.a = Math.max(SHK.a, 0.0007 * th);                                            // thruster rumble
    if (fp && fp.under) fp.under(th, gl); const full = S.flyFuel >= MV.flyFuel - 1e-3 && !F; FUEL.style.opacity = full ? 0 : 1; FUEL.firstChild.style.width = (100 * (S.flyFuel > 0 ? S.flyFuel / MV.flyFuel : S.flyGl / MV.flyGlide)).toFixed(1) + '%'; FUEL.className = (S.flyFuel > 0 ? '' : 'glide') + (S.time - (S.dashNo ?? -9) < 0.3 ? ' no' : ''); }
  { // footsteps by distance travelled on the ground: stride depends on gait; gear rattle on sprint steps; crouch toggle rustle
    const sp = Math.hypot(S.vel.x, S.vel.z), grounded = !S.airborne && S.move !== 'slide' && !S.climbing && !S.dead;
    if (grounded && sp > 0.6) { S.stepAcc = (S.stepAcc || 0) + sp * dt; const stride = S.crouch ? 0.82 : S.sprint ? 1.85 : 1.36;
      if (S.stepAcc >= stride) { S.stepAcc = 0; if (S.crouch) sfxMove('crouchstep', 0.6); else { sfxMove('step', S.sprint ? 1.15 : 0.85); if (S.sprint || Math.random() < 0.3) sfxMove('gear', S.sprint ? 1 : 0.5); } } }
    else if (S.wr) { S.stepAcc += sp * dt; if (S.stepAcc >= 2.05) { S.stepAcc = 0; sfxMove('step', 1.15, 1.06); sfxMove('gear', 0.7); FFX.kick(man.position, S.wr.n, 3); PAD.pulse(0.1, 0.18, 40); } }
    else if (!grounded) S.stepAcc = 0.9;
    if (!!S.crouch !== !!S.wasCrouch) { S.wasCrouch = !!S.crouch; if (grounded) sfxMove('crouch', 0.8); } }
  if (S.heat > 0 && S.gun && !GUNS[S.gun].beam) { if (S.time - (S.heatT || 0) > 0.25) { S.heat = Math.max(0, S.heat - dt * 1.2); if (S.heat > 2.5 && Math.random() < dt * 9) GFX.wisp(scene, beamStart(S.gun, new THREE.Vector3())); } }
  for (let i = casings.length - 1; i >= 0; i--) { const c = casings[i]; c.t += dt; c.v.y -= 9.8 * dt; c.m.position.addScaledVector(c.v, dt); c.m.rotation.x += c.w.x * dt; c.m.rotation.z += c.w.y * dt;
    const cg = landY(c.m.position.x, c.m.position.z) + 0.01; if (c.m.position.y < cg) { c.m.position.y = cg; c.v.multiplyScalar(0.35); c.v.y = Math.abs(c.v.y) * 0.5; c.w.multiplyScalar(0.5); }
    if (c.t > 6) { scene.remove(c.m); casings.splice(i, 1); } }
  { const g = S.gun, c = GUNS[g]; if (c && c.belt) beltTick(g, dt, S.ammo[g], c.mag, S.busy && S.reloadKind === g && S.time - S.reloadT < S.reloadDur ? (S.time - S.reloadT) : -1, RSTY.lmg, S.airborne ? 0 : Math.hypot(S.vel.x, S.vel.z), [bones[g + '_mag'], fp && fp.vb[g + '_mag']]); }   // visible ammo belts
  stepGrenades(dt);
  for (let i = sparks.length - 1; i >= 0; i--) { const s = sparks[i]; s.t += dt; s.v.y -= 9.8 * dt; s.m.position.addScaledVector(s.v, dt); s.m.scale.setScalar(Math.max(0.01, 1 - s.t * 3)); if (s.t > 0.35) { scene.remove(s.m); sparks.splice(i, 1); } }
  for (const t of targets) if (t.userData.hit > 0) { t.userData.hit = Math.max(0, t.userData.hit - dt * 3); t.rotation.x = -t.userData.hit * 0.5; }
  if (brOn()) BR.tick(dt);
  // camera
  // how far down the slide holds the camera: quick in, then up along the same curve as the body
  if (S.move === 'slide') { S.slLow = THREE.MathUtils.damp(S.slLow || 0, 1, 16, dt); S.slL0 = S.slLow; S.slLt = 0; } else if (S.slLow > 0) { S.slLt += dt; S.slLow = S.slL0 * (1 - THREE.MathUtils.smoothstep(S.slLt, 0, S.airborne ? 0.25 : SL_UP)); } else S.slLow = 0;
  const FL_ = FEEL.tick(dt, { right: -S.vel.x * Math.cos(S.yaw) + S.vel.z * Math.sin(S.yaw), vy: S.vy, air: S.airborne && !S.wr && !S.climbing && !S.mantle, wall: S.wrPre, sliding: S.move === 'slide', flying: !!S.fly, floating: !!(S.fly && S.fly.out), ads: S.fp && fp && fp.state ? fp.state.ads : S.ads ? 1 : 0 });
  if (S.fp && fp) {                                       // first person: steady eye at the body (no head-bone jitter) + recoil kick
    S.eyeH = S.slLow > 0.9 ? 1.62 - 0.47 * (S.ck || 0) : THREE.MathUtils.damp(S.eyeH || 1.62, 1.62 - 0.47 * (S.ck || 0), 16, dt);
    const cb = fp.cam || { y: 0, roll: 0 };                 // footstep head bob / sprint roll from the viewmodel (subtle)
    S.stepY = THREE.MathUtils.damp(S.stepY || 0, 0, 13, dt); if (S.airborne) S.stepY *= 0.8;   // kerbs and stairs glide under the camera instead of snapping it
    camPos.set(man.position.x, man.position.y + THREE.MathUtils.lerp(S.eyeH, 0.95, S.slLow || 0) + cb.y + FL_.y + S.stepY, man.position.z); camera.position.copy(camPos);
    SHK.t += dt * 60; SHK.a *= Math.exp(-dt * 18); SHK.f *= Math.exp(-dt * 14);
    const p = S.pitch + FL_.pitch + fp.kick.p + SHK.a * Math.sin(SHK.t * 1.7) * (S.ads ? 0.5 : 1), y = S.yaw + fp.kick.y + SHK.a * Math.sin(SHK.t * 2.3 + 1) * (S.ads ? 0.5 : 1);
    camLook.set(Math.sin(y) * Math.cos(p), Math.sin(p), Math.cos(y) * Math.cos(p)).add(camPos); camera.lookAt(camLook); camera.rotateZ((cb.roll || 0) + FL_.roll); camera.near = NEAR;
  } else {
    S.tpD = THREE.MathUtils.damp(S.tpD || 0, S.ads ? 0 : THREE.MathUtils.clamp((hsp() - MV.sprint) / 5, 0, 1) * 0.35 + (S.fly ? 0.55 : 0), 4, dt); S.tpY = THREE.MathUtils.damp(S.tpY || 0, S.airborne ? THREE.MathUtils.clamp(-S.vy * 0.035, -0.25, 0.3) : 0, 6, dt);   // pulls back with speed, height trails the body
    const dist = (S.ads ? 1.25 : 1.9) + S.tpD, sh = S.ads ? -0.5 : -0.62;   // negative = camera over the RIGHT shoulder (gun side)
    const fw = new THREE.Vector3(Math.sin(S.yaw) * Math.cos(S.pitch), Math.sin(S.pitch), Math.cos(S.yaw) * Math.cos(S.pitch));
    const rt = new THREE.Vector3(-Math.cos(S.yaw), 0, Math.sin(S.yaw));
    camPos.copy(man.position).add(new THREE.Vector3(0, THREE.MathUtils.lerp(1.66 - 0.46 * (S.ck || 0), 1.05, S.slLow || 0) + S.tpY + FL_.y * 0.8, 0)).addScaledVector(fw, -dist)  .addScaledVector(rt, -sh * (1 - 1.75 * (S.wrS = THREE.MathUtils.damp(S.wrS || 0, S.wr ? Math.max(0, wallSide(S.wr.n)) : 0, 7, dt))));   // wall on the right: the camera swaps shoulders instead of diving into it
    if (CITY) { const hd = _shR.set(man.position.x, man.position.y + 1.6, man.position.z), dv = camPos.clone().sub(hd), L = dv.length(), h = CITY.cast(hd, dv.divideScalar(L), 0, L + 0.25); if (h) camPos.copy(hd).addScaledVector(dv, Math.max(0.35, h.t - 0.25)); }   // camera never goes through a wall
    camera.position.lerp(camPos, 1 - Math.exp(-dt * 18)); camLook.copy(camera.position).add(fw); camera.lookAt(camLook); camera.rotateZ(FL_.roll * 0.5); camera.near = NEAR;
  }
  { const v = Math.hypot(S.vel.x, S.vel.z, S.fly ? S.vy : 0), aw = S.fp && fp && fp.state ? fp.state.ads : (S.ads ? 1 : 0); S.fovK = THREE.MathUtils.damp(S.fovK || 0, (1 - 0.85 * aw) * (THREE.MathUtils.clamp((v - MV.sprint) / 5, 0, 1) * 7 + (S.fly ? 3 : 0) + 7 * (S.flyKick || 0)), 7, dt); }
  camera.fov = THREE.MathUtils.lerp(camera.fov, (S.fp && fp ? fp.fov() + (S.ads ? 0 : SET.fov) : S.ads ? 2 * Math.atan(Math.tan(20 * Math.PI / 180) / ((S.gun === 'sniper' ? 1.65 : 1) * ZLV[S.zoomLv[S.gun] || 0])) * 180 / Math.PI : 55) + S.fovK, 1 - Math.exp(-dt * 12)) + SHK.f * (S.ads ? 0.4 : 1) * 0.35; camera.updateProjectionMatrix();   // shot punch widens the view for a beat
  if (brOn()) BR.cam(dt); if (menuOn()) MENU.cam(dt);
  sun.position.set(man.position.x + 4, 8, man.position.z - 3); sun.target.position.copy(man.position);
  if (CITY) { sun.position.y = man.position.y + 8; const g = groundAt(man.position.x, man.position.z, man.position.y); shadowCatch.position.set(man.position.x, g + 0.03, man.position.z); if (ISL && ISL.on) { shadowCatch.quaternion.setFromUnitVectors(Z_UP, g - landY(man.position.x, man.position.z) < 0.05 ? CITY.N(man.position.x, man.position.z, _nrm) : Y_UP); ISL.lod = CITY.lod; ISL.tick(DBG.on && DBG.cam || camera, man.position); } else if (shadowCatch.quaternion.y) shadowCatch.rotation.set(-Math.PI / 2, 0, 0); CITY.lod = HQ ? 1 : THREE.MathUtils.damp(CITY.lod, THREE.MathUtils.clamp(0.55 + 0.45 * (rScale() - 0.6) / 0.4, 0.55, 1), 1, dt); CITY.tick(DBG.on && DBG.cam || camera, S.time);   // slow machine: the resolution scaler also pulls the small-detail distance in
    if ((S.shN = (S.shN || 0) + 1) % 6 === 0 && CITY.ready) S.shade = CITY.cast(_shR.set(man.position.x, man.position.y + 1.5, man.position.z), SUN_DIR, 0.3, 120) ? 1 : 0;                       // in a building's shadow or indoors: the character and gun lose the sun too
    S.shK = THREE.MathUtils.damp(S.shK || 0, S.shade || 0, 5, dt); sun.intensity = SUNI * (1 - 0.92 * S.shK); renderer.toneMappingExposure = EXPO * (1 + 0.16 * S.shK); shadowCatch.material.opacity = (POST ? 0.66 : 0.5) * (1 - 0.75 * S.shK); if (fp && fp.sunK) fp.sunK(S.shK); }
  if (window.__cam) { const [x, y, z, tx, ty, tz] = window.__cam; camera.position.set(x, y, z).add(man.position); camera.lookAt(man.position.x + tx, ty, man.position.z + tz); camera.fov = 35; if (window.__cam[6]) { camera.position.set(x, y, z); camera.lookAt(tx, ty, tz); camera.fov = window.__cam[6]; man.visible = false; } camera.updateProjectionMatrix();  if (ISL && ISL.on) { CITY.tick(camera, S.time); ISL.tick(camera, camera.position); } }   // 7th value = world-space camera with that field of view
  hudT += dt; if (hudT > 0.2) { hudT = 0; hud(); }
  man.visible = !(S.fp && fp && !window.__cam) && !(window.__cam && window.__cam[6]) && !(brOn() && BR.hideMan) && !(menuOn() && MENU.hideMan);
  if (fp && fp.tpsSight) fp.tpsSight(S.gun);   // rocket launchers: physical side sight on the third-person gun too
  if (fp && !S.fp && window.__fpWas) fp.hide(); window.__fpWas = S.fp;   // leaving first person by ANY path (not just the V key) clears the scope/sight overlay
  if (menuOn() && MENU.still() && !DBG.on && !window.__cam) return;   // the menu logo covers the whole picture
  if (fp && !fp.props0) { fp.props0 = 1; fp.setProps(createProps(fp.vmScene)); } const fpOn = S.fp && fp && !window.__cam && !(brOn() && BR.gunHidden()); if (fpOn) { camera.updateMatrixWorld(); fp.update(dt, camera); } else if (fp && brOn()) fp.hide();
  draw();
  fireVis();   // fp.update re-hides non-mesh gun children: set the vent-fire copies right before drawing
  if (fpOn) DBG.on ? DBG.drawFP() : fp.render();
  drawEnd();
  if (XH) XH.update(dt, S, GUNS, S.sprint || S.dead || !!window.__cam || INS.on || menuOn() || (brOn() && (BR.air() || BR.phase === 'over' || BR.hud.map)), xhExtra());
}
// ---------------------------------------------------------------- Animation Inspector (press I, or open with ?inspect)
// Plays any clip on the full body: frame-accurate scrubbing, slow motion, fixed camera views + drag orbit, bone overlay, x-ray.
const INS = { on: false, act: null, playing: true, speed: 1, yaw: 0.6, pit: 0.15, dist: 3.0, focus: 1.1, skel: null, clipName: null };
const VIEWS = { front: [0, 0.05, 3.0, 1.1], back: [Math.PI, 0.05, 3.0, 1.1], left: [Math.PI / 2, 0.05, 3.0, 1.1], right: [-Math.PI / 2, 0.05, 3.0, 1.1],
  '3/4': [0.6, 0.15, 3.0, 1.1], top: [0.3, 1.25, 3.2, 1.0], hands: [0.45, 0.2, 1.15, 1.38], gun: [-0.9, 0.1, 1.2, 1.38], feet: [0.5, 0.2, 1.6, 0.3] };
const insEl = document.createElement('div'); insEl.id = 'ins'; document.body.appendChild(insEl);
function insBuild() {
  const names = Object.keys(clips).filter((n) => /^mx_|^mixamo/.test(n)).sort();
  insEl.innerHTML = `<b>ANIMATION INSPECTOR</b> <span class=k>(I to exit)</span>
  <div><select id=iclip>${names.map((n) => `<option>${n}</option>`).join('')}</select></div>
  <div><button id=iplay>❚❚</button><button id=iprev>◀ frame</button><button id=inext>frame ▶</button>
  <select id=ispeed><option value=1>1×</option><option value=0.5>0.5×</option><option value=0.25>0.25×</option><option value=0.1>0.1×</option></select></div>
  <input id=iscrub type=range min=0 max=1000 value=0><div id=itime class=k></div>
  <div>${Object.keys(VIEWS).map((v) => `<button data-v="${v}">${v}</button>`).join('')}</div>
  <label><input type=checkbox id=iskel> bones</label> <label><input type=checkbox id=ixray> x-ray</label> <span class=k>drag = orbit · wheel = zoom · ←/→ = frame · space = play</span>`;
  const $ = (id) => insEl.querySelector('#' + id);
  $('iclip').value = INS.clipName || (S.gun ? 'mx_' + K(S.gun) + '_aim' : names[0]);
  $('iclip').onchange = (e) => insClip(e.target.value);
  $('iplay').onclick = () => { INS.playing = !INS.playing; $('iplay').textContent = INS.playing ? '❚❚' : '▶'; };
  $('iprev').onclick = () => insStep(-1); $('inext').onclick = () => insStep(1);
  $('ispeed').onchange = (e) => { INS.speed = +e.target.value; };
  $('iscrub').oninput = (e) => { INS.playing = false; $('iplay').textContent = '▶'; INS.act.time = e.target.value / 1000 * INS.act.getClip().duration; mixer.update(0); };
  insEl.querySelectorAll('[data-v]').forEach((b) => (b.onclick = () => insView(b.dataset.v)));
  $('iskel').onchange = (e) => { INS.skel.visible = e.target.checked; };
  $('ixray').onchange = (e) => man.traverse((o) => { if (o.isMesh && o.material) { o.material.transparent = e.target.checked; o.material.opacity = e.target.checked ? 0.35 : 1; o.material.depthWrite = !e.target.checked; } });
  insClip($('iclip').value);
}
function insView(v) { [INS.yaw, INS.pit, INS.dist, INS.focus] = VIEWS[v]; }
function insClip(name) {
  INS.clipName = name; mixer.stopAllAction(); W.clear(); S.one = null;
  const g = name === 'mixamo_boxing' ? null : ORDER.find((n) => name.startsWith('mx_' + n + '_')) || (S.gun && K(S.gun) === (/pistol/.test(name) ? 'pistol' : 'rifle') ? S.gun : /pistol/.test(name) ? 'pistol' : 'rifle');
  for (const n of ORDER) setGunVisible(n, n === g); if (g) S.gun = g;
  INS.act = mixer.clipAction(clips[name]); INS.act.reset().setLoop(THREE.LoopRepeat, Infinity).setEffectiveWeight(1).play(); mixer.update(0);
  S.upperAct = S.lowerAct = null; S.lowerName = '';
}
function insStep(d) { INS.playing = false; insEl.querySelector('#iplay').textContent = '▶'; const c = INS.act.getClip(); INS.act.time = THREE.MathUtils.clamp(INS.act.time + d / FPS, 0, c.duration); mixer.update(0); }
function insToggle(on) {
  INS.on = on; insEl.style.display = on ? 'block' : 'none'; hudEl.style.display = on ? 'none' : 'block';
  if (!INS.skel) {   // body bones only: gun roots/parts are THREE.Bones too and drew a fan of lines to every holstered gun
    const MX = b => b && b.isBone && /^mixamorig/.test(b.name), pairs = [];
    man.traverse(b => { if (MX(b) && MX(b.parent)) pairs.push(b); });
    const geo = new THREE.BufferGeometry(), pos = new Float32Array(pairs.length * 6), col = new Float32Array(pairs.length * 6);
    for (let i = 0; i < pairs.length; i++) { col.set([0, 0, 1, 0, 1, 0], i * 6); }
    geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); geo.setAttribute('color', new THREE.BufferAttribute(col, 3));
    INS.skel = new THREE.LineSegments(geo, new THREE.LineBasicMaterial({ vertexColors: true, depthTest: false, depthWrite: false, transparent: true, toneMapped: false }));
    INS.skel.frustumCulled = false; INS.skel.matrixAutoUpdate = false; INS.skel.renderOrder = 999; INS.skel.visible = false;
    const v = new THREE.Vector3();
    INS.skel.onBeforeRender = () => { for (let i = 0; i < pairs.length; i++) { const b = pairs[i]; b.getWorldPosition(v); pos[i * 6] = v.x; pos[i * 6 + 1] = v.y; pos[i * 6 + 2] = v.z; b.parent.getWorldPosition(v); pos[i * 6 + 3] = v.x; pos[i * 6 + 4] = v.y; pos[i * 6 + 5] = v.z; } geo.attributes.position.needsUpdate = true; };
    scene.add(INS.skel); }
  if (on) { hW = 1; S.freeW = S.rhW = S.lhW = S.pumpY = 0; if (document.pointerLockElement) document.exitPointerLock(); man.position.set(0, 0, 0); man.rotation.y = 0; insBuild(); insView('3/4'); }
  else { camera.clearViewOffset(); mixer.stopAllAction(); W.clear(); S.one = null; const g = S.gun; S.gun = null; S.busy = false; for (const n of ORDER) setGunVisible(n, false); equip(g || 'rifle'); }
}
let drag = null;
canvas.addEventListener('pointerdown', (e) => { if (INS.on) { drag = [e.clientX, e.clientY]; canvas.setPointerCapture(e.pointerId); } });
canvas.addEventListener('pointermove', (e) => { if (INS.on && drag) { INS.yaw -= (e.clientX - drag[0]) * 0.008; INS.pit = THREE.MathUtils.clamp(INS.pit + (e.clientY - drag[1]) * 0.006, -0.3, 1.4); drag = [e.clientX, e.clientY]; } });
canvas.addEventListener('pointerup', () => { drag = null; });
canvas.addEventListener('wheel', (e) => { if (INS.on) INS.dist = THREE.MathUtils.clamp(INS.dist * (e.deltaY > 0 ? 1.1 : 0.9), 0.4, 8); });
addEventListener('keydown', (e) => {
  if (e.code === 'KeyI' && !brOn() && !menuOn()) insToggle(!INS.on);
  if (!INS.on) return;
  if (e.code === 'ArrowRight') insStep(1); if (e.code === 'ArrowLeft') insStep(-1);
  if (e.code === 'Space') { e.preventDefault(); insEl.querySelector('#iplay').click(); }
});
function inspectorFrame(dt) {
  shoulderUndo();
  mixer.update(INS.playing ? dt * INS.speed : 0);
  if (!/death|jump|hit|boxing/.test(INS.clipName)) { lookForward(0); shoulderFix(); applyGrips(null, INS.clipName, INS.act); }
  const c = INS.act.getClip(), f = Math.round(INS.act.time * FPS), n = Math.round(c.duration * FPS);
  if (INS.playing) insEl.querySelector('#iscrub').value = INS.act.time / c.duration * 1000;
  insEl.querySelector('#itime').textContent = `frame ${f} / ${n}   ${INS.act.time.toFixed(2)} s / ${c.duration.toFixed(2)} s`;
  const t = new THREE.Vector3(0, INS.focus, 0);
  camera.position.set(Math.sin(INS.yaw) * Math.cos(INS.pit), Math.sin(INS.pit), Math.cos(INS.yaw) * Math.cos(INS.pit)).multiplyScalar(INS.dist).add(t);
  camera.lookAt(t); camera.fov = 40; camera.near = 0.01;
  const w = innerWidth, h = innerHeight, pw = w > 700 ? insEl.offsetWidth + 16 : 0;      // keep the character centred in the area left of the panel
  if (pw) camera.setViewOffset(w, h, pw / 2, 0, w, h); else camera.clearViewOffset();
  camera.updateProjectionMatrix();
}

// ---- battle royale + main menu: everything they need from the game
const FLS = [], WHT = new THREE.Color(0xffffff); function flashAt(p, col, d) { let q = FLS.find((x) => x.t <= 0); if (!q) { if (FLS.length > 14) return; const m = new THREE.Sprite(new THREE.SpriteMaterial({ map: flashTex, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false })); m.raycast = () => {}; scene.add(m); FLS.push(q = { m, t: 0 }); } q.t = 0.05; q.m.visible = true; q.m.position.copy(p); q.m.material.color.set(col).lerp(WHT, 0.45).multiplyScalar(1.5); q.m.material.rotation = Math.random() * 6; q.m.scale.setScalar(0.2 + 0.12 * Math.random() + d * 0.008); setTimeout(() => { q.t = 0; q.m.visible = false; }, 55); }
function wireBR() {
  const X = { S, GUNS, TIER, scene, camera, renderer, man, keys, MV, clips, targets, SET, island: islandMode, city: () => CITY, low: () => QUAL === 'low', cls: gunCls, odd: (g) => !!FLAME[g] && false, rate: (g) => (GUNS[g].burst ? (RATE[g] + GUNS[g].burst[0] * GUNS[g].burst[1]) / GUNS[g].burst[0] : RATE[g]) || 0.2, dmg: (g, d, c) => Math.round(dmgAt(g, d, c) * BRK), ground: groundAt, collide, axes: moveAxes, equip, setAds, sfx, hero: () => (HERO && HERO.id) || 'machino', name: () => { let n = ''; try { n = localStorage.getItem('mr_name') || ''; } catch (_) {} return n.trim().slice(0, 16) || 'Machino'; },
    pmax: (v) => { PMAX = v; }, die: (d) => { if (!!S.dead !== d) { if (d) { S.busy = false; S.trigger = false; S.ads = false; } die(); } }, tidy: (L) => { for (const g of Object.keys(slotOf)) if (!L.includes(g) && g !== S.gun) { const s = slotOf[g]; delete slotOf[g]; if (occ[s] === g) delete occ[s]; } }, warm: (g) => { if (!gunReady(g)) ensureGun(g).then(() => { if (LAZY[g]) LAZY[g].use = ++lazyN; }).catch(() => {}); },
    shotCol: (g) => { const c = shotCol(g); return c ? new THREE.Color(c).getHex() : 0; }, flashAt, sfxAt: (g, p, d) => sfxFar(g, gunCls(g), sciOf(g), d, panOf(p)), whiz: () => sfxWorld('whiz', 3, 0.9 + Math.random() * 0.3), step: (p, d) => sfxStepFar(d, panOf(p)), clink: (p) => sfxWorld('cas_b', p.distanceTo(camera.position), 0.6), blast: (p) => blast(p, 'nade', 1), blastSoft: (p) => { const d = p.distanceTo(camera.position); sfxBoom(d, panOf(p), 0.6, 0.6); if (d < 25) shakeBlast(0.6 * (1 - d / 25)); }, puff: (p) => HITFX(p, new THREE.Vector3(0, 1, 0), 'concrete', { k: 0.8, dist: p.distanceTo(camera.position), energy: false, col: 0, q: 0.5 }), pop: (n) => { dmgPop(n, false); S.hitT = S.time; S.hitCrit = false; sfxTick(false); },
    sfxB: (k, o) => sfxBR(k, o), sfxAtB: (k, p, d, o = {}) => sfxBR(k, { ...o, d, pan: panOf(p) }), shake: (k) => shakeBlast(k), melee, hitfx: (p, k = 0.8) => HITFX(p, new THREE.Vector3(0, 1, 0), 'metal', { k, dist: p.distanceTo(camera.position), energy: false, col: 0, q: 0.5 }), siren: () => sfxAlarm(), sfxKill: () => sfxKO(), hurtFx: (n) => { SHK.a = Math.min(0.03, SHK.a + 0.004 + n * 0.0003); PAD.pulse(0.5, 0.5, 120); sfxHit('metal', 2, 0, 0.9); }, landFx: () => { sfxMove('land', 1.2, 0.85); PAD.land(9); FFX.kick(man.position, Y_UP, 14); }, hud: (on) => { hudEl.style.display = on ? 'none' : 'block'; }, padOn: () => PAD.on,
    career: (st) => MENU.career(st), after: (a) => MENU.after(a), audio: () => { if (!AC) { AC = audioStart(); music.start(AC); sfxVol(SET.vol); } wake(); }, music, setQ: setQuality, q: () => QUAL, lim: (v) => { if (v != null) { LIM = v; try { localStorage.setItem('mr_fps', v); } catch (_) {} } return LIM; }, vol: (v) => sfxVol(v), HERO: () => HERO, PAD, saveSet: () => { try { localStorage.setItem('mr_set', JSON.stringify(SET)); } catch (_) {} }, canvas, toast, tier: TIER, order: ORDER, gunShow: (g) => equip(g), build: BUILD, dmgT: DMG, isEnergy, resetPlayer: () => { man.position.set(0, 0, 0); S.vel.set(0, 0, 0); S.vy = 0; S.yaw = 0; S.pitch = 0; },
    // how a gun is held, taken from the player's own rig: seat in the right hand, support hand, fingers, barrel tip, and where the model sits on the gun's root
    hold: (g) => { const G = GRIP[g], q = gunRoots[g], mz = bones[g + '_muzzle'], p = new THREE.Vector3(); q.root.updateMatrix(); const M = q.root.matrix.clone(); for (let o = q.root.parent; o && o !== G.root; o = o.parent) { o.updateMatrix(); M.premultiply(o.matrix); } for (let o = mz; o && o !== G.root; o = o.parent) { o.updateMatrix(); p.applyMatrix4(o.matrix); } const cr = cradleOf(g, G.root); return { R: G.rootLocal, M, L: cr ? cr.M : G.L, F: cr ? { ...G.fingers, ...cr.F } : G.fingers, mz: p, pistol: K(g) === 'pistol' }; } };
  // what the ambience needs to know: menu or match, where you stand, a roof overhead, and whether the match is nearly over
  music.where(() => { const p = man.position, isl = !!(BR && BR.on), I = ISL, st = isl ? BR.meSt() : ''; let roof = false; if (CITY && CITY.GRID) { const l = CITY.GRID.get((Math.floor(p.x / 8) + 512) * 1024 + Math.floor(p.z / 8) + 512); if (l) for (const b of l) if (!b.pod && b.min.y > p.y + 2 && b.min.y < p.y + 14 && b.min.x < p.x && b.max.x > p.x && b.min.z < p.z && b.max.z > p.z) { roof = true; break; } }
    return { menu: menuOn(), island: isl, x: p.x, y: p.y, z: p.z, sea: I ? I.sea : -99, H: I ? I.height : () => 0, poi: I ? I.poi : {}, fall: st === 'ship' || st === 'fall', inside: roof && st !== 'ship' && st !== 'fall', danger: isl && BR.phase === 'live' && BR.ring && BR.ring.i >= 4 }; });
  window.__BX = X; BR = window.__br = createBR(X); X.br = BR; MENU = window.__menu = createMenu(X); const q = location.search; if (BRONLY || !/[?&](range|inspect|debug|char|gun|hq|oldmap|nomenu)/.test(q)) MENU.show('main'); }
function resize() { const w = innerWidth, h = innerHeight; renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix(); if (fp) fp.resize(w, h); }
addEventListener('resize', resize); resize();
// Rebuilt Common guns (v2 models) have new barrel lengths: slide each rig muzzle bone along the bore to the real barrel tip (mm, GLB frame)
// barrel-tip corrections (mm forward along the bore) measured on the real meshes with dist/anim/fireqa.js __muz/__muz2: every shot must leave the visible end of the barrel
const MUZF = { pistol: 78, ae9: 16, ryu: 12, cob: 12, otb: 12, utr: 10, ddg: -12, kgk: -12, fex: -15, sdr: -16, spd: -17, sep: -22, lnh: -32, sgn: -35, smr: -46, msd: -55, rhg: -9, smw: -9 };
const MUZX = { rifle: 700, shotgun: 547, sniper: 814, charge: 395 }, MUZY = { rifle: -1, shotgun: 5, sniper: 0, charge: 1.5 };
function fixMuzzles() { man.updateMatrixWorld(true);
  for (const [g, mx] of Object.entries(MUZX)) { const mz = bones[g + '_muzzle'], sk = man.getObjectByName('SOCKET_' + g); if (!mz || !sk || !mz.parent) continue;
    const p = sk.worldToLocal(mz.getWorldPosition(new THREE.Vector3())); p.x = mx / 1000; p.y = MUZY[g] / 1000;   // the mixer drives the bone itself, so hang a same-named tip bone under it
    const tip = new THREE.Bone(); tip.name = g + '_muzzle'; tip.position.copy(mz.worldToLocal(sk.localToWorld(p))); mz.add(tip); tip.updateMatrixWorld(true); bones[g + '_muzzle'] = tip; }
  for (const [g, mm] of Object.entries(MUZF)) { const mz = bones[g + '_muzzle'], rt = bones[g + '_root']; if (!mz || !rt) continue; rt.updateMatrixWorld(true);
    const p = rt.worldToLocal(mz.getWorldPosition(new THREE.Vector3())); p.y -= mm / 1000;
    const tip = new THREE.Bone(); tip.name = g + '_muzzle'; tip.position.copy(mz.worldToLocal(rt.localToWorld(p))); mz.add(tip); tip.updateMatrixWorld(true); bones[g + '_muzzle'] = tip; } }
init().then(async () => { fixMuzzles(); fp = createFP({ studio: STUDIO, lux: LUX, man, mainBones: bones, GRIP, S, renderer, scene, sun, clips, ORDER, K, sfx, GUNS, flashTex }); setTimeout(() => { PARKON = true; for (const n of ORDER) if (gunRoots[n] && !gunRoots[n].root.visible) parkGun(n, true); }, 0);   /* after start-up has read every gun's pose */ fp.resize(innerWidth, innerHeight); HERO.attachFP(fp); POST = postFor(QUAL); window.__post = POST; window.__sunL = sun; heroUI(); if (!HQ) for (const sc of [scene, fp.vmScene]) sc.traverse((o) => { if (o.isMesh) for (const m of [].concat(o.material)) if (m.transmission > 0) {   // transmission glass re-renders the whole scene into a second pass: swap for plain see-through glass
      m.transmission = 0; m.transparent = true; m.opacity = Math.min(m.opacity, 0.35); m.depthWrite = false; m.needsUpdate = true; } });
  { // share one Skeleton between skinned meshes bound to the same bones with the same bind matrices (the outfit is ~200 pieces:
    // separate skeletons recomputed + re-uploaded 134 bone matrices per piece per frame)
    let shared = 0; for (const sc of [scene, fp.vmScene]) { const pool = new Map();
      sc.traverse((o) => { if (!o.isSkinnedMesh) return; const sk = o.skeleton, key = sk.bones.map((b) => b.id).join(',') + '|' + sk.boneInverses.map((m) => m.elements.map((v) => v.toFixed(4)).join(',')).join(';');
        const hit = pool.get(key); if (hit) { if (hit !== sk) { o.skeleton = hit; shared++; } } else pool.set(key, sk); }); }
    window.__skShared = shared; }
  window.__fp = fp; window.__renderer = renderer; window.__scene = scene; try { const bad = fp.reloadAudit(); for (const g of Object.keys(fp.sock)) { const a = reloadSpec(g, gunCls(g), true, GUNS[g] || {}, (p) => meshIn(bones[g + "_" + p])).st, b = fp.styleOf(g); if (a !== b) bad.push([g, b, "gameplay reload style " + a + " != hands " + b]); } if (bad.length) console.error("RELOAD GATE FAIL", JSON.stringify(bad)); window.__reloadAudit = bad; } catch (e) { console.error("reload gate", e); } if (location.search.includes('fp')) S.fp = true; await Promise.all(['pistol', 'rifle'].map(ensureGun));
  loadEl.textContent = 'WARMING UP'; try { setGunVisible('rifle', true); if (POST) { POST.begin(); } const cj = [renderer.compileAsync(scene, camera), renderer.compileAsync(fp.vmScene, fp.vmCam)]; renderer.setRenderTarget(null); await Promise.race([Promise.all(cj), new Promise((r) => setTimeout(r, 6000))]); } catch (e) {}   // compile shaders now, not on the first frame of first person
  loadEl.style.display = 'none'; PAD.button(); holsterTo('pistol', 'H'); equip('rifle'); wireBR(); frame(); if (location.search.includes('inspect')) setTimeout(() => insToggle(true), 50); DBG.start(); window.__ORDER = ORDER; window.__rend = renderer; window.__post = () => POST; window.__pace0 = () => ({ rafP, skipN, gapF, LIM }); window.__setLim = (v) => { LIM = v; }; window.__scale = (v) => (v && setScale(v), rScale()); window.__S = S; window.__man = man; window.__mixer = mixer; window.__equip = equip; window.__fire = fire; window.__reload = reload; window.__clips = clips; window.__bones = bones; window.__GRIP = GRIP; window.__jump = jump; window.__startSlide = startSlide; window.__W = W; window.__slotOf = slotOf; window.__camera = camera; window.__step = step; window.__keys = keys; })
  .catch((e) => { loadEl.textContent = 'LOAD ERROR: ' + e.message; console.error(e); });
// weapon archetype for sounds / tracers: Rare `cls`, Uncommon class from fp.js, else the base-gun table
const SHAKE = { ar: [0.0045, 0.9], carbine: [0.004, 0.8], pulse: [0.004, 0.8], battle: [0.007, 1.4], smg: [0.003, 0.6], lmg: [0.0055, 1.1], marksman: [0.009, 1.8],
  sniper: [0.014, 2.8], pump: [0.013, 2.6], hcannon: [0.011, 2.2], sidearm: [0.004, 0.8], launcher: [0.016, 3.2], fusion: [0.012, 2.4] };
const SHK = { a: 0, f: 0, t: 0 };
function shakeShot(g) { const [a, f] = SHAKE[gunCls(g)] || SHAKE.ar; SHK.a = Math.min(0.03, Math.max(SHK.a, a) + a * 0.3); SHK.f = Math.max(SHK.f, f); }
function gunCls(g) { if (window.__fp && window.__fp.CLS) return window.__fp.CLS(g); const cfg = GUNS[g] || {}; const P = window.__fp && window.__fp.FPG && window.__fp.FPG[g]; return archOf(g, P && P.ucClass ? { ...cfg, ucClass: P.ucClass } : cfg); }
