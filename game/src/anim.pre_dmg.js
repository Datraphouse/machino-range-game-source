import { GRIPS, RIGHT_FINGERS } from './grips.js';
import HOLDT from './hold.json';
import HANDT from './handpose.json';
import { createFP, studioEnv, reloadSpec, RL_SHELL, RL_HC, meshIn } from './fp.js';
import { sfx as SFXP, sfxGun, sfxCls, audioStart } from './sfx.js';
import { createCrosshair, archOf } from './crosshair.js';
let fp = null;
const BUILD = typeof __BUILD__ !== 'undefined' ? __BUILD__ : Date.now();
// Machino weapon-animation test range. Plays the Blender-baked clips (machino.glb, NLA tracks, 60 fps)
// through one AnimationMixer with an upper/lower body split, additive fire/aim offsets and per-gun sockets.
import * as THREE from 'three';
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';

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
  defender: { label: 'HOME DEFENDER — pump shotgun', base: 'shotgun', anchor: [-12, -50], lt: [300, -98], muzzle: [548, 0], auto: 0, flash: 0.6, mag: 6, rk: 'shells', pump: 1,
    parts: { Forend: 'pump', Trigger: 'trigger', Safety: 'aux', Ejector: 'aux2', Shell: 'shell' },
    groups: { Receiver: 'upper', Barrel: 'upper', Stock: 'lower', Grip: 'lower', Trigger: 'lower', Safety: 'lower', Forend: 'lower' }, hide: ['Shell', 'rs'] },
  trusted:  { label: 'ALL-TRUSTED — grenade launcher', base: 'rifle', anchor: [3.2, -83], lt: [300, -150], muzzle: [595, 0], auto: 0, flash: 0.7, mag: 6, rk: 'drum', fcol: 0xffd080,
    parts: { Drum: 'cylinder', Handle: 'bolt', Trigger: 'trigger' },
    groups: { Receiver: 'upper', Shroud: 'upper', Brake: 'upper', Frame: 'lower', Stock: 'lower', Trigger: 'lower', Handle: 'lower' }, hide: ['Grenade'] },
  peb:      { label: 'P.E.B — energy laser rifle', base: 'charge', anchor: [-33.75, -27], lt: [338, -150], muzzle: [432, 0], auto: 0, flash: 0.55, mag: 8, fireAt: 22, up: 'peb_up', fcol: 0x80f0ff, energy: 1, beam: [0.022, 0.22],
    parts: { Coil: 'cylinder', Magazine: 'mag', Trigger: 'trigger', VentU: 'aux', VentL: 'aux2' },
    groups: { Body: 'upper', Prongs: 'upper', Housing: 'lower', Grip: 'lower', Magazine: 'lower', Trigger: 'lower' }, hide: [] },
  response: { label: 'FIRST RESPONSE — energy pulse hand cannon', base: 'revolver', ltf: [-0.0141, 0.0232, -0.0059], pistolClass: 1, anchor: [-28, 86], muzzle: [424, 140], sight: [8, 181], auto: 0, flash: 0.35, mag: 6, rk: 'cells', fcol: 0x60f0e0, energy: 1,
    parts: { Cylinder: 'cylinder', Trigger: 'trigger', Latch: 'aux' },
    groups: { Slide: 'upper', Barrel: 'upper', Module: 'upper', Frame: 'lower', Grip: 'lower', Trigger: 'lower', Latch: 'lower' }, hide: ['Cell'] },
  // ---- third series (build_hvr / build_vpr / build_amr)
  hvr:      { label: 'HV-50 — heavy revolver', base: 'revolver', ltf: [-0.1875, 0.2228, 0.0552], pistolClass: 1, anchor: [-26, 86], muzzle: [480, 142], sight: [10, 182], auto: 0, flash: 0.5, mag: 6, rk: 'swing',
    parts: { Cylinder: 'cylinder', Trigger: 'trigger', Hammer: 'aux', Latch: 'aux2' },
    groups: { Shroud: 'upper', Frame: 'upper', Grip: 'lower', Crane: 'lower' }, hide: [] },
  vpr:      { label: 'VIPER-9X — bullpup carbine', base: 'rifle', ltf: [0.0117, 0.0024, 0.0229], anchor: [-470, -72], lt: [-250, -160], muzzle: [0, 0], sight: [-450, 118], auto: 0.075, flash: 0.32, mag: 30,
    parts: { Mag: 'mag', Trigger: 'trigger', Charger: 'bolt' },
    groups: { Upper: 'upper', Barrel: 'upper', Sight: 'upper', Lower: 'lower', Stock: 'lower' }, hide: [] },
  amr:      { label: 'SAGE — anti-materiel rifle', base: 'rifle', ltf: [0.0016, -0.0013, 0.0261], anchor: [-1150, -62], lt: [-760, -170], muzzle: [0, 0], sight: [-1195, 166], auto: 0, flash: 0.8, mag: 5,
    parts: { Mag: 'mag', Trigger: 'trigger', Bolt: 'bolt', Monopod: 'aux' },
    groups: { Handguard: 'upper', Receiver: 'upper', Barrel: 'upper', Stock: 'lower', Grip: 'lower', Monopod: 'lower' }, hide: [] },
  // rest of series 3 (generic mechanics via cfg.mech: slide | revolver | pump | bolt | boltaction | none)
  cba: { label: 'CHEAP BUT ACCEPTABLE — service pistol', base: 'pistol', ltf: [0.0002, 0.1704, -0.0286], pistolClass: 1, anchor: [-150, -40], muzzle: [2, 0], sight: [-175, 30], auto: 0, flash: 0.15, mag: 15, rate: 0.15, mech: 'slide', parts: { Slide: 'slide', Trigger: 'trigger', Mag: 'mag', Lever: 'aux' }, groups: { Slide: 'upper', Barrel: 'upper', Frame: 'lower', Grip: 'lower', Guard: 'lower' }, hide: [] },
  ae9: { label: 'AETHER-9 — sci-fi pistol', base: 'pistol', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, anchor: [-250, -60], muzzle: [14, 0], sight: [-268, 60], auto: 0, flash: 0.2, mag: 14, fcol: 0x60e0ff, energy: 1, rate: 0.2, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Slide: 'upper', Front: 'upper', Frame: 'lower', Grip: 'lower' }, hide: [] },
  utr: { label: 'FOUNDRY UTILITARIAN — heavy revolver', base: 'revolver', ltf: [-0.0333, 0.2344, 0.0226], pistolClass: 1, anchor: [-26, 86], muzzle: [422, 140], sight: [8, 176], auto: 0, flash: 0.45, mag: 6, rk: 'swing', rate: 0.55, mech: 'revolver', parts: { Cylinder: 'cylinder', Hammer: 'aux', Trigger: 'trigger' }, groups: { Frame: 'upper', Shroud: 'upper', Lower: 'lower', Grip: 'lower', Tube: 'lower' }, hide: [] },
  hxr: { label: 'MODEL C-UTIL — hex-cylinder revolver', base: 'revolver', ltf: [-0.0536, 0.2116, 0.025], pistolClass: 1, anchor: [-28, 86], muzzle: [434, 140], sight: [4, 177], auto: 0, flash: 0.4, mag: 6, rk: 'swing', rate: 0.5, mech: 'revolver', parts: { Cylinder: 'cylinder', Hammer: 'aux', Trigger: 'trigger', Latch: 'aux2' }, groups: { Barrel: 'upper', Frame: 'upper', Grip: 'lower', Lower: 'lower' }, hide: [] },
  cmp: { label: 'COMPASS — compact pump shotgun', base: 'shotgun', anchor: [-590, -62], lt: [-200, -110], muzzle: [2, 0], sight: [-625, 80], auto: 0, flash: 0.55, mag: 5, rk: 'shells', rate: 0.8, mech: 'pump', parts: { Pump: 'pump', Trigger: 'trigger' }, groups: { Shroud: 'upper', Receiver: 'upper', Stock: 'lower', Grip: 'lower', Tube: 'lower' }, hide: [] },
  bps: { label: 'BLUE STEEL — pump shotgun', base: 'shotgun', ltf: [-0.009, -0.004, -0.0045], anchor: [-785, -65], lt: [-377, -150], muzzle: [1, 0], sight: [-704, 88], auto: 0, flash: 0.6, mag: 6, rk: 'shells', rate: 0.85, mech: 'pump', parts: { Pump: 'pump', Trigger: 'trigger' }, groups: { Shroud: 'upper', Receiver: 'upper', Pump: 'lower', Tube: 'lower', Grip: 'lower' }, hide: [] },
  c6: { label: 'SERVICE MODEL C-6 — suppressed carbine', base: 'rifle', ltf: [0.0214, -0.0143, 0.0489], anchor: [-905, -65], lt: [-560, -160], muzzle: [0, 0], sight: [-900, 108], auto: 0.09, flash: 0.12, mag: 30, rate: 0.09, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Handguard: 'upper', Receiver: 'upper', Lower: 'lower', Stock: 'lower', Grip: 'lower' }, hide: [] },
  cga: { label: 'MODEL-CGA UTIL — marksman rifle', base: 'rifle', ltf: [0.0095, 0.007, 0.0206], anchor: [-915, -80], lt: [-560, -170], muzzle: [0, 0], sight: [-780, 88], auto: 0, flash: 0.45, mag: 10, rate: 0.28, mech: 'bolt', parts: { Mag: 'mag', Trigger: 'trigger', Bolt: 'bolt', Bipod: 'aux' }, groups: { Receiver: 'upper', Barrel: 'upper', Optic: 'upper', Lower: 'lower', Stock: 'lower', Grip: 'lower' }, hide: [] },
  cgs: { label: 'SERVICE MODEL D-S — sniper', base: 'rifle', ltf: [0.0034, 0.0075, 0.0022], anchor: [-915, -80], lt: [-560, -170], muzzle: [0, 0], sight: [-900, 89], auto: 0, flash: 0.7, mag: 5, rate: 1.2, mech: 'boltaction', parts: { Mag: 'mag', Trigger: 'trigger', Bolt: 'bolt', Bipod: 'aux' }, groups: { Receiver: 'upper', Barrel: 'upper', Optic: 'upper', Lower: 'lower', Stock: 'lower', Grip: 'lower' }, hide: [] },
  odr: { label: 'OPEN-FRAME — olive assault rifle', base: 'rifle', ltf: [0.0209, 0.0195, 0.041], anchor: [-735, -92], lt: [-420, -180], muzzle: [2, 0], sight: [-692, 108], auto: 0.1, flash: 0.35, mag: 30, rate: 0.1, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Receiver: 'upper', Shroud: 'upper', Lower: 'lower', Grip: 'lower', Stock: 'lower' }, hide: [] },
  src: { label: 'SR-C-19842 — Omni Corp carbine', base: 'rifle', ltf: [0.0088, -0.0043, 0.0246], anchor: [-690, -62], lt: [-300, -150], muzzle: [2, 0], sight: [-540, 94], auto: 0.11, flash: 0.35, mag: 25, rate: 0.11, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Receiver: 'upper', Guard: 'upper', Rail: 'upper', Lower: 'lower', Grip: 'lower', Stock: 'lower' }, hide: [] },
  omn: { label: 'OMNIS FOUNDRY 07 — compact SMG', base: 'rifle', ltf: [0.0091, 0.0146, -0.0029], anchor: [-390, -68], lt: [-210, -170], muzzle: [2, 0], sight: [-340, 72], auto: 0.065, flash: 0.25, mag: 32, rate: 0.065, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Receiver: 'upper', Front: 'upper', Rail: 'upper', Grip: 'lower', Fore: 'lower', Stock: 'lower' }, hide: [] },
  cgu: { label: 'MODEL C-GUTIL — burst laser rifle', base: 'rifle', ltf: [0.0114, -0.0308, 0.0523], anchor: [-645, -82], lt: [-330, -180], muzzle: [0, 0], sight: [-700, 116], auto: 0, burst: [3, 0.075], flash: 0.25, mag: 36, fcol: 0x70e8ff, energy: 1, beam: [0.012, 0.07], rate: 0.42, mech: 'none', parts: { Battery: 'mag', Trigger: 'trigger' }, groups: { Body: 'upper', Coil: 'upper', Lower: 'lower', Grip: 'lower', Stock: 'lower' }, hide: [] },
  cdb: { label: 'SN-CD-7734-G — over/under cable gun', base: 'rifle', ltf: [0.0167, 0.0008, 0.0581], anchor: [-570, -135], lt: [-250, -230], muzzle: [0, -40], sight: [-600, 120], auto: 0, flash: 0.5, mag: 8, fcol: 0x90ff60, energy: 1, rate: 0.35, mech: 'none', parts: { Pack: 'mag', Trigger: 'trigger' }, groups: { Front: 'upper', Body: 'upper', Rail: 'upper', Stock: 'lower', Grip: 'lower', Pack: 'lower' }, hide: [] },
  fam: { label: 'FUSION-ACCEL MARK V — twin-coil accelerator', base: 'charge', ltf: [0.0097, 0.0007, 0.023], anchor: [-630, -170], lt: [-300, -250], muzzle: [4, 0], sight: [-526, 108], auto: 0, flash: 0.55, mag: 12, fcol: 0xb080ff, energy: 1, beam: [0.03, 0.3], rate: 0.45, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Receiver: 'upper', Sinks: 'upper', Lower: 'lower', Grip: 'lower', Stock: 'lower' }, hide: [] },
  lch: { label: 'TAN LAUNCHER — caged shoulder launcher', base: 'rifle', anchor: [-930, -145], lt: [-540, -250], muzzle: [0, 0], sight: [-700, 196], auto: 0, flash: 0.75, mag: 4, rk: 'shells', fcol: 0xffd080, rate: 0.9, mech: 'none', parts: { Fore: 'aux', Trigger: 'trigger' }, groups: { Tube: 'upper', Cage: 'upper', Body: 'lower', Stock: 'lower', Grip: 'lower' }, hide: [] },
  harrow: { label: 'HARROW AR-9 — Vestral ceramic auto rifle', base: 'rifle', anchor: [33, 90], lt: [340, 62], muzzle: [666, 145], sight: [125.6, 205], auto: 0.088, flash: 0.35, mag: 30, rate: 0.088, mech: 'none', parts: { Magazine: 'mag', Trigger: 'trigger', Bolt: 'bolt' }, groups: { Receiver: 'upper', Handguard: 'upper', Sight: 'upper', Stock: 'lower', Grip: 'lower', Magazine: 'lower', Trigger: 'lower', Barrel: 'attach', Bolt: 'attach' }, hide: [] },
  // Uncommon Grade (Armor Wars Royale) - muzzle-origin frame, mm; bd = decals baked into the atlas (keep their paint colour)
  b11: { label: 'B-11 BIGBOSS II — auto rifle', base: 'rifle', bd: 1, anchor: [-713, -78], lt: [-420, -105], muzzle: [0, 0], sight: [-665.5, 120], auto: 0.09, flash: 0.35, mag: 32, rate: 0.09, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger', Bolt: 'bolt' }, groups: { Receiver: 'upper', Handguard: 'upper', Barrel: 'upper', Sights: 'upper', Decals: 'upper', Lower: 'lower', Stock: 'lower', Grip: 'lower' }, hide: [] },
  ol2: { label: 'OUTLANDER 2 — truss-frame assault rifle', base: 'rifle', bd: 1, anchor: [-710, -61], lt: [-344, -70], muzzle: [0, 0], sight: [-677, 141], auto: 0.1, flash: 0.35, mag: 30, rate: 0.1, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger', Bolt: 'bolt' }, groups: { Receiver: 'upper', Frame: 'upper', Shroud: 'upper', Barrel: 'upper', Optic: 'upper', Decals: 'upper', Lower: 'lower', Stock: 'lower', Grip: 'lower', UTube: 'lower' }, hide: [] },
  grd: { label: 'GRADUATION — bullpup pulse rifle', base: 'rifle', bd: 1, anchor: [-619, -66], lt: [-285, -51], muzzle: [0, 0], sight: [-564, 118.5], auto: 0, burst: [3, 0.07], flash: 0.3, mag: 36, rate: 0.36, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger', Bolt: 'bolt' }, groups: { Receiver: 'upper', Handguard: 'upper', Barrel: 'upper', Optic: 'upper', Decals: 'upper', Lower: 'lower', Butt: 'lower', Grip: 'lower', Rail: 'lower' }, hide: [] },
  clm: { label: 'CLAYMORE-4 — linear fusion rifle', base: 'rifle', bd: 1, gcol: 0x7cff20, anchor: [-862, -154], lt: [-497, -136], muzzle: [0, 0], sight: [-734.8, 87.1], auto: 0, burst: [3, 0.05], flash: 0.6, mag: 7, fcol: 0x8cff30, energy: 1, beam: [0.02, 0.25], rate: 1.0, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger', Bolt: 'bolt' }, groups: { Body: 'upper', Front: 'upper', Receiver: 'upper', Optic: 'upper', Decals: 'upper', Lower: 'lower', Stock: 'lower', Grip: 'lower', Guard: 'lower' }, hide: [] },
  lmu: { label: 'LEAD MULCHER — drum-fed machine gun', base: 'rifle', bd: 1, anchor: [-803, -89], lt: [-504, -106], muzzle: [0, 0], sight: [-680.2, 116.8], auto: 0.07, flash: 0.45, mag: 100, rate: 0.07, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger', Bolt: 'bolt', Cover: 'aux' }, groups: { Shroud: 'upper', Front: 'upper', Receiver: 'upper', Optic: 'upper', Decals: 'upper', Lower: 'lower', Stock: 'lower', Grip: 'lower', Rail: 'lower' }, hide: [] },
  hts: { label: 'HOT SHOTS — quad-barrel pump shotgun', base: 'shotgun', bd: 1, anchor: [-565, -74], lt: [-313, -49], muzzle: [0, 0], sight: [-422.6, 69.8], auto: 0, flash: 0.75, mag: 4, rk: 'shells', rate: 0.85, mech: 'pump', parts: { Pump: 'pump', Trigger: 'trigger' }, groups: { Block: 'upper', Shroud: 'upper', Barrels: 'upper', Receiver: 'upper', Decals: 'upper', Stock: 'lower', Guard: 'lower' }, hide: [] },
  hpp: { label: 'HEAD POPPA — junk flanker pump shotgun', base: 'shotgun', bd: 1, anchor: [-727, -116], lt: [-229, -72], muzzle: [0, 0], sight: [-596.8, 56], auto: 0, flash: 0.8, mag: 6, rk: 'shells', rate: 0.9, mech: 'pump', parts: { Pump: 'pump', Trigger: 'trigger' }, groups: { Shroud: 'upper', Front: 'upper', Receiver: 'upper', Spikes: 'upper', Decals: 'upper', Stock: 'lower', Grip: 'lower', Tube: 'lower', Straps: 'lower' }, hide: [] },
  tkd: { label: '1000 DEGREES — suppressed heat sidearm', base: 'pistol', bd: 1, gcol: 0xff6a1a, ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, anchor: [-325, -40], muzzle: [0, 0], sight: [-250.2, 58.8], auto: 0, flash: 0.12, fcol: 0xff8a40, mag: 12, rate: 0.22, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Slide: 'upper', Supp: 'upper', Optic: 'upper', Decals: 'upper', Frame: 'lower', Grip: 'lower', Module: 'lower' }, hide: [] },
  six: { label: '6IX PELLETZ — tactical pump shotgun', base: 'shotgun', bd: 1, anchor: [-769, -64], lt: [-462, -55], muzzle: [0, 0], sight: [-672.7, 102.9], auto: 0, flash: 0.75, mag: 6, rk: 'shells', rate: 0.85, mech: 'pump', parts: { Pump: 'pump', Trigger: 'trigger' }, groups: { Barrel: 'upper', Shroud: 'upper', Receiver: 'upper', Optic: 'upper', Decals: 'upper', Lower: 'lower', Grip: 'lower', Stock: 'lower', Light: 'lower', MagTube: 'lower' }, hide: [] },
  aru: { label: 'A.R.U — assault rifle unit', base: 'rifle', bd: 1, anchor: [-694, -71], lt: [-362, -65], muzzle: [0, 0], sight: [-672.8, 143.4], auto: 0.085, flash: 0.35, mag: 30, rate: 0.085, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger', Bolt: 'bolt' }, groups: { Barrel: 'upper', Cover: 'upper', Receiver: 'upper', Optic: 'upper', Decals: 'upper', Rail: 'lower', Under: 'lower', Lower: 'lower', Grip: 'lower', Stock: 'lower' }, hide: [] },
  c45: { label: 'CANNON-45 — six-shot grenade launcher', base: 'rifle', bd: 1, anchor: [-614, -67], lt: [-250, -114], muzzle: [0, 0], sight: [-620.8, 84.9], auto: 0, flash: 0.9, fcol: 0xffa040, mag: 6, rate: 0.7, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Barrel: 'upper', Receiver: 'upper', Optic: 'upper', Decals: 'upper', Frame: 'lower', Fore: 'lower', Grip: 'lower', Stock: 'lower' }, hide: [] },
  dby: { label: 'DAMNED BUSYA — energy SMG', base: 'rifle', bd: 1, gcol: 0x30e8d8, anchor: [-565, -109], lt: [-400, -128], muzzle: [0, 0], sight: [-453.2, 79.5], auto: 0.07, flash: 0.25, fcol: 0x40f0e0, energy: 1, mag: 40, rate: 0.07, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Tubes: 'upper', Coil: 'upper', Optic: 'upper', Decals: 'upper', Frame: 'lower' }, hide: [] },
  dnd: { label: 'DANDY MAN — suppressed DMR', base: 'rifle', bd: 1, gcol: 0x40e0d0, anchor: [-952, -108], lt: [-466, -70], muzzle: [0, 0], sight: [-941.8, 78.8], auto: 0, flash: 0.2, mag: 20, rate: 0.22, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger', Bolt: 'bolt' }, groups: { Supp: 'upper', Upper: 'upper', Scope: 'upper', Decals: 'upper', Chassis: 'lower', Grip: 'lower', Stock: 'lower' }, hide: [] },
  ddn: { label: 'DIRTY DAN — twin-bore hand cannon', base: 'pistol', bd: 1, ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, anchor: [-312, -46], muzzle: [0, 0], sight: [-284.8, 36.0], auto: 0, flash: 0.4, mag: 6, rate: 0.45, mech: 'none', parts: { Cylinder: 'cylinder', Trigger: 'trigger', Hammer: 'aux' }, groups: { Barrel: 'upper', Shroud: 'upper', Cover: 'upper', Decals: 'upper', Frame: 'lower', Grip: 'lower', Cylinder: 'lower' }, hide: [] },
  bfb: { label: 'BABY FIRST BLASTER — compact pump shotgun', base: 'shotgun', bd: 1, anchor: [-653, -74], lt: [-228, -64], muzzle: [0, 0], sight: [-616.4, 41.5], auto: 0, flash: 0.75, mag: 6, rk: 'shells', rate: 0.85, mech: 'pump', parts: { Pump: 'pump', Trigger: 'trigger' }, groups: { Barrel: 'upper', Shield: 'upper', Receiver: 'upper', Decals: 'upper', Grip: 'lower', Stock: 'lower', MagTube: 'lower' }, hide: [] },
  dgs: { label: "DADDY'S GIRLS — mag-fed auto shotgun", base: 'rifle', bd: 1, anchor: [-742, -67], lt: [-346, -60], muzzle: [0, 0], sight: [-677.1, 119.9], auto: 0.24, flash: 0.7, mag: 10, rate: 0.24, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Barrel: 'upper', Shroud: 'upper', Receiver: 'upper', Sights: 'upper', Decals: 'upper', Lower: 'lower', Grip: 'lower', Stock: 'lower', Forend: 'lower' }, hide: [] },
  dio: { label: 'DAIO — rail SMG', base: 'rifle', bd: 1, gcol: 0x4ad8e8, anchor: [-468, -50], lt: [-340, -115], muzzle: [0, 0], sight: [-420.0, 64.0], auto: 0.075, flash: 0.3, fcol: 0x80e8ff, mag: 32, rate: 0.075, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Body: 'upper', Rails: 'upper', Coil: 'upper', Optic: 'upper', Decals: 'upper', Fore: 'lower', Grip: 'lower', Cells: 'lower' }, hide: [] },
  fen: { label: 'FULL ENERGIZER — cell-fed energy carbine', base: 'rifle', bd: 1, energy: 1, anchor: [-523, -54], lt: [-302, -80], muzzle: [0, 0], sight: [-406.2, 92.4], auto: 0.09, flash: 0.3, fcol: 0x90ffb0, mag: 40, rate: 0.09, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Shroud: 'upper', Receiver: 'upper', Optic: 'upper', Decals: 'upper', Lower: 'lower', Grip: 'lower', Stock: 'lower', Frame: 'lower' }, hide: [] },
  gig: { label: 'GIGANTO — bullpup coil rifle', base: 'rifle', bd: 1, gcol: 0x50e890, anchor: [-693, -103], lt: [-394, -83], muzzle: [0, 0], sight: [-754.4, 113.5], auto: 0, flash: 0.45, mag: 12, rate: 0.35, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Brake: 'upper', Cover: 'upper', Coil: 'upper', Optic: 'upper', Decals: 'upper', Lower: 'lower', Rear: 'lower', Grip: 'lower', Butt: 'lower', Cables: 'lower' }, hide: [] },
  hak: { label: 'HAKAI — bullpup rifle', base: 'rifle', bd: 1, gcol: 0xffc040, anchor: [-561, -52], lt: [-299, -55], muzzle: [0, 0], sight: [-579.5, 98.8], auto: 0.09, flash: 0.35, mag: 30, rate: 0.09, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Barrel: 'upper', Upper: 'upper', Optic: 'upper', Decals: 'upper', Hand: 'lower', Grip: 'lower', Stock: 'lower' }, hide: [] },
  irb: { label: 'IRON BLOWER — bolt-action sniper', base: 'rifle', bd: 1, anchor: [-1024, -42], lt: [-672, -34], muzzle: [0, 0], sight: [-1048.0, 118.0], auto: 0, flash: 0.6, mag: 5, rate: 1.1, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger', Bolt: 'bolt' }, groups: { Brake: 'upper', Hand: 'upper', Receiver: 'upper', Scope: 'upper', Decals: 'upper', Stock: 'lower', Grip: 'lower', Block: 'lower' }, hide: [] },
  ked: { label: 'KNOCK EM DEAD — shrouded pump shotgun', base: 'shotgun', bd: 1, anchor: [-692, -76], lt: [-268, -76], muzzle: [0, 0], sight: [-596.0, 89.6], auto: 0, flash: 0.8, mag: 6, rk: 'shells', rate: 0.9, mech: 'pump', parts: { Pump: 'pump', Trigger: 'trigger' }, groups: { Shroud: 'upper', Receiver: 'upper', Optic: 'upper', Decals: 'upper', Stock: 'lower', MagTube: 'lower', Cable: 'lower' }, hide: [] },
  mag: { label: 'MAGGY THE MAGSTA — heavy carbine', base: 'rifle', bd: 1, gcol: 0x40ff70, anchor: [-593, -60], lt: [-305, -69], muzzle: [0, 0], sight: [-568.8, 97.8], auto: 0.11, flash: 0.45, mag: 24, rate: 0.11, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Brake: 'upper', Shroud: 'upper', Upper: 'upper', Optic: 'upper', Decals: 'upper', Hand: 'lower', Lower: 'lower', Frame: 'lower', Grip: 'lower' }, hide: [] },
  nby: { label: 'NASTY BUNCH — suppressed marksman rifle', base: 'rifle', bd: 1, gcol: 0xa0ff40, anchor: [-950, -60], lt: [-585, -34], muzzle: [0, 0], sight: [-958.8, 97.8], auto: 0, flash: 0.2, mag: 10, rate: 0.3, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Supp: 'upper', Barrel: 'upper', Hand: 'upper', Scope: 'upper', Decals: 'upper', Receiver: 'lower', Stock: 'lower', Grip: 'lower', Cables: 'lower' }, hide: [] },
  ots: { label: 'OLD TIMEY SHOOTA — suppressed bullpup rifle', base: 'rifle', bd: 1, gcol: 0x50ff80, anchor: [-822, -51], lt: [-538, -19], muzzle: [0, 0], sight: [-737.6, 96.8], auto: 0, flash: 0.2, mag: 20, rate: 0.22, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Supp: 'upper', Barrel: 'upper', Cover: 'upper', Optic: 'upper', Decals: 'upper', Body: 'lower', Stock: 'lower', Grip: 'lower' }, hide: [] },
  ped: { label: 'PERFECT EDGE — suppressed bayonet pistol', base: 'pistol', bd: 1, ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, anchor: [-300, -30], muzzle: [0, 0], sight: [-266.6, 45.6], auto: 0, flash: 0.1, mag: 15, rate: 0.2, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Supp: 'upper', Slide: 'upper', Optic: 'upper', Decals: 'upper', Frame: 'lower', Grip: 'lower', Blade: 'lower', Wire: 'lower' }, hide: [] },
  ryu: { label: 'RYUJIN — single-shot launcher', base: 'rifle', bd: 1, gcol: 0x60ff80, anchor: [-510, -66], lt: [-225, -126], muzzle: [0, 0], sight: [-229, 122.0], auto: 0, flash: 1.1, mag: 1, rate: 1.2, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Housing: 'upper', Tube: 'upper', Spine: 'upper', Sight: 'upper', Decals: 'upper', Fore: 'lower', Grip: 'lower', Cap: 'lower' }, hide: [] },
  smx: { label: 'SUPER-MAX — energy bullpup', base: 'rifle', bd: 1, energy: 1, fcol: 0x60ff70, gcol: 0x40ff60, anchor: [-565, -110], lt: [-277, -85], muzzle: [0, 0], sight: [-560.7, 143.0], auto: 0.1, flash: 0.4, mag: 45, rate: 0.1, mech: 'none', parts: { Drum: 'mag', Trigger: 'trigger' }, groups: { Upper: 'upper', Deck: 'upper', Scope: 'upper', Receiver: 'upper', Decals: 'upper', Hand: 'lower', Lower: 'lower', Stock: 'lower' }, hide: [] },
  bal: { label: 'THE BALBOA — shrouded heavy revolver', base: 'pistol', bd: 1, ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, anchor: [-296, -40], muzzle: [0, 0], sight: [-240.8, 33.8], auto: 0, flash: 0.45, mag: 6, rate: 0.42, mech: 'none', parts: { Cylinder: 'cylinder', Trigger: 'trigger', Hammer: 'aux' }, groups: { Shroud: 'upper', Light: 'upper', Decals: 'upper', Frame: 'lower', Grip: 'lower', Cylinder: 'lower' }, hide: [] },
  hmb: { label: 'THE HAMBURGER — low-bore armoured revolver', base: 'pistol', bd: 1, gcol: 0x50ff60, ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, anchor: [-290, -10], muzzle: [0, 0], sight: [-273.2, 84.8], auto: 0, flash: 0.5, mag: 6, rate: 0.45, mech: 'none', parts: { Cylinder: 'cylinder', Trigger: 'trigger', Hammer: 'aux' }, groups: { Shroud: 'upper', Body: 'upper', Decals: 'upper', Frame: 'lower', Grip: 'lower', Guard: 'lower', Cylinder: 'lower', Fold: 'lower' }, hide: [] },
  tim: { label: 'TIME IMPERFECT — compact SMG', base: 'rifle', bd: 1, gcol: 0x50ffe8, anchor: [-442, -70], lt: [-290, -95], muzzle: [0, 0], sight: [-443.6, 99.3], auto: 0.075, flash: 0.35, mag: 32, rate: 0.075, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Supp: 'upper', Shroud: 'upper', Handle: 'upper', Receiver: 'upper', Rail: 'upper', Optic: 'upper', Decals: 'upper', Stock: 'lower', Grip: 'lower', Fore: 'lower', Stop: 'lower', Guard: 'lower' }, hide: [] },
  trw: { label: 'TRAINING WHEELS — bullpup marksman', base: 'rifle', bd: 1, gcol: 0x50ffd0, anchor: [-692, -27], lt: [-400, -62], muzzle: [0, 0], sight: [-638.5, 108.8], auto: 0, flash: 0.7, mag: 10, rate: 0.32, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Barrel: 'upper', Cover: 'upper', Frame: 'upper', Rear: 'upper', Rail: 'upper', Optic: 'upper', Cables: 'upper', Decals: 'upper', Lower: 'lower', Grip: 'lower', Guard: 'lower', Brace: 'lower', Butt: 'lower' }, hide: [] },
  ttt: { label: 'TUNG TUNG TUNG SAHUR — compact carbine', base: 'rifle', bd: 1, gcol: 0x50ff50, anchor: [-479, -42], lt: [-335, -80], muzzle: [0, 0], sight: [-466.8, 108.0], auto: 0.09, flash: 0.45, mag: 30, rate: 0.09, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Brake: 'upper', Guard: 'upper', Shroud: 'upper', Cover: 'upper', Optic: 'upper', Block: 'upper', Decals: 'upper', Lower: 'lower', Stock: 'lower', Brace: 'lower', Fore: 'lower', Grip: 'lower', Cables: 'lower' }, hide: [] },
  wmc: { label: 'WAR MACHINE — bullpup carbine', base: 'rifle', bd: 1, gcol: 0x60ff70, anchor: [-565, -40], lt: [-382, -90], muzzle: [0, 0], sight: [-547.2, 118.2], auto: 0.08, flash: 0.5, mag: 30, rate: 0.08, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Supp: 'upper', Body: 'upper', Tube: 'upper', Shroud: 'upper', Optic: 'upper', Decals: 'upper', Hand: 'lower', Fore: 'lower', Lower: 'lower', Grip: 'lower', Guard: 'lower', Stock: 'lower', Butt: 'lower', Mag: 'attach', Trigger: 'attach' }, hide: [] },
  wkb: { label: 'WICKED BUSTER — over-under hand cannon', base: 'pistol', bd: 1, gcol: 0x5080ff, ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, anchor: [-336, -38], muzzle: [0, 0], sight: [-280.7, 63.7], auto: 0, flash: 0.55, mag: 8, rate: 0.4, mech: 'none', parts: { Cylinder: 'cylinder', Trigger: 'trigger', Hammer: 'aux' }, groups: { Nose: 'upper', Slide: 'upper', Frame: 'upper', Optic: 'upper', Hammer: 'upper', Decals: 'upper', Mid: 'lower', Mech: 'lower', Tube: 'lower', Shroud: 'lower', Fore: 'lower', Grip: 'lower', Guard: 'lower', Cables: 'lower', Cylinder: 'attach', Glow: 'attach', Trigger: 'attach' }, hide: [] },
  wkl: { label: 'WICKED LAUNCHER — recoilless shoulder launcher', base: 'rifle', bd: 1, gcol: 0x40ff60, magpt: [-110, 70], anchor: [-371, -148], lt: [-255, -133], muzzle: [0, 0], sight: [-552.8, 144.0], auto: 0, flash: 1.0, fcol: 0xffa040, mag: 1, rate: 1.2, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Cage: 'upper', Collar: 'upper', Hood: 'upper', Rail: 'upper', Optic: 'upper', Decals: 'upper', Core: 'lower', Cables: 'lower', Belly: 'lower', Rear: 'lower', Venturi: 'lower', Lower: 'lower', Grip: 'lower', Bipod: 'lower', Trigger: 'attach', Glow: 'attach' }, hide: [] },
  wdc: { label: 'WOODCOCKA — battle rifle', base: 'rifle', bd: 1, gcol: 0x60ff70, anchor: [-697, -68], lt: [-343, -65], muzzle: [0, 0], sight: [-642.6, 68.0], auto: 0.1, flash: 0.55, mag: 20, rate: 0.1, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger', Knob: 'aux' }, groups: { Brake: 'upper', Guard: 'upper', Front: 'upper', Receiver: 'upper', Rail: 'upper', Optic: 'upper', Decals: 'upper', Sub: 'lower', Lower: 'lower', Frame: 'lower', Grip: 'lower', Stock: 'lower', Pad: 'lower', Mag: 'attach', Trigger: 'attach', Knob: 'attach' }, hide: [] },
  ykz: { label: 'YOKUZUNA — anti-materiel rifle', base: 'rifle', bd: 1, gcol: 0x40ff60, anchor: [-1002, -92], lt: [-516, -33], muzzle: [0, 0], sight: [-1010.7, 68.4], auto: 0, flash: 0.9, mag: 5, rate: 0.9, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger', Bolt: 'aux' }, groups: { Barrel: 'upper', Loops: 'upper', Shroud: 'upper', Receiver: 'upper', Rail: 'upper', Scope: 'upper', Decals: 'upper', Plate: 'lower', Rod: 'lower', Tube: 'lower', Bipod: 'lower', Lower: 'lower', Guard: 'lower', Grip: 'lower', Stock: 'lower', Butt: 'lower', Mag: 'attach', Trigger: 'attach', Bolt: 'attach', Glow: 'attach' }, hide: [] },
  dsh: { label: 'DA SHOOTUR — scrap-built assault rifle', base: 'rifle', bd: 1, gcol: 0x60ff70, anchor: [-685, -86], lt: [-522, -92], muzzle: [0, 0], sight: [-697.7, 97.9], auto: 0.085, flash: 0.5, mag: 30, rate: 0.085, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Supp: 'upper', Collar: 'upper', Receiver: 'upper', Upper: 'upper', Pipes: 'upper', Scope: 'upper', Decals: 'upper', RearBlock: 'lower', Stock: 'lower', Well: 'lower', Grip: 'lower', Brace: 'lower', Mag: 'attach', Trigger: 'attach' }, hide: [] },
  anr: { label: "ANARCHIST — void scatter emitter", base: 'rifle', bd: 1, rare: 1, cls: 'fusion', gcol: 0x40e0ff, anchor: [-775.8, -110.0], lt: [-405.1, -77.0], muzzle: [0, 0], sight: [-719.0, 95.1], auto: 0, flash: 0.5, mag: 6, rate: 0.5, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Supp: 'upper', Tubes: 'upper', Core: 'upper', Cover: 'upper', Emitter: 'upper', Decals: 'upper', Guard: 'lower', Grip: 'lower', Stock: 'lower', Hand: 'lower', Mag: 'attach', Trigger: 'attach' }, hide: [] },
  atm: { label: "ATOMIC AGE — orb-core pulse rifle", base: 'rifle', bd: 1, rare: 1, cls: 'pulse', gcol: 0x40e0ff, anchor: [-690, -140], lt: [-380, -95], muzzle: [0, 0], sight: [-501, 113], auto: 0, flash: 0.35, mag: 24, rate: 0.32, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Front: 'upper', Rods: 'upper', Receiver: 'upper', Top: 'upper', Orbs: 'upper', Emitter: 'upper', Decals: 'upper', Stock: 'lower', Pad: 'lower', Can: 'lower', Mag: 'attach', Trigger: 'attach' }, hide: [] },
  bby: { label: "BABY BOUNCER — compact grenade launcher", base: 'rifle', bd: 1, rare: 1, cls: 'launcher', gcol: 0x40e0ff, anchor: [-219.7, -101.8], lt: [-120.8, -42.7], muzzle: [0, 0], sight: [-467.7, 141.7], auto: 0, flash: 0.9, mag: 6, rate: 0.9, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Tube: 'upper', Cover: 'upper', Receiver: 'upper', Module: 'upper', Emitter: 'upper', Decals: 'upper', Frame: 'lower', Stock: 'lower', Grip: 'lower', Mag: 'attach', Trigger: 'attach' }, hide: [] },
  bdg: { label: "BULLDAWG — bullpup battle rifle", base: 'rifle', bd: 1, rare: 1, cls: 'battle', gcol: 0x40e0ff, anchor: [-684.9, -89.9], lt: [-376.7, -125.6], muzzle: [0, 0], sight: [-586.2, 102.2], auto: 0, flash: 0.45, mag: 20, rate: 0.2, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Brake: 'upper', Shroud: 'upper', Lines: 'upper', Receiver: 'upper', Rail: 'upper', Optic: 'upper', Decals: 'upper', Lower: 'lower', Grip: 'lower', Panels: 'lower', Mag: 'attach', Trigger: 'attach' }, hide: [] },
  cob: { label: "COBALT ARMS — pump shotgun", base: 'shotgun', bd: 1, rare: 1, cls: 'pump', gcol: 0x40e0ff, anchor: [-705.5, -55.4], lt: [-219.6, -63.9], muzzle: [0, 0], sight: [-611.6, 80.6], auto: 0, flash: 0.7, mag: 6, rate: 0.85, mech: 'pump', parts: { Pump: 'pump', Trigger: 'trigger' }, groups: { Housing: 'upper', Receiver: 'upper', Optic: 'upper', Sight: 'upper', Decals: 'upper', Mech: 'upper', Grip: 'lower', Stock: 'lower', Tube: 'lower', Pump: 'attach', Trigger: 'attach' }, hide: [] },
  cyc: { label: "CYCLONE — top-break revolver", base: 'pistol', bd: 1, rare: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, anchor: [-407.3, -50.6], muzzle: [0, 0], sight: [-292.3, 61.2], auto: 0, flash: 0.45, mag: 6, rate: 0.45, mech: 'none', parts: { Cylinder: 'cylinder', Trigger: 'trigger', Hammer: 'aux' }, groups: { Shroud: 'upper', Frame: 'upper', Optic: 'upper', Decals: 'upper', Tube: 'upper', Grip: 'lower', Guard: 'lower', Gear: 'lower', Cylinder: 'attach', Trigger: 'attach', Hammer: 'attach' }, hide: [] },
  dog: { label: "DOGGYSHOT — coil SMG", base: 'rifle', bd: 1, rare: 1, cls: 'smg', gcol: 0x40e0ff, anchor: [-456.4, -115.4], lt: [-300.2, -89.9], muzzle: [0, 0], sight: [-362.2, 95.1], auto: 0.07, flash: 0.25, mag: 32, rate: 0.07, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Housing: 'upper', Core: 'upper', Optic: 'upper', Muzzle: 'upper', Decals: 'upper', Lower: 'lower', Grip: 'lower', Stock: 'lower', ForeGrip: 'lower', RearLoop: 'lower', Mag: 'attach', Trigger: 'attach' }, hide: [] },
  dom: { label: "DOMESTIC ASSAULTER — energy carbine", base: 'rifle', bd: 1, rare: 1, cls: 'carbine', gcol: 0x40e0ff, anchor: [-733.3, -65.6], lt: [-374.5, -17.8], muzzle: [0, 0], sight: [-686.0, 83.9], auto: 0.1, flash: 0.3, mag: 30, rate: 0.1, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Body: 'upper', Front: 'upper', Barrel: 'upper', Emitter: 'upper', Decals: 'upper', Lower: 'lower', Stop: 'lower', Grip: 'lower', Mag: 'attach', Trigger: 'attach', Cells: 'attach' }, hide: [] },
  fal: { label: "FALCON-56 — long-range sniper", base: 'rifle', bd: 1, rare: 1, cls: 'sniper', gcol: 0x40e0ff, anchor: [-1073.3, -20.0], lt: [-650.4, -46.1], muzzle: [0, 0], sight: [-783.8, 107.2], auto: 0, flash: 0.75, mag: 5, rate: 1.1, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Handguard: 'upper', Receiver: 'upper', Barrel: 'upper', Scope: 'upper', Decals: 'upper', Stock: 'lower', Grip: 'lower', Bipod: 'lower', Mag: 'attach', Trigger: 'attach', Battery: 'attach' }, hide: [] },
  fng: { label: "FINE N GORY — drum LMG", base: 'rifle', bd: 1, rare: 1, cls: 'lmg', gcol: 0x40e0ff, anchor: [-734.8, -51.0], lt: [-404.2, -48.0], muzzle: [0, 0], sight: [-630.8, 82.4], auto: 0.08, flash: 0.4, mag: 75, rate: 0.08, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Upper: 'upper', Barrel: 'upper', Scope: 'upper', Pipes: 'upper', Decals: 'upper', Lower: 'lower', Stock: 'lower', Bipod: 'lower', Mag: 'attach', Trigger: 'attach' }, hide: [] },
  hgl: { label: "HE GON' LET IT CLANK — heavy revolver", base: 'pistol', bd: 1, rare: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x40e0ff, anchor: [-401.9, -36.0], muzzle: [0, 0], sight: [-312.3, 57.1], auto: 0, flash: 0.5, mag: 6, rate: 0.5, mech: 'none', parts: { Cylinder: 'cylinder', Trigger: 'trigger', Hammer: 'aux' }, groups: { Upper: 'upper', Frame: 'upper', Optic: 'upper', Cables: 'upper', Decals: 'upper', Shroud: 'lower', Grip: 'lower', Guard: 'lower', Cylinder: 'attach', Trigger: 'attach', Hammer: 'attach' }, hide: [] },
  hns: { label: "HARD N STIFF — energy pump shotgun", base: 'shotgun', bd: 1, rare: 1, cls: 'pump', gcol: 0x40e0ff, anchor: [-787.7, -63.2], lt: [-496.1, -62.1], muzzle: [0, 0], sight: [-733.2, 81.4], auto: 0, flash: 0.7, mag: 6, rate: 0.85, mech: 'pump', parts: { Pump: 'pump', Trigger: 'trigger' }, groups: { Shroud: 'upper', Receiver: 'upper', Barrel: 'upper', Emitter: 'upper', Decals: 'upper', Grip: 'lower', Stock: 'lower', Light: 'lower', Pump: 'attach', Trigger: 'attach' }, hide: [] },
  hyl: { label: "HYLEX-676 — bullpup kinetic rifle", base: 'rifle', bd: 1, rare: 1, cls: 'ar', gcol: 0x40e0ff, anchor: [-568.8, -99.9], lt: [-312.9, -212.1], muzzle: [0, 0], sight: [-588.8, 114.2], auto: 0.09, flash: 0.35, mag: 30, rate: 0.09, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Upper: 'upper', Muzzle: 'upper', Core: 'upper', Cables: 'upper', Decals: 'upper', Lower: 'lower', Grip: 'lower', Stock: 'lower', Mag: 'attach', Trigger: 'attach' }, hide: [] },
  jir: { label: "JOHN'S IRON — rail-mount hand cannon", base: 'pistol', bd: 1, rare: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x40e0ff, anchor: [-350.6, -28.3], muzzle: [0, 0], sight: [-287.1, 59.4], auto: 0, flash: 0.45, mag: 6, rate: 0.45, mech: 'none', parts: { Cylinder: 'cylinder', Trigger: 'trigger', Hammer: 'aux' }, groups: { Upper: 'upper', Frame: 'upper', Optic: 'upper', Cables: 'upper', Decals: 'upper', Shroud: 'lower', Block: 'lower', Grip: 'lower', Guard: 'lower', Cylinder: 'attach', Trigger: 'attach', Hammer: 'attach' }, hide: [] },
  kbl: { label: "KABLEW — drum grenade launcher", base: 'rifle', bd: 1, rare: 1, cls: 'launcher', gcol: 0x40e0ff, anchor: [-538.1, -65.3], lt: [-168.0, -37.5], muzzle: [0, 0], sight: [-558.1, 154.0], auto: 0, flash: 0.9, mag: 6, rate: 0.8, mech: 'none', parts: { Drum: 'cylinder', Trigger: 'trigger' }, groups: { Barrel: 'upper', Housing: 'upper', Receiver: 'upper', Mount: 'upper', Decals: 'upper', Stock: 'lower', Grip: 'lower', Foregrip: 'lower', Drum: 'attach', Ammo: 'attach', Trigger: 'attach' }, hide: [] },
  lot: { label: "LOT-73 — kinetic SMG", base: 'rifle', bd: 1, rare: 1, cls: 'smg', gcol: 0x40e0ff, anchor: [-371.9, -49.2], lt: [-253.5, -64.8], muzzle: [0, 0], sight: [-351.8, 75.4], auto: 0.065, flash: 0.25, mag: 32, rate: 0.065, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Brake: 'upper', Body: 'upper', Mid: 'upper', Optic: 'upper', Decals: 'upper', Stock: 'lower', Foregrip: 'lower', Grip: 'lower', Mag: 'attach', Gears: 'attach', Trigger: 'attach' }, hide: [] },
  ltm: { label: "LITTLE MAN — compact coil SMG", base: 'rifle', bd: 1, rare: 1, cls: 'smg', gcol: 0x40e0ff, anchor: [-412.5, -99.2], lt: [-312.1, -77.4], muzzle: [0, 0], sight: [-383.7, 73.1], auto: 0.06, flash: 0.22, mag: 28, rate: 0.06, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Shroud: 'upper', Upper: 'upper', Optic: 'upper', Cables: 'upper', Decals: 'upper', Frame: 'lower', Stock: 'lower', Grip: 'lower', Foregrip: 'lower', CellRods: 'attach', Trigger: 'attach' }, hide: [] },
  lzb: { label: "LAZZER BLAZZER — cell laser rifle", base: 'rifle', bd: 1, rare: 1, cls: 'pulse', gcol: 0x40e0ff, anchor: [-481.3, -49.5], lt: [-264.7, -153.6], muzzle: [0, 0], sight: [-326, 125], auto: 0, flash: 0.3, mag: 30, rate: 0.3, mech: 'none', parts: { Battery: 'mag', Trigger: 'trigger' }, groups: { Muzzle: 'upper', Receiver: 'upper', Rail: 'upper', Focus: 'upper', Mount: 'upper', Decals: 'upper', Chassis: 'lower', Grip: 'lower', Battery: 'lower', Stock: 'lower', Cells: 'attach', Trigger: 'attach' }, hide: [] },
  mam: { label: "MAMA'S TOYS — arc tube rifle", base: 'rifle', bd: 1, rare: 1, cls: 'fusion', gcol: 0x40e0ff, anchor: [-552.7, -116.5], lt: [-306.5, -121.4], muzzle: [0, 0], sight: [-525.7, 80.8], auto: 0, flash: 0.5, mag: 8, rate: 0.55, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Housing: 'upper', Receiver: 'upper', RearBlock: 'upper', Sight: 'upper', Decals: 'upper', Handguard: 'lower', Grip: 'lower', Frame: 'lower', Tube: 'attach', Mag: 'attach', Trigger: 'attach' }, hide: [] },
  mna: { label: "MISTA NASTY — heavy revolver", base: 'pistol', bd: 1, rare: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x40e0ff, anchor: [-397.9, -10.0], muzzle: [0, 0], sight: [-274.6, 77.2], auto: 0, flash: 0.5, mag: 6, rate: 0.5, mech: 'none', parts: { Cylinder: 'cylinder', Trigger: 'trigger', Hammer: 'aux' }, groups: { Brake: 'upper', Upper: 'upper', Frame: 'upper', Optic: 'upper', Decals: 'upper', Shroud: 'lower', Grip: 'lower', Guard: 'lower', Cylinder: 'attach', Mech: 'attach', Trigger: 'attach', Hammer: 'attach' }, hide: [] },
  mse: { label: "MISSLE EAGLE — rocket launcher", base: 'rifle', bd: 1, rare: 1, cls: 'launcher', gcol: 0x40e0ff, anchor: [-675.0, -89.3], lt: [-333.1, -122.1], muzzle: [0, 0], sight: [-571.8, 109.6], auto: 0, flash: 1.0, mag: 1, rate: 1.3, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Tube: 'upper', Muzzle: 'upper', Armor: 'upper', Block: 'upper', Sight: 'upper', Decals: 'upper', Frame: 'lower', Foregrip: 'lower', Grip: 'lower', Cap: 'attach', Lines: 'attach', Trigger: 'attach' }, hide: [] },
  ops: { label: "OPP STOPPA — scoped recoilless rifle", base: 'rifle', bd: 1, rare: 1, cls: 'launcher', gcol: 0x40e0ff, anchor: [-549.6, -98.9], lt: [-302.3, -176.7], muzzle: [0, 0], sight: [-332.0, 120.7], auto: 0, flash: 1.0, mag: 1, rate: 1.2, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Bell: 'upper', Collar: 'upper', RearTube: 'upper', Rail: 'upper', Scope: 'upper', Decals: 'upper', Chassis: 'lower', Stock: 'lower', Bipod: 'lower', Mag: 'attach', Cables: 'attach', Trigger: 'attach' }, hide: [] },
  pat: { label: "PORTABLE ATOMIZER — split-rail energy rifle", base: 'rifle', bd: 1, rare: 1, cls: 'fusion', gcol: 0x40e0ff, anchor: [-893.3, -29.5], lt: [-491.3, -118.0], muzzle: [0, 0], sight: [-624.6, 179.2], auto: 0, flash: 0.55, mag: 10, rate: 0.6, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Body: 'upper', ProngUp: 'upper', ProngLo: 'upper', Holo: 'upper', Decals: 'upper', Stock: 'lower', Mag: 'lower', Trigger: 'lower', Core: 'attach', Hoses: 'attach', CellTube: 'attach', CoreGlass: 'attach' }, hide: [] },
  pnk: { label: "PORTABLE NUKABOOM — cage launcher", base: 'rifle', bd: 1, rare: 1, cls: 'launcher', gcol: 0x40e0ff, anchor: [-877.4, -198.6], lt: [-482.6, -249.6], muzzle: [0, 0], sight: [-839.0, 97.7], auto: 0, flash: 1.0, mag: 1, rate: 1.3, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Tube: 'upper', Bay: 'upper', Optic: 'upper', Decals: 'upper', Cage: 'lower', Chassis: 'lower', Grip: 'lower', Trigger: 'lower', Cables: 'attach', OpticGlass: 'attach' }, hide: [] },
  rbz: { label: "RICK BLASCHEZ — slab-shroud shotgun", base: 'shotgun', bd: 1, rare: 1, cls: 'pump', gcol: 0x40e0ff, anchor: [-807.1, -86.7], lt: [-456.0, -92.2], muzzle: [0, 0], sight: [-796.1, 93.1], auto: 0, flash: 0.7, mag: 6, rate: 0.85, mech: 'pump', parts: { Pump: 'pump', Trigger: 'trigger' }, groups: { Shroud: 'upper', Brake: 'upper', Receiver: 'upper', Sight: 'upper', Decals: 'upper', Pump: 'lower', Grip: 'lower', Stock: 'lower', Trigger: 'lower', Fins: 'attach', MagTube: 'attach', SightGlass: 'attach' }, hide: [] },
  rwb: { label: "REFINED WARBEAST — cable pump shotgun", base: 'shotgun', bd: 1, rare: 1, cls: 'pump', gcol: 0x40e0ff, anchor: [-766.1, -108.5], lt: [-438.4, -84.8], muzzle: [0, 0], sight: [-677.7, 83.3], auto: 0, flash: 0.7, mag: 6, rate: 0.85, mech: 'pump', parts: { Pump: 'pump', Trigger: 'trigger' }, groups: { Shroud: 'upper', Brake: 'upper', Receiver: 'upper', Sight: 'upper', Decals: 'upper', Chin: 'lower', Pump: 'lower', Grip: 'lower', Stock: 'lower', Trigger: 'lower', Cables: 'attach', MagTube: 'attach', SightGlass: 'attach' }, hide: [] },
  sht: { label: "SHOT IT — skeleton marksman rifle", base: 'rifle', bd: 1, rare: 1, cls: 'marksman', gcol: 0x40e0ff, anchor: [-612.3, -108.0], lt: [-336.8, -68.6], muzzle: [0, 0], sight: [-513.4, 78.3], auto: 0, flash: 0.45, mag: 12, rate: 0.28, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Barrel: 'upper', Upper: 'upper', Sight: 'upper', Decals: 'upper', Lower: 'lower', Frame: 'lower', Body: 'lower', Grip: 'lower', Trigger: 'lower', Cables: 'attach', Strip: 'attach', SightGlass: 'attach' }, hide: [] },
  spz: { label: "SPLATTERHOUZE — gear revolver", base: 'pistol', bd: 1, rare: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x40e0ff, anchor: [-390.6, 30.2], muzzle: [0, 0], sight: [-309.1, 116.3], auto: 0, flash: 0.5, mag: 6, rate: 0.5, mech: 'none', parts: { Trigger: 'trigger', Hammer: 'aux', Cylinder: 'cylinder' }, groups: { Shroud: 'upper', Brake: 'upper', Frame: 'upper', Sight: 'upper', Decals: 'upper', Under: 'lower', Grip: 'lower', Trigger: 'lower', Hammer: 'lower', Cylinder: 'attach', Gears: 'attach', Cable: 'attach', SightGlass: 'attach' }, hide: [] },
  thc: { label: "THUNDERCATS — beast-head grenade launcher", base: 'rifle', bd: 1, rare: 1, cls: 'launcher', gcol: 0x40e0ff, anchor: [-601.3, -97.2], lt: [-345.2, -124.4], muzzle: [0, 0], sight: [-385, 205], auto: 0, flash: 0.8, mag: 6, rate: 0.75, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Head: 'upper', Body: 'upper', Sight: 'upper', Decals: 'upper', Foregrip: 'lower', Grip: 'lower', Stock: 'lower', Trigger: 'lower', Bore: 'attach', Rails: 'attach', Ring: 'attach' }, hide: [] },
  tmk: { label: "TEAMAKER — bipod battle rifle", base: 'rifle', bd: 1, rare: 1, cls: 'battle', gcol: 0x40e0ff, anchor: [-603.6, -89.3], lt: [-332.0, -120.0], muzzle: [0, 0], sight: [-700.6, 120.7], auto: 0, flash: 0.45, mag: 20, rate: 0.2, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger', Bolt: 'bolt' }, groups: { Muzzle: 'upper', Shroud: 'upper', Receiver: 'upper', Optic: 'upper', Decals: 'upper', Launcher: 'lower', Frame: 'lower', Mag: 'lower', Trigger: 'lower', Bipod: 'lower', Wires: 'attach', Bolt: 'attach', OpticGlass: 'attach' }, hide: [] },
  vgd: { label: "VANGUARD — honeycomb revolver", base: 'pistol', bd: 1, rare: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x40e0ff, anchor: [-433.4, -38.6], muzzle: [0, 0], sight: [-325.8, 72.4], auto: 0, flash: 0.5, mag: 6, rate: 0.5, mech: 'none', parts: { Trigger: 'trigger', Hammer: 'aux', Cylinder: 'cylinder' }, groups: { Shroud: 'upper', Frame: 'upper', Sight: 'upper', Decals: 'upper', Rail: 'upper', Comb: 'lower', TFrame: 'lower', Grip: 'lower', Trigger: 'lower', Hammer: 'lower', Cylinder: 'attach', Core: 'attach', Rod: 'attach', SightGlass: 'attach' }, hide: [] },
  vsp: { label: "VEIST SERPENT — bolt sniper", base: 'rifle', bd: 1, rare: 1, cls: 'sniper', gcol: 0x40e0ff, anchor: [-834.2, -48.0], lt: [-566.4, -50.0], muzzle: [0, 0], sight: [-567.0, 108.8], auto: 0, flash: 0.75, mag: 5, rate: 1.1, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger', Bolt: 'bolt' }, groups: { Barrel: 'upper', Brake: 'upper', Receiver: 'upper', Decals: 'upper', Mount: 'upper', Hand: 'lower', Mag: 'lower', Grip: 'lower', Stock: 'lower', Trigger: 'lower', Scope: 'attach', Bolt: 'attach', ScopeGlass: 'attach' }, hide: [] },
  wdm: { label: "WIDOWMAKER — thumbhole sniper", base: 'rifle', bd: 1, rare: 1, cls: 'sniper', gcol: 0x40e0ff, anchor: [-921.0, -53.1], lt: [-536.0, -45.0], muzzle: [0, 0], sight: [-747.0, 114.5], auto: 0, flash: 0.75, mag: 5, rate: 1.1, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Upper: 'upper', Brake: 'upper', Top: 'upper', Scope: 'upper', Decals: 'upper', Hand: 'lower', Lower: 'lower', Mag: 'lower', Grip: 'lower', Stock: 'lower', Trigger: 'lower', Gas: 'attach', ScopeGlass: 'attach' }, hide: [] },
  wke: { label: "WHACK EM — holo canister carbine", base: 'rifle', bd: 1, rare: 1, cls: 'carbine', gcol: 0x40e0ff, anchor: [-761.1, -58.2], lt: [-370.5, -61.0], muzzle: [0, 0], sight: [-577.4, 71.5], auto: 0.1, flash: 0.3, mag: 30, rate: 0.1, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Hand: 'upper', Brake: 'upper', Receiver: 'upper', Sight: 'upper', Decals: 'upper', Lower: 'lower', Mag: 'lower', Grip: 'lower', Stock: 'lower', Trigger: 'lower', Cells: 'attach', SightGlass: 'attach' }, hide: [] },
  // LEG-BEGIN
  wnf: { label: "WONDERFOUL — AO4-5 suppressed SMG", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'smg', gcol2: 0xc87828, anchor: [-467.0, -39.2], lt: [-256.9, -32.9], muzzle: [0, 0], sight: [-470, 112], auto: 1, flash: 1.9, mag: 40, rate: 0.07, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Can: 'upper', Receiver: 'upper', Optic: 'upper', Lower: 'lower', Trigger: 'lower', Mag: 'lower', Stock: 'attach' }, hide: [] },
  vk3: { label: "VALKYRIE-32 — Valkyr over-under revolver", base: 'pistol', bd: 1, leg: 1, lfx: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x30e8f0, fcol: 0x30e8f0, gcol2: 0x9a9ca2, anchor: [-310.7, -31.7], muzzle: [0, 0], sight: [-255, 47], auto: 0, flash: 2.0, mag: 6, rate: 0.55, mech: 'none', parts: { Cylinder: 'cylinder', Trigger: 'trigger' }, groups: { Barrel: 'upper', Cylinder: 'upper', Rear: 'upper', Frame: 'lower', Trigger: 'lower', Under: 'lower', Grip: 'attach' }, hide: [] },
  upc: { label: "UPPER CLASS — Aegis Core drum rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'ar', gcol: 0xa060ff, fcol: 0xa060ff, gcol2: 0x9a9ca4, anchor: [-411.7, -53.9], lt: [-226.4, -227.0], muzzle: [0, 0], sight: [-496, 94], auto: 1, flash: 2.4, mag: 36, rate: 0.11, mech: 'none', parts: { Trigger: 'trigger', Drum: 'cylinder' }, groups: { Barrel: 'upper', Receiver: 'upper', Optic: 'upper', Frame: 'lower', Trigger: 'lower', Drum: 'lower', Stock: 'attach' }, hide: [] },
  ttr: { label: "TOTALLY TUBULAR ROCKET — First Timer JR-02", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'launcher', gcol: 0x8acc30, fcol: 0x8acc30, gcol2: 0xf07018, anchor: [-764.2, -20.0], lt: [-420.3, -155.8], muzzle: [0, 0], sight: [-527, 75], auto: 0, flash: 2.6, mag: 1, rate: 0.8, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Barrel: 'upper', Receiver: 'upper', Optic: 'upper', Body: 'lower', Trigger: 'lower', Fore: 'lower', Stock: 'attach' }, hide: [] },
  tok: { label: "THE ONE THAT KNOCKS — Voidhawk Model IV", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'launcher', gcol: 0xa050ff, fcol: 0xa050ff, gcol2: 0xc8a058, anchor: [-465.7, -94.0], lt: [-256.2, -365.8], muzzle: [0, 0], sight: [-817, 167], auto: 0, flash: 3.2, mag: 1, rate: 0.8, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Tube: 'upper', Receiver: 'upper', Optic: 'upper', Frame: 'lower', Trigger: 'lower', Fore: 'lower', Rear: 'attach' }, hide: [] },
  tgm: { label: "TARGETMASTER — Voidfall Mark IX", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'ar', gcol: 0xa050ff, fcol: 0xa050ff, gcol2: 0xc8a058, anchor: [-417.4, -20.0], lt: [-229.6, -121.5], muzzle: [0, 0], sight: [-530, 290], auto: 1, flash: 2.2, mag: 30, rate: 0.1, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Barrel: 'upper', Guard: 'upper', Receiver: 'upper', Optic: 'upper', Lower: 'lower', Trigger: 'lower', Mag: 'lower', Stock: 'attach' }, hide: [] },
  sam: { label: "SMALL AND MIGHTY — Voidhawk crystal pistol", base: 'pistol', bd: 1, leg: 1, lfx: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x9a50ff, fcol: 0x9a50ff, gcol2: 0xc8a058, anchor: [-192.1, -56.9], muzzle: [0, 0], sight: [-172, 44], auto: 0, flash: 1.8, mag: 8, rate: 0.7, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Slide: 'upper', Comp: 'upper', Optic: 'upper', Frame: 'lower', Trigger: 'lower', Grip: 'attach' }, hide: [] },
  skm: { label: "SKYMASTER — Aetherborn launcher", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'launcher', gcol: 0x30f4f0, fcol: 0x30f4f0, gcol2: 0x3a2a62, anchor: [-596.7, -117.0], lt: [-587.7, 75.8], muzzle: [0, 0], sight: [-754, 60], auto: 0, flash: 3.0, mag: 1, rate: 0.8, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Tube: 'upper', Handle: 'upper', Optic: 'upper', Receiver: 'lower', Trigger: 'lower', Rear: 'lower', Grips: 'attach' }, hide: [] },
  sho: { label: "SHINING ONE — Aurora Vanguard-7", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'ar', gcol: 0x70f0ff, fcol: 0x70f0ff, gcol2: 0xd8dcec, anchor: [-586.1, -20.0], lt: [-228.6, -73.6], muzzle: [0, 0], sight: [-598, 105], auto: 1, flash: 1.6, mag: 30, rate: 10, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Front: 'upper', Receiver: 'upper', Rail: 'upper', Lower: 'lower', Trigger: 'lower', Mag: 'lower', Stock: 'attach' }, hide: [] },
  rfd: { label: "ROOKIE'S FIRST DEFENDER — Crime-Killer HK-44", base: 'pistol', bd: 1, leg: 1, lfx: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x30e8f8, fcol: 0x30e8f8, gcol2: 0x1e2a48, anchor: [-183.5, -31.1], muzzle: [0, 0], sight: [-157, 17], auto: 0, flash: 1.4, mag: 12, rate: 0.5, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Slide: 'upper', Cell: 'upper', Frame: 'lower', Trigger: 'lower', Light: 'lower', Grip: 'attach' }, hide: [] },
  rk3: { label: "ROCKET III — Celestial Forge launcher", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'launcher', gcol: 0xa050ff, fcol: 0xa050ff, gcol2: 0x9a96b8, anchor: [-579.9, -131.1], lt: [-318.9, -161.8], muzzle: [0, 0], sight: [-680, 146], auto: 0, flash: 3.0, mag: 1, rate: 0.8, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Tube: 'upper', Top: 'upper', Optic: 'upper', Lower: 'lower', Trigger: 'lower', Rear: 'lower', Grips: 'attach' }, hide: [] },
  rew: { label: "READ EM N WEEP — Aegis-6 energy revolver", base: 'pistol', bd: 1, leg: 1, lfx: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x30f0e8, fcol: 0x30f0e8, gcol2: 0x5a3a8a, anchor: [-330.6, -35.5], muzzle: [0, 0], sight: [-257, 42], auto: 0, flash: 2.2, mag: 6, rate: 0.9, mech: 'none', parts: { Hammer: 'aux', Cylinder: 'cylinder', Trigger: 'trigger' }, groups: { Barrel: 'upper', Optic: 'upper', Hammer: 'upper', Frame: 'lower', Cylinder: 'lower', Trigger: 'lower', Grip: 'attach' }, hide: [] },
  rat: { label: "RATGUN — engraved rat-pack pistol", base: 'pistol', bd: 1, leg: 1, lfx: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x30f0ff, fcol: 0x30f0ff, gcol2: 0xa88a58, anchor: [-226.9, -46.4], muzzle: [0, 0], sight: [-205, 46], auto: 0, flash: 1.6, mag: 8, rate: 1.0, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Slide: 'upper', Rats: 'upper', Optic: 'upper', Frame: 'lower', Trigger: 'lower', Grip: 'attach' }, hide: [] },
  rsh: { label: "RADICAL SHOTTY — JR-01 First Timer", base: 'shotgun', bd: 1, leg: 1, lfx: 1, cls: 'pump', gcol: 0x40f0ff, fcol: 0x40f0ff, gcol2: 0x8acc28, anchor: [-593.8, -20.0], lt: [-333.0, -74.5], muzzle: [0, 0], sight: [-576, 50], auto: 0, flash: 1.8, mag: 6, rate: 1.4, mech: 'pump', parts: { Pump: 'pump', Trigger: 'trigger' }, groups: { Barrel: 'upper', Pump: 'upper', Receiver: 'upper', Lower: 'lower', Trigger: 'lower', Stock: 'attach' }, hide: [] },
  pru: { label: "PROPER USE — Vulcan IV launcher", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'launcher', gcol: 0xb060ff, fcol: 0xb060ff, gcol2: 0x9a6a48, anchor: [-588.7, -116.9], lt: [-323.8, -212.9], muzzle: [0, 0], sight: [-684, 142], auto: 0, flash: 2.8, mag: 1, rate: 0.8, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Tube: 'upper', Rail: 'upper', Rear: 'upper', Optic: 'upper', Cradle: 'lower', Receiver: 'lower', Trigger: 'lower', Grips: 'attach' }, hide: [] },
  phm: { label: "PREMUIM HAMMER — Solaris-67 hand cannon", base: 'pistol', bd: 1, leg: 1, lfx: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0xb060ff, fcol: 0xb060ff, gcol2: 0xe4d4c8, anchor: [-494.5, -32.0], muzzle: [0, 0], sight: [-432, 66], auto: 0, flash: 1.6, mag: 6, rate: 2, mech: 'none', parts: { Cylinder: 'cylinder', Trigger: 'trigger' }, groups: { Shroud: 'upper', Lower: 'upper', Coil: 'upper', Frame: 'lower', Cylinder: 'lower', Trigger: 'lower', Grip: 'attach' }, hide: [] },
  prd: { label: "PRECISION DEFINED — Voidstriker marksman", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'marksman', gcol: 0xa050ff, fcol: 0xa050ff, gcol2: 0xc8a058, anchor: [-843.7, -20.0], lt: [-464.1, -69.8], muzzle: [0, 0], sight: [-684, 116], auto: 0, flash: 2.2, mag: 10, rate: 2.5, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Barrel: 'upper', Receiver: 'upper', Optic: 'upper', Bipod: 'upper', Stock: 'lower', Trigger: 'lower', Magazine: 'attach' }, hide: [] },
  pdw: { label: "PORTABLE DEFENSE WEAPON — plasma core pistol", base: 'pistol', bd: 1, leg: 1, lfx: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0xb070ff, fcol: 0xb070ff, gcol2: 0xc0bcd0, anchor: [-245.1, -48.8], muzzle: [0, 0], sight: [-198, 20], auto: 0, flash: 1.0, mag: 14, rate: 4, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Slide: 'upper', Receiver: 'upper', Core: 'upper', Frame: 'lower', Trigger: 'lower', Grip: 'attach' }, hide: [] },
  ptb: { label: "POINT BLANK — Crimson Vanguard pump", base: 'shotgun', bd: 1, leg: 1, lfx: 1, cls: 'pump', gcol: 0x30f0e0, fcol: 0x30f0e0, gcol2: 0xc8a058, anchor: [-684.7, -147.6], lt: [-303.8, -118.6], muzzle: [0, 0], sight: [-683, 34], auto: 0, flash: 1.8, mag: 6, rate: 1.4, mech: 'pump', parts: { Pump: 'pump', Trigger: 'trigger' }, groups: { Body: 'upper', Barrel: 'upper', Optic: 'upper', MagTube: 'lower', Pump: 'lower', Trigger: 'lower', Stock: 'attach', Grip: 'attach' }, hide: [] },
  ptl: { label: "PLATINUM LASER — Voidstrider bullpup laser", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'ar', gcol: 0xa050ff, fcol: 0xa050ff, gcol2: 0xc8a860, anchor: [-617.3, -148.9], lt: [-339.5, -238.9], muzzle: [0, 0], sight: [-606, 77], auto: 1, flash: 1.6, mag: 30, rate: 9, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Nose: 'upper', Tubes: 'upper', Frame: 'upper', Optic: 'upper', Grip: 'lower', Magazine: 'lower', Trigger: 'lower', Stock: 'attach' }, hide: [] },
  pkp: { label: "PACKIN PISTUL — winged energy pistol", base: 'pistol', bd: 1, leg: 1, lfx: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x30f0e0, fcol: 0x30f0e0, gcol2: 0xc8b080, anchor: [-238.0, -26.3], muzzle: [0, 0], sight: [-246, 52], auto: 0, flash: 0.9, mag: 12, rate: 3, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Slide: 'upper', Emitter: 'upper', Shroud: 'upper', Frame: 'lower', Trigger: 'lower', Grip: 'attach' }, hide: [] },
  otb: { label: "ONE OF THE BEST — void pump shotgun", base: 'shotgun', bd: 1, leg: 1, lfx: 1, cls: 'pump', gcol: 0xb060ff, fcol: 0xb060ff, gcol2: 0xc8a050, anchor: [-733.7, -67.0], lt: [-375.0, -63.2], muzzle: [0, 0], sight: [-621, 66], auto: 0, flash: 1.8, mag: 8, rate: 1.4, mech: 'pump', parts: { Pump: 'pump', Trigger: 'trigger' }, groups: { Shield: 'upper', Barrel: 'upper', Receiver: 'upper', Optic: 'upper', MagTube: 'lower', Pump: 'lower', Trigger: 'lower', Grip: 'attach' }, hide: [] },
  nmg: { label: "NO MANS GUN — gryphon PDW", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'smg', gcol: 0x30f0e0, fcol: 0x30f0e0, gcol2: 0xc8a868, anchor: [-417.9, -57.1], lt: [-229.9, -164.3], muzzle: [0, 0], sight: [-361, 96], auto: 1, flash: 1.0, mag: 36, rate: 12, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Upper: 'upper', Shroud: 'upper', Sights: 'upper', Lower: 'lower', Grip: 'lower', Magazine: 'lower', Trigger: 'lower', Stock: 'attach' }, hide: [] },
  nob: { label: "NIGHT OPS BLASTER RIFLE — JR-03 bullpup blaster", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'ar', gcol: 0x40ff60, fcol: 0x40ff60, gcol2: 0xf07a18, anchor: [-525.2, -133.2], lt: [-288.9, -148.2], muzzle: [0, 0], sight: [-532, 48], auto: 1, flash: 1.4, mag: 30, rate: 10, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Body: 'upper', Slide: 'upper', Gearbox: 'upper', Sights: 'upper', Muzzle: 'upper', Fore: 'lower', Grip: 'lower', Magazine: 'lower', Trigger: 'lower', Stock: 'attach' }, hide: [] },
  mmv: { label: "MARKSMAN'S MOST VALUABLE — crimson DMR", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'marksman', gcol: 0xa060ff, fcol: 0xa060ff, gcol2: 0x30e8f0, anchor: [-878.1, -63.1], lt: [-483.0, -211.0], muzzle: [0, 0], sight: [-832, 95], auto: 0, flash: 2.0, mag: 10, rate: 4, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Barrel: 'upper', Suppressor: 'upper', Receiver: 'upper', Optic: 'upper', Grip: 'lower', Magazine: 'lower', Trigger: 'lower', Stock: 'attach' }, hide: [] },
  mtd: { label: "MARCHING TO DAETH — chrono SMG", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'smg', gcol: 0x30f0e0, fcol: 0x30f0e0, gcol2: 0xc8a050, anchor: [-334.4, -49.3], lt: [-183.9, -232.0], muzzle: [0, 0], sight: [-320, 135], auto: 1, flash: 0.9, mag: 40, rate: 13, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Receiver: 'upper', Muzzle: 'upper', Chamber: 'upper', Sights: 'upper', Grip: 'lower', Fore: 'lower', Magazine: 'lower', Trigger: 'lower', Stock: 'attach' }, hide: [] },
  mgj: { label: "MAGNETIC JOY — drum pump shotgun", base: 'shotgun', bd: 1, leg: 1, lfx: 1, cls: 'pump', gcol: 0x30f0e0, fcol: 0x30f0e0, gcol2: 0xc08a78, anchor: [-714.7, -48.6], lt: [-418.2, -30.2], muzzle: [0, 0], sight: [-602, 105], auto: 0, flash: 1.6, mag: 20, rate: 2, mech: 'pump', parts: { Pump: 'pump', Drum: 'cylinder', Trigger: 'trigger' }, groups: { Barrel: 'upper', Brake: 'upper', Receiver: 'upper', Sights: 'upper', MagTube: 'lower', Pump: 'lower', Drum: 'lower', Grip: 'lower', Trigger: 'lower', Stock: 'attach' }, hide: [] },
  mgm: { label: "MAGIC MISSILE — arcane rail launcher", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'ar', gcol: 0x9a4aff, fcol: 0x9a4aff, gcol2: 0xd8b860, anchor: [-491.7, -78.0], lt: [-270.5, -52.2], muzzle: [0, 0], sight: [-360, 60], auto: 0, flash: 2.2, mag: 6, rate: 3, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Blade: 'upper', Core: 'upper', Frame: 'upper', Keel: 'lower', Grip: 'lower', Fore: 'lower', Trigger: 'lower', Stock: 'attach' }, hide: [] },
  lkc: { label: "LEKTRIC C1T1 — star reactor arc rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'ar', gcol: 0x30f0e0, fcol: 0x30f0e0, gcol2: 0xc8a050, anchor: [-586.7, -54.0], lt: [-322.7, -90.0], muzzle: [0, 0], sight: [-468, 129], auto: 1, flash: 1.2, mag: 28, rate: 9, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Shroud: 'upper', Prongs: 'upper', Optic: 'upper', Core: 'upper', Receiver: 'lower', Grip: 'lower', Magazine: 'lower', Trigger: 'lower', Stock: 'attach' }, hide: [] },
  lbt: { label: "LASER BLASTA — pearl coil laser rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'ar', gcol: 0x30f0d0, fcol: 0x30f0d0, gcol2: 0xc8b080, anchor: [-615.0, -67.6], lt: [-338.2, -186.2], muzzle: [0, 0], sight: [-615, 86], auto: 1, flash: 1.2, mag: 24, rate: 8, mech: 'none', parts: { Trigger: 'trigger', Battery: 'mag' }, groups: { Shroud: 'upper', Upper: 'upper', Core: 'upper', Optic: 'upper', Receiver: 'lower', Chassis: 'lower', Grip: 'lower', Trigger: 'lower', Stock: 'attach', Battery: 'attach' }, hide: [] },
  kgp: { label: "KINGSMAN PORTABLE — void over-under cannon", base: 'pistol', bd: 1, leg: 1, lfx: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x8a4aff, fcol: 0x8a4aff, gcol2: 0xc8a050, anchor: [-438.1, 2.6], muzzle: [0, 0], sight: [-365, 69], auto: 0, flash: 1.5, mag: 6, rate: 0.5, mech: 'none', parts: { Trigger: 'trigger', Hammer: 'aux', Cylinder: 'cylinder' }, groups: { Barrel: 'upper', Optic: 'upper', Under: 'upper', Frame: 'lower', Grip: 'lower', Trigger: 'lower', Hammer: 'lower', Cylinder: 'attach' }, hide: [] },
  jsm: { label: "JERUSULEM — chameleon skeletal PDW", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'smg', gcol: 0x30f0e0, fcol: 0x30f0e0, gcol2: 0xc8a058, anchor: [-361.8, -48.3], lt: [-199.0, -204.4], muzzle: [0, 0], sight: [-236, 104], auto: 1, flash: 0.9, mag: 30, rate: 13, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Receiver: 'upper', Barrel: 'upper', Optic: 'upper', Fold: 'upper', Frame: 'lower', Grip: 'lower', Magazine: 'lower', Trigger: 'lower', Stock: 'attach' }, hide: [] },
  jkg: { label: "JACKKER GUN — navy & gold carbine", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'ar', gcol: 0x30e8f0, fcol: 0x30e8f0, gcol2: 0xc0a060, anchor: [-664.1, -46.8], lt: [-315.3, -48.5], muzzle: [0, 0], sight: [-570, 96], auto: 1, flash: 1.2, mag: 30, rate: 10, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Handguard: 'upper', Upper: 'upper', Barrel: 'upper', Optic: 'upper', Lower: 'lower', Grip: 'lower', Magazine: 'lower', Trigger: 'lower', Stock: 'attach' }, hide: [] },
  imc: { label: "IMPROVISED COUNTERMEASURES — cobalt SMG", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'smg', gcol: 0x9a3aff, fcol: 0x9a3aff, gcol2: 0x30e8f0, anchor: [-402.3, -39.6], lt: [-221.3, -217.6], muzzle: [0, 0], sight: [-370, 94], auto: 1, flash: 1.0, mag: 32, rate: 11, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Receiver: 'upper', Fore: 'upper', Barrel: 'upper', Optic: 'upper', Grip: 'lower', Magazine: 'lower', Trigger: 'lower', Stock: 'attach' }, hide: [] },
  hgg: { label: "HIGH GRADE GRADUATE — bullpup marksman", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'marksman', gcol: 0x30f0e0, fcol: 0x30f0e0, gcol2: 0xc8a050, anchor: [-592.0, -53.7], lt: [-279.4, -16.1], muzzle: [0, 0], sight: [-517, 92], auto: 0, flash: 1.6, mag: 12, rate: 2.2, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Handguard: 'upper', Receiver: 'upper', Scope: 'upper', Grip: 'lower', Magazine: 'lower', Trigger: 'lower', Stock: 'attach', Muzzle: 'attach' }, hide: [] },
  gti: { label: "GIGANTIC IRON — blued long hand cannon", base: 'pistol', bd: 1, leg: 1, lfx: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x30f0e0, fcol: 0x30f0e0, gcol2: 0xb88a5a, anchor: [-384.9, -15.6], muzzle: [0, 0], sight: [-299, 61], auto: 0, flash: 1.5, mag: 6, rate: 0.5, mech: 'none', parts: { Trigger: 'trigger', Hammer: 'aux', Cylinder: 'cylinder' }, groups: { Barrel: 'upper', Optic: 'upper', Frame: 'lower', Grip: 'lower', Trigger: 'lower', Hammer: 'lower', Cylinder: 'attach' }, hide: [] },
  gdn: { label: "GENEROUS DONATOR — violet & gold void hand cannon", base: 'pistol', bd: 1, leg: 1, lfx: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0xa040ff, fcol: 0xa040ff, gcol2: 0xc8a050, anchor: [-359.3, -21.8], muzzle: [0, 0], sight: [-268, 57], auto: 0, flash: 1.4, mag: 6, rate: 0.45, mech: 'none', parts: { Trigger: 'trigger', Hammer: 'aux', Cylinder: 'cylinder' }, groups: { Barrel: 'upper', Shroud: 'upper', Optic: 'upper', Frame: 'lower', Grip: 'lower', Trigger: 'lower', Hammer: 'lower', Cylinder: 'attach' }, hide: [] },
  fou: { label: "FINEST OF USES — pearl & rose-gold energy rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'ar', gcol: 0x40f0ff, fcol: 0x40f0ff, gcol2: 0xc8968a, anchor: [-654.0, -81.9], lt: [-289.7, -46.6], muzzle: [0, 0], sight: [-531, 92], auto: 1, flash: 1.2, mag: 30, rate: 0.09, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Body: 'upper', Optic: 'upper', Grip: 'lower', Magazine: 'lower', Trigger: 'lower', Handguard: 'lower', Stock: 'attach', Cap: 'attach' }, hide: [] },
  ftl: { label: "FINE TOOLED — engraved teal & brass SMG", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'smg', gcol: 0x30f0ff, fcol: 0x30f0ff, gcol2: 0xc8a25a, anchor: [-324.9, -57.8], lt: [-160.5, -87.1], muzzle: [0, 0], sight: [-244, 101], auto: 1, flash: 1.0, mag: 32, rate: 0.07, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Shroud: 'upper', Receiver: 'upper', Optic: 'upper', Grip: 'lower', Magazine: 'lower', Trigger: 'lower', Foregrip: 'lower', Stock: 'attach', Muzzle: 'attach' }, hide: [] },
  fcb: { label: "FACE BLASTER — plasma pump shotgun", base: 'shotgun', bd: 1, leg: 1, lfx: 1, cls: 'pump', gcol: 0x9a40ff, fcol: 0x9a40ff, gcol2: 0xffa030, anchor: [-743.6, -84.0], lt: [-258.8, -67.7], muzzle: [0, 0], sight: [-680, 40], auto: 0, flash: 2.2, mag: 6, rate: 1.0, mech: 'pump', parts: { Pump: 'pump', Trigger: 'trigger' }, groups: { Shroud: 'upper', Receiver: 'upper', Pump: 'lower', Tube: 'lower', Grip: 'lower', Trigger: 'lower', Stock: 'attach' }, hide: [] },
  dkh: { label: "DUCK HUNTA — rope-lashed twin-bore hunting rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'sniper', gcol: 0xff4020, fcol: 0xff4020, gcol2: 0xffa060, anchor: [-1081.9, -72.4], lt: [-595.1, -82.8], muzzle: [0, 0], sight: [-958, 120], auto: 0, flash: 1.6, mag: 5, rate: 1.1, mech: 'none', parts: { Trigger: 'trigger', Bolt: 'bolt' }, groups: { Barrels: 'upper', Planks: 'upper', Scope: 'upper', Decals: 'upper', Receiver: 'lower', Grip: 'lower', Trigger: 'lower', Magazine: 'lower', Stock: 'attach', Wraps: 'attach', Trinkets: 'attach', Bolt: 'attach' }, hide: [] },
  ddo: { label: "DIDDLY DOO — violet-coil bullpup plasma rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'ar', gcol: 0xa040ff, fcol: 0xa040ff, gcol2: 0xc880ff, anchor: [-661.4, -78.0], lt: [-300.0, -51.3], muzzle: [0, 0], sight: [-725, 110], auto: 1, flash: 1.2, mag: 30, rate: 0.095, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Muzzle: 'upper', Handguard: 'upper', Sight: 'upper', Decals: 'upper', Receiver: 'lower', Grip: 'lower', Trigger: 'lower', Coil: 'lower', Stock: 'attach' }, hide: [] },
  dgm: { label: "DAD GUM — pearl & bronze plasma hand cannon", base: 'pistol', bd: 1, leg: 1, lfx: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0xa040ff, fcol: 0xa040ff, gcol2: 0xc070ff, anchor: [-298.4, -32.4], muzzle: [0, 0], sight: [-239, 37], auto: 0, flash: 2.2, mag: 6, rate: 0.42, mech: 'none', parts: { Trigger: 'trigger', Cylinder: 'cylinder', Hammer: 'aux' }, groups: { Shroud: 'upper', Rib: 'upper', Sights: 'upper', Decals: 'upper', Frame: 'lower', Grip: 'lower', Trigger: 'lower', Lug: 'lower', Cylinder: 'attach', Hammer: 'attach' }, hide: [] },
  cnb: { label: "CANNONBLASTER — violet-gold coil shotgun", base: 'shotgun', bd: 1, leg: 1, lfx: 1, cls: 'pump', gcol: 0x30f0e8, fcol: 0x30f0e8, gcol2: 0x60ffe0, anchor: [-720.5, -71.5], lt: [-440.8, -102.0], muzzle: [0, 0], sight: [-644, 82], auto: 0, flash: 2.8, mag: 6, rate: 1.2, mech: 'pump', parts: { Trigger: 'trigger', Pump: 'pump' }, groups: { Body: 'upper', Plates: 'upper', Decals: 'upper', Receiver: 'lower', Grip: 'lower', Trigger: 'lower', Pump: 'lower', Stock: 'attach', Chamber: 'attach', Jaw: 'attach' }, hide: [] },
  brb: { label: "BREACHER BLASTER — violet-core engraved pump shotgun", base: 'shotgun', bd: 1, leg: 1, lfx: 1, cls: 'pump', gcol: 0xb050ff, fcol: 0xb050ff, gcol2: 0xd080ff, anchor: [-837.1, -56.0], lt: [-298.5, -30.0], muzzle: [0, 0], sight: [-620, 48], auto: 0, flash: 2.6, mag: 8, rate: 1.0, mech: 'pump', parts: { Trigger: 'trigger', Pump: 'pump' }, groups: { Barrel: 'upper', Shield: 'upper', Sights: 'upper', Decals: 'upper', Receiver: 'lower', Grip: 'lower', Trigger: 'lower', Pump: 'lower', Stock: 'attach', MagTube: 'attach' }, hide: [] },
  bdl: { label: "BOOMDILE — croc-jaw scrap rocket launcher", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'launcher', gcol: 0xff7a20, fcol: 0xff7a20, gcol2: 0x7aff50, anchor: [-698.5, -97.8], lt: [-212.8, -77.0], muzzle: [0, 0], sight: [-860, 222], auto: 0, flash: 2.6, mag: 1, rate: 1.0, mech: 'none', parts: { Trigger: 'trigger', Drum: 'cylinder' }, groups: { Tube: 'upper', Jaw: 'upper', Sight: 'upper', Decals: 'upper', Receiver: 'lower', Grip: 'lower', Trigger: 'lower', Foregrip: 'lower', Stock: 'attach', Trinkets: 'attach', Drum: 'attach' }, hide: [] },
  bkc: { label: "BLACK CLANKER — cyan-drum combat shotgun", base: 'shotgun', bd: 1, leg: 1, lfx: 1, cls: 'pump', gcol: 0x30f0e0, fcol: 0x30f0e0, gcol2: 0x40d8ff, anchor: [-799.2, -81.1], lt: [-451.8, -60.0], muzzle: [0, 0], sight: [-754, 72], auto: 0, flash: 2.8, mag: 12, rate: 1.1, mech: 'pump', parts: { Trigger: 'trigger', Pump: 'pump', Drum: 'cylinder' }, groups: { Shroud: 'upper', Upper: 'upper', Sights: 'upper', Decals: 'upper', Receiver: 'lower', Grip: 'lower', Trigger: 'lower', Pump: 'lower', Drum: 'attach', Stock: 'attach' }, hide: [] },
  bab: { label: "BIG AZZ BUSTA! — gold-pinstripe rocket launcher", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'launcher', gcol: 0xff9a30, fcol: 0xff9a30, gcol2: 0xff6a20, anchor: [-767.0, -167.0], lt: [-480.4, -114.5], muzzle: [0, 0], sight: [-604, 117], auto: 0, flash: 1.0, mag: 1, rate: 0.9, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Tube: 'upper', Handle: 'upper', Scope: 'upper', Decals: 'upper', Receiver: 'lower', Grip: 'lower', Trigger: 'lower', Rail: 'lower', Breech: 'attach', Foregrip: 'attach' }, hide: [] },
  bcb: { label: "BEARCAT BLOWER — panther-head grenade launcher", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'launcher', gcol: 0xffb030, fcol: 0xffb030, gcol2: 0xffe070, anchor: [-603.3, -79.3], lt: [-349.5, -112.0], muzzle: [0, 0], sight: [-359.0, 184.0], auto: 0, flash: 1.0, mag: 4, rate: 0.75, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Head: 'upper', Wings: 'upper', Sight: 'upper', Decals: 'upper', Body: 'lower', Grip: 'lower', Trigger: 'lower', Stock: 'lower', Foregrip: 'attach', Grille: 'attach' }, hide: [] },
  ana: { label: "ANACONDREAD — void-coil pump shotgun", base: 'shotgun', bd: 1, leg: 1, lfx: 1, cls: 'pump', gcol: 0xa040ff, fcol: 0xa040ff, gcol2: 0x9060ff, anchor: [-739.4, -75.2], lt: [-272.8, -72.9], muzzle: [0, 0], sight: [-576.0, 92.0], auto: 0, flash: 0.75, mag: 6, rate: 0.85, mech: 'pump', parts: { Trigger: 'trigger', Pump: 'pump' }, groups: { Shroud: 'upper', Optic: 'upper', Decals: 'upper', Receiver: 'lower', Grip: 'lower', Trigger: 'lower', Stock: 'lower', Pump: 'attach', Brakes: 'attach' }, hide: [] },
  asr: { label: "A.S.R — auto-aim storm sniper ray", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'sniper', gcol: 0x40c8ff, fcol: 0x40c8ff, gcol2: 0xff3030, anchor: [-1084.8, -104.3], lt: [-603.8, -72.0], muzzle: [0, 0], sight: [-966.0, 95.0], auto: 0, flash: 0.85, mag: 5, rate: 1.15, mech: 'none', parts: { Battery: 'mag', Trigger: 'trigger', Mag: 'mag' }, groups: { Suppressor: 'upper', Scope: 'upper', Battery: 'upper', Decals: 'upper', Receiver: 'lower', Grip: 'lower', Trigger: 'lower', Stock: 'lower', Mag: 'lower', Handguard: 'attach', Lines: 'attach' }, hide: [] },
  art: { label: "ARTHUR'S BLADE — mossy stone relic revolver", base: 'pistol', bd: 1, leg: 1, lfx: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x60d8ff, fcol: 0x60d8ff, gcol2: 0xffc040, anchor: [-251.8, -17.9], muzzle: [0, 0], sight: [-207.0, 48.0], auto: 0, flash: 0.5, mag: 6, rate: 0.5, mech: 'none', parts: { Trigger: 'trigger', Cylinder: 'cylinder' }, groups: { Barrel: 'upper', Reliquary: 'upper', Decals: 'upper', Frame: 'lower', Grip: 'lower', Trigger: 'lower', Cylinder: 'attach', Spikes: 'attach' }, hide: [] },
  vov: { label: "VICTORY OF VICTORIES — LED racing-stripe hand cannon", base: 'pistol', bd: 1, leg: 1, lfx: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0xff40c0, fcol: 0xff40c0, gcol2: 0xff60d0, anchor: [-261.2, -32.9], muzzle: [0, 0], sight: [-197.8, 40.0], auto: 0, flash: 0.5, mag: 12, rate: 0.5, mech: 'none', parts: { Trigger: 'trigger', Cylinder: 'cylinder' }, groups: { Slide: 'upper', Optic: 'upper', Decals: 'upper', Frame: 'lower', Grip: 'lower', Trigger: 'lower', Shroud: 'lower', Cylinder: 'attach' }, hide: [] },
  sgf: { label: "SPECIAL GIFT — floral void rocket sidearm", base: 'pistol', bd: 1, leg: 1, lfx: 1, cls: 'launcher', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x9a40ff, fcol: 0x9a40ff, gcol2: 0xff8a40, anchor: [-270.9, -38.1], muzzle: [0, 0], sight: [-106.0, 50.0], auto: 0, flash: 1.0, mag: 3, rate: 0.9, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Body: 'upper', Optic: 'upper', Decals: 'upper', Rear: 'lower', Grip: 'lower', Trigger: 'lower', Jaw: 'lower', Cask: 'attach' }, hide: [] },
  snp: { label: "SN1PR-EXE — coil-pack carbon sniper", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'sniper', gcol: 0xff9a20, fcol: 0xff9a20, gcol2: 0xb040ff, anchor: [-1056.9, -49.2], lt: [-581.3, -64.7], muzzle: [0, 0], sight: [-810.0, 108.0], auto: 0, flash: 0.85, mag: 5, rate: 1.15, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Shroud: 'upper', Optic: 'upper', Decals: 'upper', Receiver: 'lower', Grip: 'lower', Trigger: 'lower', Stock: 'lower', Mag: 'lower', Coils: 'attach', Canister: 'attach', Lines: 'attach' }, hide: [] },
  sht: { label: "SHTGN-EXE — strapped-cell carbon pump shotgun", base: 'shotgun', bd: 1, leg: 1, lfx: 1, cls: 'pump', gcol: 0xffa020, fcol: 0xffa020, gcol2: 0xffd040, anchor: [-692.5, -43.5], lt: [-321.0, -49.8], muzzle: [0, 0], sight: [-612.0, 80.0], auto: 0, flash: 0.75, mag: 6, rate: 0.85, mech: 'pump', parts: { Trigger: 'trigger', Pump: 'pump' }, groups: { Shroud: 'upper', Cells: 'upper', Decals: 'upper', Receiver: 'lower', Grip: 'lower', Trigger: 'lower', Stock: 'lower', Pump: 'attach', Lower: 'attach', Lines: 'attach' }, hide: [] },
  stn: { label: "SATANUS — crimson energy-weave revolver", base: 'pistol', bd: 1, leg: 1, lfx: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x40f0ff, fcol: 0x40f0ff, gcol2: 0xff3080, anchor: [-234.3, -53.0], muzzle: [0, 0], sight: [-195.0, 23.0], auto: 0, flash: 0.5, mag: 6, rate: 0.5, mech: 'none', parts: { Trigger: 'trigger', Cylinder: 'cylinder' }, groups: { Slide: 'upper', Rear: 'upper', Decals: 'upper', Frame: 'lower', Grip: 'lower', Trigger: 'lower', Rail: 'lower', Cylinder: 'attach', Muzzle: 'attach' }, hide: [] },
  abd: { label: "ABBADON — void-core sniper", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'sniper', gcol: 0xc050ff, fcol: 0xc050ff, anchor: [-868, -80], lt: [-625, -95], muzzle: [0, 0], sight: [-727, 72], auto: 0, flash: 0.8, mag: 5, rate: 1.1, mech: 'none', parts: { Bolt: 'bolt', Mag: 'mag', Trigger: 'trigger' }, groups: { Muzzle: 'upper', Frame: 'upper', Core: 'upper', Receiver: 'upper', Scope: 'upper', Decals: 'upper', Rail: 'lower', Stock: 'lower', Lower: 'lower', Bolt: 'lower', Mag: 'attach', Trigger: 'attach' }, hide: [] },
  azz: { label: "AZAZEL — void heavy grenade launcher", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'launcher', gcol: 0xb048ff, fcol: 0xb048ff, anchor: [-883, -96], lt: [-654, -125], muzzle: [0, 0], sight: [-743, 92], auto: 0, flash: 1.0, mag: 12, rate: 0.75, mech: 'none', parts: { Drum: 'cylinder', Trigger: 'trigger' }, groups: { Muzzle: 'upper', Shroud: 'upper', Core: 'upper', Receiver: 'upper', Sight: 'upper', Decals: 'upper', Rail: 'lower', Fore: 'lower', Grip: 'lower', Stock: 'lower', Drum: 'attach', Trigger: 'attach' }, hide: [] },
  bel: { label: "BELIAL — energy-lattice pump shotgun", base: 'shotgun', bd: 1, leg: 1, lfx: 1, cls: 'pump', gcol: 0xff40c0, fcol: 0xff40c0, anchor: [-707, -80], lt: [-310, -110], muzzle: [0, 0], sight: [-358.9, 55.9], auto: 0, flash: 0.75, mag: 6, rate: 0.85, mech: 'pump', parts: { Pump: 'pump', Trigger: 'trigger' }, groups: { Muzzle: 'upper', Rail: 'upper', Shroud: 'upper', Core: 'upper', Receiver: 'upper', Decals: 'upper', Bracket: 'lower', Grip: 'lower', Stock: 'lower', Pump: 'attach', Trigger: 'attach' }, hide: [] },
  bls: { label: "DA BLASTOO — scrap-built box blaster", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'carbine', gcol: 0x40f0e0, fcol: 0x40f0e0, anchor: [-700, -130], lt: [-360, -120], muzzle: [0, 0], sight: [-535, 78], auto: 0.12, flash: 0.6, mag: 24, rate: 0.12, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Body: 'upper', Rope: 'upper', Tags: 'upper', Caps: 'upper', Decals: 'upper', Sight: 'upper', Coil: 'lower', Stock: 'lower', Grip: 'lower', Mag: 'attach', Trigger: 'attach' }, hide: [] },
  hol: { label: "HAND OF THE LAW — HK-44 peacekeeper revolver", base: 'pistol', bd: 1, leg: 1, lfx: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x40d8ff, fcol: 0x40d8ff, gcol2: 0xff2a2a, anchor: [-339.5, -21.5], muzzle: [0, 0], sight: [-300, 49.2], auto: 0, flash: 0.5, mag: 6, rate: 0.5, mech: 'none', parts: { Trigger: 'trigger', Hammer: 'aux', Cylinder: 'cylinder' }, groups: { Shroud: 'upper', Truss: 'upper', Body: 'upper', Frame: 'upper', Decals: 'upper', Grip: 'lower', Guard: 'lower', Butt: 'lower', Trigger: 'lower', Hammer: 'lower', Cylinder: 'attach', Sight: 'attach' }, hide: [] },
  ezm: { label: "EZMG-EXE — copper cell SMG", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'smg', gcol: 0xff8a1a, fcol: 0xff8a1a, anchor: [-446, -119], lt: [-157, -153], muzzle: [0, -58], sight: [-184, 99], auto: 0.07, flash: 0.35, mag: 45, rate: 0.07, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger', Drum: 'cylinder' }, groups: { Shroud: 'upper', Cells: 'upper', Receiver: 'upper', Barrel: 'upper', Decals: 'upper', Frame: 'lower', Well: 'lower', Stock: 'lower', Pipes: 'lower', Mag: 'attach', Trigger: 'attach', Drum: 'attach', Sight: 'attach', Coil: 'attach' }, hide: [] },
  crs: { label: "CRIME STOPPER — candy-blue bullpup rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'ar', gcol: 0xffb900, fcol: 0xffb900, anchor: [-640, -90], lt: [-300, -70], muzzle: [0, 0], sight: [-499.2, 91.0], auto: 0.08, flash: 0.4, mag: 30, rate: 0.08, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Barrel: 'upper', Slide: 'upper', Optic: 'upper', Decals: 'upper', Chassis: 'lower', Stock: 'lower', Mag: 'attach', Trigger: 'attach', Handle: 'attach' }, hide: [] },
  cel: { label: "CELEBRATION OF WAR — arc trace rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'ar', gcol: 0xff3cd8, fcol: 0xff3cd8, anchor: [-690, -95], lt: [-330, -50], muzzle: [0, 0], sight: [-480, 91], auto: 0.06, flash: 0.35, mag: 60, rate: 0.06, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Prongs: 'upper', Cowl: 'upper', Receiver: 'upper', Emblem: 'upper', Decals: 'upper', Stock: 'lower', Mag: 'attach', Trigger: 'attach' }, hide: [] },
  asm: { label: "ASMODEUS — pressure-canister sniper", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'sniper', gcol: 0x7cff7a, fcol: 0x7cff7a, anchor: [-1028, -34], lt: [-640, -38], muzzle: [0, 0], sight: [-922, 64], auto: 0, flash: 0.85, mag: 5, rate: 1.15, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Shroud: 'upper', Barrel: 'upper', Handguard: 'upper', Receiver: 'upper', Scope: 'upper', Decals: 'upper', Canister: 'lower', Lower: 'lower', Stock: 'lower', Mag: 'attach', Trigger: 'attach' }, hide: [] },
  hpt: { label: "HAPPY TIMES — LOT-49 fusion rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'fusion', gcol: 0xff40e0, fcol: 0xff40e0, gcol2: 0x4f8cff, fireAt: 30, burst: [5, 0.045], anchor: [-503.3, -75.7], lt: [-190, -92], muzzle: [0, 0], sight: [-449, 112.5], auto: 0, flash: 0.6, mag: 25, rate: 0.9, mech: 'none', parts: { Battery: 'mag', Trigger: 'trigger' }, groups: { Shroud: 'upper', Muzzle: 'upper', Handle: 'upper', Receiver: 'upper', Crest: 'upper', Decals: 'upper', RearBlock: 'upper', Lower: 'lower', Stock: 'lower', LowerBar: 'lower', Grip: 'lower', Guard: 'lower', Tubes: 'lower', Battery: 'attach', Trigger: 'attach' }, hide: [] },
  pain: { label: "HERE COMES THE PAIN — vented bullpup auto rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'ar', gcol: 0xff2a3c, fcol: 0xff2a3c, gcol2: 0x3c8cff, anchor: [-447.6, -42.6], lt: [-251.4, -66.2], muzzle: [0, 0], sight: [-399.6, 78.6], auto: 0.085, flash: 0.4, mag: 36, rate: 0.085, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Body: 'upper', Jacket: 'upper', Barrel: 'upper', Tubes: 'upper', Cyls: 'upper', Loop: 'upper', Blocks: 'upper', Trim: 'upper', Decals: 'upper', Handguard: 'lower', Housing: 'lower', Grip: 'lower', Foregrip: 'lower', Well: 'lower', Butt: 'lower', Mag: 'attach', Trigger: 'attach', Sight: 'attach' }, hide: [] },
  ofb: { label: "OFFICERS BELOVED — navy tactical pump shotgun", base: 'shotgun', bd: 1, leg: 1, lfx: 1, cls: 'pump', gcol: 0x22d4e0, fcol: 0x22d4e0, gcol2: 0xff2a2a, anchor: [-693.0, -84.0], lt: [-352.0, -80.0], muzzle: [0, 0], sight: [-649.5, 49.0], auto: 0, flash: 0.75, mag: 7, rate: 0.85, mech: 'pump', parts: { Trigger: 'trigger', Pump: 'pump' }, groups: { Barrel: 'upper', Upper: 'upper', Receiver: 'upper', Sight: 'upper', Decals: 'upper', Tube: 'lower', Stock: 'lower', Grip: 'lower', Trigger: 'lower', Pump: 'attach' }, hide: [] },
  mxs: { label: "MAX SECURITY — six-shot riot drum launcher", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'launcher', gcol: 0x30e8ff, fcol: 0x30e8ff, gcol2: 0xff2a3a, anchor: [-720.0, -100.0], lt: [-300.0, -110.0], muzzle: [0, 0], sight: [-589.4, 93.1], auto: 0, flash: 1.0, mag: 6, rate: 0.55, mech: 'none', parts: { Trigger: 'trigger', Drum: 'cylinder' }, groups: { Brake: 'upper', Upper: 'upper', Optic: 'upper', Decals: 'upper', Rear: 'lower', Stock: 'lower', Grip: 'lower', Frame: 'lower', Foregrip: 'lower', Trigger: 'lower', Drum: 'attach' }, hide: [] },
  lcf: { label: "LUCIFER — arc-core crimson energy auto rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'ar', gcol: 0xc060ff, fcol: 0xc060ff, anchor: [-650.0, -70.0], lt: [-260.0, -62.0], muzzle: [0, 0], sight: [-560.0, 104.0], auto: 0.08, flash: 0.4, mag: 36, rate: 0.08, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Brake: 'upper', Core: 'upper', Receiver: 'upper', Sight: 'upper', Rod: 'upper', Decals: 'upper', Rail: 'lower', Lower: 'lower', Grip: 'lower', Stock: 'lower', Trigger: 'lower', Mag: 'attach' }, hide: [] },
  r3v: { label: "R3V0LV3R — HAMMR-EXE copper-core revolver", base: 'pistol', bd: 1, leg: 1, lfx: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0xffa030, fcol: 0xffa030, gcol2: 0xffc040, anchor: [-346.8, 2.1], muzzle: [0, 0], sight: [-226.9, 56.0], auto: 0, flash: 0.5, mag: 6, rate: 0.5, mech: 'none', parts: { Trigger: 'trigger', Cylinder: 'cylinder' }, groups: { Shroud: 'upper', Strap: 'upper', Cells: 'upper', Decals: 'upper', Frame: 'lower', Grip: 'lower', Trigger: 'lower', Rail: 'lower', Cylinder: 'attach', Lines: 'attach' }, hide: [] },
  pcm: { label: "PEACEMAKER — navy SWAT badge assault rifle", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'ar', gcol: 0x40e8ff, fcol: 0x40e8ff, gcol2: 0xff2a2a, anchor: [-581.7, -71.6], lt: [-319.9, -110.4], muzzle: [0, 0], sight: [-509.0, 46.0], auto: 0.09, flash: 0.45, mag: 30, rate: 0.09, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Barrel: 'upper', Guard: 'upper', Receiver: 'upper', Optic: 'upper', Rear: 'upper', Decals: 'upper', Lower: 'lower', Grip: 'lower', Trigger: 'lower', Mag: 'lower', Stock: 'attach' }, hide: [] },
  pkh: { label: "PACKIN HEAT — navy filigree canister energy pistol", base: 'pistol', bd: 1, leg: 1, lfx: 1, cls: 'carbine', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x2ae0d8, fcol: 0x2ae0d8, gcol2: 0xff2a2a, anchor: [-194.9, -52.2], muzzle: [0, 0], sight: [-207.0, 32.0], auto: 0, flash: 0.45, mag: 14, rate: 0.2, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Shroud: 'upper', Receiver: 'upper', Rear: 'upper', Sight: 'upper', Decals: 'upper', Frame: 'lower', Grip: 'lower', Trigger: 'lower', Canister: 'attach' }, hide: [] },
  lhu: { label: "LIL HUSTLA — candy-blue lowrider pistol", base: 'pistol', bd: 1, leg: 1, lfx: 1, cls: 'carbine', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0xffb84a, fcol: 0xffb84a, gcol2: 0xff7a1a, anchor: [-174.0, -39.0], muzzle: [0, 0], sight: [-187.0, 17.6], auto: 0, flash: 0.4, mag: 17, rate: 0.16, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Slide: 'upper', Sights: 'upper', Decals: 'upper', Frame: 'lower', Grip: 'lower', Trigger: 'lower', Controls: 'lower', Mag: 'attach' }, hide: [] },
  lbs: { label: "LIL BESSIE — Old Gatler rope-wrapped heavy MG", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'ar', gcol: 0xff7a2a, fcol: 0xff7a2a, anchor: [-917.2, -90.4], lt: [-514.1, -73.1], muzzle: [0, 0], sight: [-821.0, 110.0], auto: 0.075, flash: 0.55, mag: 100, rate: 0.075, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Jacket: 'upper', Receiver: 'upper', Rope: 'upper', Flag: 'upper', Sight: 'upper', Decals: 'upper', Handguard: 'lower', Stock: 'lower', Grip: 'lower', Guard: 'lower', Trigger: 'lower', Mag: 'attach' }, hide: [] },
  knm: { label: "KNIGHTMARE — Thunderhawk turbine rocket launcher", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'launcher', gcol: 0x40e8ff, fcol: 0x40e8ff, gcol2: 0x7fd8ff, anchor: [-510.3, -77.4], lt: [-210.3, -145.4], muzzle: [0, 0], sight: [-474.0, 100.0], auto: 0, flash: 1.0, mag: 4, rate: 0.9, mech: 'none', parts: { Trigger: 'trigger' }, groups: { Frame: 'upper', Hull: 'upper', Core: 'upper', Skid: 'upper', Optic: 'upper', Mech: 'upper', Decals: 'upper', Lower: 'lower', Guard: 'lower', Grip: 'lower', Stock: 'lower', Foregrip: 'lower', Trigger: 'lower', Spine: 'lower', Tube: 'attach', Bell: 'attach' }, hide: [] },
  irbk: { label: "I-RIFLE BLACK — I-Rifle Pro smart carbine", base: 'rifle', bd: 1, leg: 1, lfx: 1, cls: 'ar', gcol: 0x3cf2ff, fcol: 0x3cf2ff, anchor: [-585.0, -71.2], lt: [-241.2, -33.0], muzzle: [0, 0], sight: [-562.0, 80.0], auto: 0.09, flash: 0.35, mag: 30, rate: 0.09, mech: 'none', parts: { Trigger: 'trigger', Mag: 'mag' }, groups: { Body: 'upper', Housing: 'upper', Barrel: 'upper', Cover: 'upper', Rail: 'upper', Pods: 'upper', Rod: 'upper', Irons: 'upper', HoloGlass: 'upper', Decals: 'upper', Lower: 'lower', Handguard: 'lower', Grip: 'lower', Trigger: 'lower', Stock: 'lower', Pad: 'lower', Mag: 'attach' }, hide: [] },
  icn: { label: "I-CANNON — I-Volver Pro translucent smart revolver", base: 'pistol', bd: 1, leg: 1, lfx: 1, cls: 'hcannon', ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, gcol: 0x30f0e0, fcol: 0x30f0e0, gcol2: 0x46ff8c, anchor: [-324.3, -37.4], muzzle: [0, 0], sight: [-276.2, 29.0], auto: 0, flash: 0.5, mag: 6, rate: 0.5, mech: 'none', parts: { Trigger: 'trigger', Hammer: 'aux', Cylinder: 'cylinder' }, groups: { Slide: 'upper', Rail: 'upper', Module: 'upper', Shroud: 'upper', Strap: 'upper', Decals: 'upper', Frame: 'lower', Pcb: 'lower', Guard: 'lower', Grip: 'lower', Trigger: 'lower', Hammer: 'lower', Latch: 'lower', Cylinder: 'attach' }, hide: [] },
  // LEG-END
  ran: { label: 'RUSTY AZZ NUKE — scrap rocket launcher', base: 'rifle', bd: 1, anchor: [-679, -122], lt: [-409, -122], muzzle: [0, 0], sight: [-739.1, 142.5], auto: 0, flash: 0.9, mag: 1, fcol: 0xffa040, rate: 1.2, mech: 'none', parts: { Mag: 'mag', Trigger: 'trigger' }, groups: { Tube: 'upper', Casing: 'upper', Armour: 'upper', Decals: 'upper', Lower: 'lower', Grip: 'lower', Fore: 'lower', Truss: 'lower', Straps: 'attach' }, hide: [] },
};
const ANCH = { rifle: [8, -32], shotgun: [-8, -40], charge: [-34, -36], revolver: [-30, -45], pistol: [20, -11] };   // pistol: right palm + the (-31, +30) palm->anchor offset measured on rifle and revolver   // base guns' grip points (Blender mm)
const ORDER = Object.keys(GUNS);
const LOWER = /^mixamorig(Hips|(Left|Right)(UpLeg|Leg|Foot|ToeBase|Toe_End))$/;   // Mixamo skeleton (three strips the ':')
const SPINE = /^mixamorig(Spine\d?|Neck|Head)$/;
const FPS = 60;

// ---------------------------------------------------------------- renderer / scene
const canvas = document.getElementById('c');
// performance profile: default is light (1x resolution, hard 1024 shadows, no MSAA on high-DPI); ?hq restores the old heavy settings
const HQ = location.search.includes('hq');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: HQ || devicePixelRatio < 1.5, powerPreference: 'high-performance' });
renderer.setPixelRatio(HQ ? Math.min(devicePixelRatio, 2) : 1); renderer.shadowMap.enabled = true; renderer.shadowMap.type = HQ ? THREE.PCFSoftShadowMap : THREE.PCFShadowMap;
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.0;
const scene = new THREE.Scene(); scene.background = new THREE.Color(0x1b1e22); scene.fog = new THREE.Fog(0x1b1e22, 18, 45);
scene.environment = new THREE.PMREMGenerator(renderer).fromScene(new RoomEnvironment(), 0.04).texture; scene.environmentIntensity = 0.45;
const STUDIO = studioEnv(renderer);
const camera = new THREE.PerspectiveCamera(55, 1, 0.05, 200);
const sun = new THREE.DirectionalLight(0xfff1dd, 2.4); sun.position.set(4, 8, -3); sun.castShadow = true; sun.shadow.mapSize.set(HQ ? 2048 : 1024, HQ ? 2048 : 1024);
Object.assign(sun.shadow.camera, { left: -6, right: 6, top: 6, bottom: -6, far: 30 }); scene.add(sun, sun.target, new THREE.HemisphereLight(0x9fb4c8, 0x2a241c, 0.6));
const floor = new THREE.Mesh(new THREE.PlaneGeometry(80, 80), new THREE.MeshStandardMaterial({ color: 0x3a3d40, roughness: 0.92 }));
floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; scene.add(floor);
const grid = new THREE.GridHelper(80, 80, 0x555a60, 0x2c3034); grid.position.y = 0.002; scene.add(grid);
const targets = [], solids = [];
for (let i = 0; i < 7; i++) {        // steel plates down range (+Z is where Machino faces)
  const t = new THREE.Mesh(new THREE.BoxGeometry(0.6, 0.9, 0.04), new THREE.MeshStandardMaterial({ color: 0xb8a070, metalness: 0.6, roughness: 0.45 }));
  t.position.set(-6 + i * 2, 1.3, 12 + (i % 3) * 3); t.castShadow = true; t.userData.hit = 0; scene.add(t); targets.push(t);
  const post = new THREE.Mesh(new THREE.BoxGeometry(0.06, 0.85, 0.06), new THREE.MeshStandardMaterial({ color: 0x222 })); post.position.set(t.position.x, 0.42, t.position.z); scene.add(post);
}
for (let i = 0; i < 10; i++) { const b = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshStandardMaterial({ color: 0x4b4f45, roughness: 0.8 }));
  const s = 0.6 + (i % 3) * 0.4; b.scale.set(s, s, s); b.position.set(Math.sin(i * 2.4) * 9, s / 2, Math.cos(i * 1.7) * 7 - 4); b.castShadow = b.receiveShadow = true; scene.add(b); targets.push(b); solids.push(b); }
// climbable walls / ledges: 1.5 m ledge (jump + mantle), 2.2 m wall (climb + mantle), 3.4 m wall (full climb), 5 m wall (taller than jump + climb + mantle reach: you drop off)
for (const [x, z, w, h, d] of [[9, -2, 2, 1.5, 2], [6, 4, 4, 2.2, 0.6], [-6, 6, 0.6, 3.4, 4], [0, -10, 6, 5.0, 0.6]]) {
  const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), new THREE.MeshStandardMaterial({ color: 0x5a5e66, roughness: 0.85 }));
  b.position.set(x, h / 2, z); b.castShadow = b.receiveShadow = true; scene.add(b); targets.push(b); solids.push(b); }
const COL = solids.map((m) => { m.updateMatrixWorld(true); return new THREE.Box3().setFromObject(m); });

// ---------------------------------------------------------------- loading
const hudEl = document.getElementById('hud'), loadEl = document.getElementById('load');
const loader = new GLTFLoader(), tl = new THREE.TextureLoader();
const load = (u) => new Promise((res, rej) => loader.load(u + '?v=' + BUILD, res, (e) => { if (e.total) loadEl.textContent = `LOADING ${u}  ${Math.round(e.loaded / e.total * 100)}%`; }, rej));
const tex = (u, srgb) => { const t = tl.load(u); t.flipY = false; t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace; t.anisotropy = renderer.capabilities.getMaxAnisotropy(); return t; };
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
const _m1 = new THREE.Matrix4(), _m2 = new THREE.Matrix4(), _va = new THREE.Vector3(), _vb = new THREE.Vector3(), _vc = new THREE.Vector3(), _vt = new THREE.Vector3(), _qa = new THREE.Quaternion(), _qb = new THREE.Quaternion();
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
  const G = GRIP[S.gun]; if (!G) return;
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
  _m1.copy(rh.matrixWorld).multiply(G.rootLocal);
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
  if (S.rhW > 0.001 && S.rhF) twoBoneIK(bones.mixamorigRightArm, bones.mixamorigRightForeArm, rh, S.rhF(_vt2), S.rhW);
  // left hand: IK onto the handguard / forend (rides the shotgun pump), or to a reload target (shell, speed-loader)
  const lw = gripW * hW, ow = S.lhW || 0;
  if (lw < 0.01 && ow < 0.01) { man.updateMatrixWorld(true); return; }
  _m1.copy(r.matrixWorld); if (GUNS[S.gun].pump || S.gun === 'shotgun') if (S.pumpY) _m1.multiply(_mT.makeTranslation(0, S.pumpY, 0));
  const cr = cradleOf(S.gun, r);   // pump shotguns: palm-up cradle under the forend, same hand transform + fingers as first person
  if (cr) _m1.multiply(cr.M); else _m1.multiply(G.L); _m1.decompose(p, q, _sc);
  if (cr) { // third-person arms sit further from long forends than the first-person rig: slide the cradle back along the bore
    // (gun-root +Y) until it is inside 97% of the arm's reach, so the hand stays on the underside instead of floating short
    const sh = bones.mixamorigLeftArm.getWorldPosition(_va), reach = 0.97 * (cr.len || (cr.len = sh.distanceTo(bones.mixamorigLeftForeArm.getWorldPosition(_vb)) + _vb.distanceTo(bones.mixamorigLeftHand.getWorldPosition(_vt))));
    { // support shoulder protracts toward a far forend (clavicle swings forward, up to ~0.45 rad) before the hand gives ground
      const cl = bones.mixamorigLeftShoulder;
      for (let i = 0; i < 9 && p.distanceTo(bones.mixamorigLeftArm.getWorldPosition(sh)) > reach; i++) {
        const c = cl.getWorldPosition(_vb), a = sh.clone().sub(c), b = p.clone().sub(c), ax = a.clone().cross(b); if (ax.lengthSq() < 1e-10) break;
        cl.getWorldQuaternion(_qa); _qb.setFromAxisAngle(ax.normalize(), 0.05).multiply(_qa); cl.parent.getWorldQuaternion(_qa).invert(); cl.quaternion.copy(_qa.multiply(_qb)); cl.updateMatrixWorld(true); }
      bones.mixamorigLeftArm.getWorldPosition(sh); }
    const back = _vc.set(0, 1, 0).transformDirection(r.matrixWorld);
    for (let i = 0; i < 40 && p.distanceTo(sh) > reach; i++) p.addScaledVector(back, 0.005); }
  if (ow > 0.001 && S.lhF) p.lerp(S.lhF(_vt2), ow);
  twoBoneIK(bones.mixamorigLeftArm, bones.mixamorigLeftForeArm, bones.mixamorigLeftHand, p, Math.max(lw, ow));
  const qw = lw * (1 - ow), lh = bones.mixamorigLeftHand;
  if (qw > 0.001) { lh.getWorldQuaternion(_qa).slerp(q, qw); lh.parent.getWorldQuaternion(_qb).invert(); lh.quaternion.copy(_qb.multiply(_qa)); lh.updateMatrixWorld(true);
    if (cr) { for (const n in cr.F) bones[n].quaternion.slerp(cr.F[n], qw); } else for (const n in G.fingers) if (n.includes('LeftHand')) bones[n].quaternion.slerp(G.fingers[n], qw); }
  man.updateMatrixWorld(true);
}
// ---- holster slots: long guns across the back (two, crossed, one further out), sidearms on the thighs.
// Built once in the bind pose (Machino faces +Z, his right is -X): [parent bone, grip position, barrel direction, top-of-gun direction]
const SLOT = { A: ['mixamorigSpine2', [-0.08, 1.22, -0.21], [0.38, -0.92, 0], [0, 0, -1]], B: ['mixamorigSpine2', [0.08, 1.22, -0.27], [-0.38, -0.92, 0], [0, 0, -1]],   // low enough that stocks stay under the shoulder camera
  H: ['mixamorigRightUpLeg', [-0.2, 0.98, 0.03], [0, -0.97, 0.24], [0, 0.24, 0.97]], H2: ['mixamorigLeftUpLeg', [0.2, 0.98, 0.03], [0, -0.97, 0.24], [0, 0.24, 0.97]] };
const SLOTOFF = {};
function buildSlots() {
  man.updateMatrixWorld(true);
  for (const s in SLOT) { const [b, pos, bar, top] = SLOT[s];
    const Y = new THREE.Vector3(...bar).normalize().negate(), Z = new THREE.Vector3(...top); Z.addScaledVector(Y, -Z.dot(Y)).normalize();   // gun: barrel = -Y, top = +Z
    const X = new THREE.Vector3().crossVectors(Y, Z), M = new THREE.Matrix4().makeBasis(X, Y, Z).setPosition(...pos);
    SLOTOFF[s] = bones[b].matrixWorld.clone().invert().multiply(M); }
}
function slotLocal(s, r, p, q) { _m1.copy(bones[SLOT[s][0]].matrixWorld).multiply(SLOTOFF[s]); _m2.copy(r.parent.matrixWorld).invert().multiply(_m1); _m2.decompose(p, q, _sc); }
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
const _hp = new THREE.Vector3(), _hq = new THREE.Quaternion();
function placeHolstered() {         // guns not in the hand ride their slot
  for (const g in slotOf) { if (g === S.gun || !GRIP[g]) continue; const r = GRIP[g].root; slotLocal(slotOf[g], r, _hp, _hq); r.position.copy(_hp); r.quaternion.copy(_hq); r.updateMatrixWorld(true); }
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
  const tg = d.y < -0.01 ? Math.min(-o.y / d.y, 60) : 60;   // ground or far point
  return out.copy(o).addScaledVector(d, Math.max(tg, 3));
}
function barrel(g) { const r = bones[g + '_root']; r.updateMatrixWorld(true); muzzle(g, _M); return _D.setFromMatrixColumn(r.matrixWorld, 1).negate().normalize(); }
function aimAtCrosshair(dt) {
  const g = S.gun; const name = S.upperAct && S.upperAct.getClip().name || '';
  const want = g && !S.busy && !S.sprint && S.move !== 'slide' && !S.dead && !S.fullAct && !NOGRIP.test(name) && !DRAW.test(name) && (aiming() || S.trigger) ? 1 : 0;
  aimW = dt == null ? want : THREE.MathUtils.damp(aimW, want, 10, dt);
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
async function init() {
  const g = await load('machino_mixamo.glb');
  man = g.scene; scene.add(man);
  man.traverse((o) => {
    if (o.isBone) bones[o.name] = o;
    if (o.isMesh) { o.frustumCulled = false; o.castShadow = true; o.receiveShadow = true;           // skinned meshes: bounds are the bind pose
      const m = o.material, k = (m && m.name || '').replace(/^HP_|\.\d+$/g, ''), p = PAL[k];
      if (p) { m.color.setHex(p[0]); m.roughness = p[1]; m.metalness = p[2]; m.map = null; if (p[3]) { m.emissive = new THREE.Color(p[3]); m.emissiveIntensity = 4; m.toneMapped = false; } m.needsUpdate = true; } }
  });
  for (const c of g.animations) clips[c.name] = c;
  mixer = new THREE.AnimationMixer(man);
  man.updateMatrixWorld(true);
  for (const n of ['mixamorigNeck', 'mixamorigHead']) HEADREST[n] = bones[n].getWorldQuaternion(new THREE.Quaternion());   // bind pose = looking straight ahead
  for (const name of [...ORDER]) {
    let gg; try { gg = await load(`${name}.glb`); } catch (e) { console.warn('gun missing', name); ORDER.splice(ORDER.indexOf(name), 1); continue; }
    const cfg = GUNS[name], mats = {};
    for (const part of ['upper', 'lower', 'attach']) {
      const orm = tex(`${name}_${part}_orm.webp`);
      mats[part] = new THREE.MeshStandardMaterial({ map: tex(`${name}_${part}_color.webp`, true), normalMap: tex(`${name}_${part}_normal.webp`), normalScale: new THREE.Vector2(1, -1),
        aoMap: orm, roughnessMap: orm, metalnessMap: orm, roughness: 1, metalness: 1, envMapIntensity: 1.25 });
      // metal reads as metal: bare/blued steel gets tighter highlights than the paint/polymer (bake roughness ~0.42 everywhere was too soft)
      mats[part].onBeforeCompile = (sh) => { sh.fragmentShader = sh.fragmentShader.replace('#include <metalnessmap_fragment>',
        '#include <metalnessmap_fragment>\n  roughnessFactor = mix(roughnessFactor, clamp(roughnessFactor * 0.55, 0.12, 1.0), smoothstep(0.35, 0.9, metalnessFactor));'); };
      mats[part].customProgramCacheKey = () => 'gunmetal';
    }
    gg.scene.traverse((o) => {
      if (cfg.hide.includes(o.name)) o.visible = false;
      if (!o.isMesh) return; const n = o.name;
      o.castShadow = true;
      if (cfg.base && o.geometry.attributes.uv && o.geometry.index) {   // second series: degenerate UV faces give NaN screen-space tangents (black gun) - bake tangents, patch bad ones
        try { o.geometry.computeTangents(); const t = o.geometry.attributes.tangent; for (let i = 0; i < t.count; i++) { const x = t.getX(i), y = t.getY(i), z = t.getZ(i); if (!(Math.hypot(x, y, z) > 1e-4) || Number.isNaN(x + y + z)) t.setXYZW(i, 1, 0, 0, 1); } } catch (e) { console.warn('tangents', name, o.name, e); } }
      if (n.startsWith('Decal') && !cfg.bd) { o.material = decal; o.renderOrder = 1; }
      else if (n.startsWith('OpticLens')) o.material = glass;
      else if (n.startsWith('OpticTint')) { o.material = tintPane; o.renderOrder = 2; o.castShadow = false; }
      else if (n.startsWith('OpticFrost')) { o.material = frostPane; o.renderOrder = 2; o.castShadow = false; }
      else if (/^GlowBar\d/.test(n) && cfg.lfx) { const L = LFX[name] || (LFX[name] = { surge: 0 }); L.bar = L.bar || {}; L.c = cfg.gcol; const k = +n.slice(7); o.material = L.bar[k] || (L.bar[k] = new THREE.MeshBasicMaterial({ color: cfg.gcol, toneMapped: false })); o.castShadow = false; }
      else if (/^GlowSeg[A-G]/.test(n) && cfg.lfx) { const L = LFX[name] || (LFX[name] = { surge: 0 }); L.seg = L.seg || {}; L.c = cfg.gcol; const k = n[7]; o.material = L.seg[k] || (L.seg[k] = new THREE.MeshBasicMaterial({ color: cfg.gcol, toneMapped: false })); o.castShadow = false; }
      else if (/^(GlowHolo|HoloGlass|OpticGlass|ScopeGlass|SightGlass|Glass)/.test(n)) { const m = o.material.clone(); m.transparent = true; m.opacity = 0.05; m.emissiveIntensity = Math.min(m.emissiveIntensity, 0.08); m.depthWrite = false; m.blending = THREE.AdditiveBlending; o.material = m; o.renderOrder = 2; o.castShadow = false; }   // holo / optic glass: see-through tint, never an opaque panel
      else if (n === 'OpticDot') o.material = cfg.purple ? glow : dot;
      else if (n.startsWith('OpticLed') || n.startsWith('OpticGauge')) o.material = led;
      else if (n.startsWith('Glow') && cfg.lfx) { const alt = /^GlowAlt/.test(n), g2 = /^Glow2/.test(n); o.material = lfxMat(name, /^GlowArc/.test(n) ? 'arc' : alt ? 'alt' : g2 ? 'glow2' : 'glow', alt || g2 ? (cfg.gcol2 || 0xff2a2a) : cfg.gcol); LFX[name].c = cfg.gcol; if (alt || g2) LFX[name].c2 = cfg.gcol2 || 0xff2a2a; o.castShadow = false; }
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
    if (cfg.base) buildRig(name, cfg, root);
    const sock = man.getObjectByName('SOCKET_' + name);
    const moving = [];
    man.traverse((o) => { if (o.name.startsWith(`SOCKET_${name}_`)) moving.push(o); });
    sock.add(root); root.position.set(0, 0, 0); root.quaternion.identity(); root.scale.set(1, 1, 1);
    for (const s of moving) { const p = root.getObjectByName(s.name.slice(`SOCKET_${name}_`.length)); if (p) { s.add(p); p.position.set(0, 0, 0); p.quaternion.identity(); p.scale.set(1, 1, 1); } }
    gunRoots[name] = { root, parts: moving };
    if (GS[name]) scaleGun(name, GS[name]);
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
function buildRig(name, cfg, root) {
  const b = man.getObjectByName(cfg.base + '_root'), r = new THREE.Bone(); r.name = name + '_root'; b.parent.add(r);
  r.position.copy(b.position); r.quaternion.copy(b.quaternion); r.scale.copy(b.scale); bones[r.name] = r;
  const A = ANCH[cfg.base], off = new THREE.Vector3(0, (cfg.anchor[0] - A[0]) / 1000, -(cfg.anchor[1] - A[1]) / 1000);
  const bl = (x, z) => new THREE.Vector3(0, -x / 1000, z / 1000).add(off);
  const sk = new THREE.Object3D(); sk.name = 'SOCKET_' + name; sk.quaternion.copy(QSOCK); sk.position.copy(off); r.add(sk);
  if (cfg.sight) { const sg = new THREE.Bone(); sg.name = name + '_sight'; sg.position.copy(bl(...cfg.sight)); r.add(sg); bones[sg.name] = sg; }
  const mz = new THREE.Bone(); mz.name = name + '_muzzle'; mz.position.copy(bl(...cfg.muzzle)); r.add(mz); bones[mz.name] = mz;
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
}
// Hand-cannon size pass (Weapon DNA blueprint, sidearm/hand-cannon median of the audited library: L 0.48 m, H 0.23 m, W 0.06 m).
// Every point of the gun under <g>_root (gun socket, part bones, sight + muzzle bones, support-hand target) is scaled about the grip
// point, so the hand keeps its hold while the whole gun grows to the audited size.
const GS = { revolver: 1.38, response: 1.0, utr: 1.0, hxr: 1.0, hvr: 1.0 };
function scaleGun(name, k) {
  const cfg = GUNS[name], A = ANCH[cfg.base || name] || [0, 0], r = bones[name + '_root'] || man.getObjectByName(name + '_root'); if (!r || k === 1) return;
  const G = new THREE.Vector3(0, -A[0] / 1000, A[1] / 1000), sc = (p) => p.sub(G).multiplyScalar(k).add(G);
  for (const ch of r.children) { sc(ch.position); if (ch.name === 'SOCKET_' + name) ch.scale.multiplyScalar(k); }
  man.traverse((o) => { if (o.name.startsWith('SOCKET_' + name + '_')) o.scale.multiplyScalar(k); });
  if (GRIPS[name]) { const L = GRIPS[name].L.slice(), t = sc(new THREE.Vector3(L[12], L[13], L[14])); L[12] = t.x; L[13] = t.y; L[14] = t.z; GRIPS[name] = { ...GRIPS[name], L }; }
}
function setGunVisible(name, v) { const r = gunRoots[name]; r.root.visible = v; for (const s of r.parts) s.visible = v; }

// ---------------------------------------------------------------- clip layers
const sub = (clip, keep, name) => { const c = clip.clone(); c.name = name; c.tracks = c.tracks.filter((t) => keep(t.name.split('.')[0])); return c; };
const UP = {}, LO = {};
const upper = (n) => UP[n] || (UP[n] = sub(clips[n], (b) => !LOWER.test(b), n + '_up'));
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
  mx_walk_fwd: 0.96, mx_walk_back: 0.97, mx_walk_left: 1.35, mx_walk_right: 0.65, mx_crouch_fwd: 1.14, mx_crouch_back: 2.06, mx_crouch_left: 2.04, mx_crouch_right: 2.04,
  mx_pistol_walk: 2.47, mx_pistol_back: 1.37, mx_pistol_left: 1.95, mx_pistol_right: 2.26, mx_pistol_run: 3.07, mx_rifle_sprint: 4.04 };   // verified: planted-foot drift < 0.1 m/s
function four(f, r, F, B, L, R) {            // 4-way set: diagonals blend the two cardinals
  const s = []; if (f > 0) s.push([F, f]); if (f < 0) s.push([B, -f]); if (r > 0) s.push([R, r]); if (r < 0) s.push([L, -r]);
  const t = s.reduce((a, x) => a + x[1], 0); return s.map(([n, w]) => [n, w / t]); }
const eight = (f, r) => [['mx_omni_run_' + (f > 0 ? 'f' : f < 0 ? 'b' : '') + (r > 0 ? 'r' : r < 0 ? 'l' : ''), 1]];
const PST = (f, r) => four(f, r, 'mx_pistol_run', 'mx_pistol_back', 'mx_pistol_left', 'mx_pistol_right');
function plan(f, r) {                         // which clips drive the body, the speed wanted (m/s), and whether they also drive the arms
  const pist = K(S.gun) === 'pistol', hot = aiming() || S.trigger;
  if (S.crouch) return { set: four(f, r, 'mx_crouch_fwd', 'mx_crouch_back', 'mx_crouch_left', 'mx_crouch_right'), V: LOCO.crouch, arms: !pist };
  if (S.sprint) { if (f > 0 && !r) return { set: [[pist ? 'mx_pistol_run' : 'mx_rifle_sprint', 1]], V: LOCO.sprint, arms: true };
    return { set: pist ? PST(f, r) : eight(f, r), V: LOCO.sprintSide, arms: true }; }
  if (S.ads) return pist ? { set: four(f, r, 'mx_pistol_walk', 'mx_pistol_back', 'mx_pistol_left', 'mx_pistol_right'), V: LOCO.adsPistol, arms: true }
    : { set: four(f, r, 'mx_walk_fwd', 'mx_walk_back', 'mx_walk_left', 'mx_walk_right'), V: LOCO.ads, arms: true };
  return { set: pist ? PST(f, r) : eight(f, r), V: pist ? LOCO.jogPistol : LOCO.jog, arms: !hot };
}
// target ground speeds (m/s). Playback rate = target / clip speed (kept within 0.75-2x), and the body moves at rate x clip speed.
// Apex Legends ground speeds (1 hammer unit = 1 inch): walk 173.5 hu/s, sprint 260, crouch 80, ADS ~half walk
const LOCO = { jog: 4.41, jogPistol: 4.41, sprint: 6.6, sprintSide: 6.6, ads: 2.2, adsPistol: 2.2, crouch: 2.03 };
function upperPose() {                         // standing / aiming pose of the arms when the legs don't drive them
  const k = K(S.gun); if (!S.gun) return 'mx_rifle_idle';
  if (S.crouch && k === 'rifle') return 'mx_crouch_idle';
  if (aiming() || S.trigger || S.move === 'slide' || S.airborne) return 'mx_' + k + '_aim';
  return PG[S.gun]?.idle || 'mx_' + k + '_idle';
}
// Mixamo 'Jump' (rifle): crouch 0.30-0.83 s, feet leave the floor ~0.88 s, touch down ~1.42 s, recover by ~1.9 s
const J = { take: 0.88, land: 1.42, end: 1.9, air: 0.52, landT: 0.4 };
// part of each clip played: [start, end] fraction for mantles (the pull-over), climb = playback speed multiplier
const CLW = { mx_mantle_high: [0.3, 0.97], mx_mantle_low: [0.15, 0.95], mx_climb_wall: [0, 1, 1.6] };
function locomotion(dt, f, r) {
  const P = S.move === 'normal' && !S.airborne && (f || r) ? plan(f, r) : null, pz = upperPose();
  S.poseName = pz; let armsLoco = false, legsMove = false, target = 0;
  // Mixamo climb / mantle clips (refs/mixamo/clips3, root motion stripped - physics moves the body): full body, scrubbed by the
  // climb timer / mantle progress. Gun stays in the right hand, left hand comes off it (NOGRIP).
  const CL = S.mantle ? (S.mantle.b.y - S.mantle.a.y > 0.9 ? 'mx_mantle_high' : 'mx_mantle_low') : S.climbing ? 'mx_climb_wall' : null;
  if (CL && clips[CL]) {
    const lo = mixer.clipAction(lower(CL)), up = mixer.clipAction(upper(CL)), d = clips[CL].duration;
    const [a0, a1] = CLW[CL], t = S.mantle ? (a0 + (a1 - a0) * Math.min(1, S.mantle.t / S.mantle.T)) * d : ((S.climbT || 0) * CLW[CL][2]) % d;
    pose(lo, 'lo', 1, 22).manual = true; pose(up, 'up', 1, 22).manual = true; lo.time = up.time = t;
    for (const [a, e] of W) if (e.manual) a.timeScale = 0;
    S.cfixT = 0; S.upperAct = S.one || up; S.poseName = CL; return 0;
  }
  if (S.airborne || S.land > 0) {
    const a = mixer.clipAction(lower('mx_rifle_jump')); pose(a, 'lo', S.airborne ? 1 : S.land / J.landT, 14).manual = true;
    a.time = S.airborne ? J.take + (J.land - J.take) * Math.min(S.airT / J.air, 1) : J.land + (J.end - J.land) * (1 - S.land / J.landT); }
  if (S.move === 'slide') {
    const a = mixer.clipAction(lower('mx_omni_slide')), d = a.getClip().duration; pose(a, 'lo', 1, 25).manual = true;
    a.time = Math.min(d - 0.01, d * 0.28 + S.moveT * 0.95); legsMove = true;
  } else if (!S.airborne) {
    if (P) {
      let sv = 0, si = 0; for (const [n, w] of P.set) { sv += w * NATIVE[n]; si += w / clips[n].duration; }
      target = THREE.MathUtils.clamp(P.V / sv, 0.75, 2) * sv; S.phase = (S.phase + dt * (S.vel.length() / sv) * si) % 1;
      for (const [n, w] of P.set) { pose(mixer.clipAction(lower(n)), 'lo', w, 9).loco = true; if (P.arms) pose(mixer.clipAction(upper(n)), 'up', w, 9).loco = true; }
      armsLoco = P.arms; legsMove = true;
    } else pose(mixer.clipAction(lower(S.crouch ? 'mx_crouch_idle' : pz)), 'lo', S.land > 0 ? 1 - S.land / J.landT : 1, 7);
  }
  if (!armsLoco) pose(mixer.clipAction(upper(pz)), 'up', 1, 8);
  for (const [a, e] of W) { if (e.loco) { a.timeScale = 0; a.time = S.phase * a.getClip().duration; } else if (e.manual) a.timeScale = 0; }
  S.cfixT = legsMove && (S.one || !armsLoco) ? 1 : 0;     // arms from another clip than the legs: turn the chest back to the crosshair
  let best = null, bw = -1; for (const [a, e] of W) if (e.g === 'up' && e.t > bw) { bw = e.t; best = a; }
  S.upperAct = S.one || best; return target;
}
// The leg clip's hips can face off-axis (strafes, diagonals, slide). An upper-body clip authored over forward-facing hips then
// twists with them. Measure the hips' yaw against the hips the arm clip was authored with and turn the spine back by it.
const HIPQ = {}, Y_UP = new THREE.Vector3(0, 1, 0);
function chestFix(amt, ref) {
  if (amt < 0.01 || !clips[ref]) return; const h = bones.mixamorigHips;
  if (!(ref in HIPQ)) { const t = clips[ref].tracks.find((k) => k.name === 'mixamorigHips.quaternion'); HIPQ[ref] = t ? new THREE.Quaternion().fromArray(t.values, 0) : null; }
  const q0 = HIPQ[ref]; if (!q0) return; man.updateMatrixWorld(true);
  const pw = h.parent.getWorldQuaternion(new THREE.Quaternion()), d = pw.clone().multiply(h.quaternion).multiply(pw.clone().multiply(q0).invert());
  const v = new THREE.Vector3(Math.sin(man.rotation.y), 0, Math.cos(man.rotation.y)).applyQuaternion(d);
  let yaw = Math.atan2(v.x, v.z) - man.rotation.y; yaw = Math.atan2(Math.sin(yaw), Math.cos(yaw)); S.hipYaw = yaw;
  const q = new THREE.Quaternion().setFromAxisAngle(Y_UP, -yaw * amt / 3);
  for (const n of ['mixamorigSpine', 'mixamorigSpine1', 'mixamorigSpine2']) rotWorld(bones[n], q);
}
// ---- slide / jump
S.move = 'normal'; S.moveT = 0; S.moveDir = new THREE.Vector3(); S.vy = 0; S.airborne = false; S.airT = 0; S.land = 0; S.vel = new THREE.Vector3(); S.phase = 0;
function moveDir() { const f = (keys.KeyW ? 1 : 0) - (keys.KeyS ? 1 : 0), r = (keys.KeyD ? 1 : 0) - (keys.KeyA ? 1 : 0);
  const v = new THREE.Vector3(Math.sin(S.yaw) * f - Math.cos(S.yaw) * r, 0, Math.cos(S.yaw) * f + Math.sin(S.yaw) * r);
  return v.lengthSq() ? v.normalize() : null; }
// ---- Apex-style movement (Source / Titanfall lineage), all in m/s. 1 hu = 0.0254 m.
// ground: Source accelerate + friction (stop speed 100 hu/s); air: wish speed capped (air strafing, no free speed);
// slide: needs >= 200 hu/s, +150 hu/s boost capped at 400 hu/s with a cooldown, near-frictionless first ~0.55 s then bleeds to crouch speed;
// slide-jump keeps all momentum; landing with crouch held at speed drops straight into a slide; a jump on the landing frame skips friction (b-hop).
const HU = 0.0254;
const MV = { walk: 173.5 * HU, sprint: 260 * HU, crouch: 80 * HU, accel: 10, friction: 6, stopSpd: 100 * HU, grav: 600 * HU, jumpV: 5.4,
  climbV: 4.0, climbMax: 0.45, mantleReach: 1.35, step: 0.45, radius: 0.32,
  airCap: 1.6, airAccel: 14, slideMin: 200 * HU, slideBoost: 150 * HU, slideCap: 400 * HU, slideCD: 2.0, slideFlat: 0.55, slideFric: 1.1, slideSteer: 2.5 };
window.__MV = MV;
const hsp = () => Math.hypot(S.vel.x, S.vel.z);
function accelerate(wd, ws, a, dt, cap) { const cur = S.vel.x * wd.x + S.vel.z * wd.z, add = Math.min(ws, cap === undefined ? ws : cap) - cur; if (add <= 0) return;
  const k = Math.min(a * ws * dt, add); S.vel.x += wd.x * k; S.vel.z += wd.z * k; }
function friction(k, dt) { const sp = hsp(); if (sp < 1e-3) { S.vel.x = S.vel.z = 0; return; } const ns = Math.max(0, sp - Math.max(sp, MV.stopSpd) * k * dt) / sp; S.vel.x *= ns; S.vel.z *= ns; }
const crouchHeld = () => !!(keys.KeyC || keys.ControlLeft);
// ---- solid world: player = vertical capsule (radius 0.32, 1.8 m), boxes are AABBs; steps <= 0.45 m are walked up
function groundAt(x, z, y) { let g = 0; const r = MV.radius * 0.6;
  for (const b of COL) if (x > b.min.x - r && x < b.max.x + r && z > b.min.z - r && z < b.max.z + r && b.max.y <= y + MV.step) g = Math.max(g, b.max.y); return g; }
function collide() { let res = null; const y = man.position.y, P = MV.radius;
  for (const b of COL) { if (b.max.y <= y + MV.step || b.min.y >= y + 1.8) continue;
    const x = man.position.x, z = man.position.z, l = x - (b.min.x - P), rr = b.max.x + P - x, f = z - (b.min.z - P), k = b.max.z + P - z;
    const E = -0.04; if (l <= E || rr <= E || f <= E || k <= E) continue; const n = new THREE.Vector3();   // 4 cm contact skin: touching a wall counts every frame
    if (Math.min(l, rr) < Math.min(f, k)) { n.x = l < rr ? -1 : 1; man.position.x += n.x * Math.max(0, Math.min(l, rr)); if (S.vel.x * n.x < 0) S.vel.x = 0; }
    else { n.z = f < k ? -1 : 1; man.position.z += n.z * Math.max(0, Math.min(f, k)); if (S.vel.z * n.z < 0) S.vel.z = 0; }
    res = { b, n }; } return res; }
// Apex mantle: airborne, pushing forward into a ledge whose top is within reach -> pull up and over (~0.3-0.65 s, momentum lost)
// Apex wall-climb: airborne, facing a taller wall (< 45 deg off) with forward held -> climb at a fixed speed for a limited time, once per jump
function startMantle(hit) { const b = hit.b, n = hit.n, rel = b.max.y - man.position.y, P = MV.radius;
  const to = new THREE.Vector3(THREE.MathUtils.clamp(man.position.x - n.x * (P + 0.3), b.min.x + 0.1, b.max.x - 0.1), b.max.y, THREE.MathUtils.clamp(man.position.z - n.z * (P + 0.3), b.min.z + 0.1, b.max.z - 0.1));
  S.mantle = { t: 0, T: 0.3 + 0.35 * Math.max(0, rel) / MV.mantleReach, a: man.position.clone(), b: to, d: n.clone().negate() };
  S.vel.set(0, 0, 0); S.vy = 0; S.climbing = false; S.crouch = false; sfx('cloth'); }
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
function apexMove(dt, wd, ws) {
  if (S.mantle) { const M = S.mantle; M.t += dt; const u = Math.min(1, M.t / M.T), up = Math.min(1, u / 0.7), fw = Math.max(0, (u - 0.45) / 0.55);
    man.position.set(M.a.x + (M.b.x - M.a.x) * fw, M.a.y + (M.b.y - M.a.y) * (1 - (1 - up) ** 2), M.a.z + (M.b.z - M.a.z) * fw);
    if (u >= 1) { S.mantle = null; S.airborne = false; S.vy = 0; S.gT = 0; S.climbT = 0; S.climbUsed = false; S.land = J.landT * 0.5;
      S.vel.set(M.d.x * MV.walk * 0.6, 0, M.d.z * MV.walk * 0.6); sfx('drop'); }
    return; }
  if (ws > 0 && !S.airborne && S.move === 'normal') S.wishV = ws;
  if (S.airborne) {
    if (wd.lengthSq() && !S.climbing) accelerate(wd, S.wishV || MV.walk, MV.airAccel, dt, MV.airCap);
    S.airT += dt; S.vy -= MV.grav * dt; man.position.y += S.vy * dt;
    const g = groundAt(man.position.x, man.position.z, man.position.y);
    if (man.position.y <= g && S.vy < 0) { man.position.y = g; S.vy = 0; S.airborne = false; S.gT = 0; S.climbing = false; S.climbT = 0; S.climbUsed = false; sfx('drop');
      if (crouchHeld() && hsp() >= MV.slideMin) startSlide(); else S.land = J.landT; }
  } else {
    S.gT = (S.gT || 0) + dt;
    if (S.move === 'slide') {
      S.moveT += dt; friction(S.moveT > MV.slideFlat ? MV.slideFric : 0.12, dt);
      if (wd.lengthSq()) accelerate(wd, MV.crouch, MV.slideSteer, dt, 1.0);
      if (hsp() < MV.crouch * 1.05) { S.move = 'normal'; S.crouch = true; }
    } else {
      if (S.gT > 1.5 / 60) friction(MV.friction, dt);
      if (ws > 0) accelerate(wd, ws, MV.accel, dt);
    }
    if (S.land > 0) S.land = Math.max(0, S.land - dt);
  }
  man.position.x += S.vel.x * dt; man.position.z += S.vel.z * dt;
  const hit = collide(); S.climbing = false;
  if (!S.airborne) { const g = groundAt(man.position.x, man.position.z, man.position.y);
    if (g < man.position.y - 0.06) { S.airborne = true; S.vy = 0; S.airT = 0; if (S.move === 'slide') S.move = 'normal'; }   // walked / slid off an edge
    else man.position.y = g; }                                                                                          // step up onto low boxes
  else if (hit && keys.KeyW && !S.dead) {
    const fwd = new THREE.Vector3(Math.sin(S.yaw), 0, Math.cos(S.yaw)), facing = -fwd.dot(hit.n), rel = hit.b.max.y - man.position.y;
    if (facing > 0.7) {
      if (rel <= MV.mantleReach && rel > MV.step) startMantle(hit);
      else if (!S.climbUsed && S.vy > -3) { S.climbT = (S.climbT || 0) + dt; S.vy = MV.climbV; S.climbing = true;
        if (S.climbT >= MV.climbMax) { S.climbUsed = true; S.vy = Math.min(S.vy, 0.5); } } } }
}
function startSlide() { if (S.airborne || S.move === 'slide' || S.dead) return; const sp = hsp(); if (sp < MV.slideMin * 0.97) return;
  const d = new THREE.Vector3(S.vel.x, 0, S.vel.z).normalize();
  if (S.time - (S.slideBoostT ?? -99) > MV.slideCD) { const ns = Math.max(sp, Math.min(sp + MV.slideBoost, MV.slideCap)); S.vel.x = d.x * ns; S.vel.z = d.z * ns; S.slideBoostT = S.time; }
  S.move = 'slide'; S.moveT = 0; S.moveDir.copy(d); S.sprint = false; S.crouch = false; sfx('cloth'); }
function jump() {                              // real jump: physics impulse, momentum kept (slide-jump keeps the slide speed); the clip only poses the body
  if (S.airborne || S.dead || S.fullAct) return;
  if (S.move === 'slide') S.move = 'normal';
  S.airborne = true; S.vy = MV.jumpV; S.airT = 0; S.crouch = false; sfx('cloth'); }
async function equip(name) { try { sfxCls(gunCls(name), !!(GUNS[name] && (GUNS[name].energy || GUNS[name].gcol || GUNS[name].fcol))); } catch (e) {}
  if (!GRIP[name] || !bones[name + '_muzzle']) { console.warn('equip: ' + name + ' not loaded'); return; }   // GLB missing / failed: never switch to a gun with no model
  if (S.busy) { S.want = name; return; }                     // remember the last pick while a draw/put-away plays
  if (name === S.gun) return; S.busy = true; S.ads = false;
  const from = slotOf[name] || freeSlot(name);
  if (S.gun) {                                               // put the old gun away into a free slot (released at the clip's holster frame)
    const old = S.gun, to = freeSlot(old, from); S.curSlot = to; S.drawing = false;
    const u = playMove(old, 'unequip', 0.1); sfx('cloth'); await finished(u); holsterTo(old, to); }
  if (occ[from] && occ[from] !== name) delete slotOf[occ[from]];   // both slots full: the gun there makes way (never two guns in one slot)
  delete slotOf[name]; occ[from] = name;                     // stays in its holster until the hand closes on it
  S.gun = name; S.curSlot = from; S.drawing = true; hW = 0; sfx('cloth');
  const e = playMove(name, 'equip', 0.08); setTimeout(() => sfx('click'), 380);
  await finished(e); if (occ[from] === name) occ[from] = null;
  S.busy = false; S.drawing = false; toBase(0.15); hud();
  if (S.want && S.want !== S.gun) { const w = S.want; S.want = null; equip(w); } else S.want = null;
}
const waitT = (d) => new Promise((res) => S.timers.push([S.time + d, res]));        // game-time wait (pauses with the game)
const HTS = 1.15;   // HARROW reload clip speed (mag out ~0.52 s, mag in ~1.3 s)
async function reload() {
  const g = S.gun, cfg = GUNS[g]; if (S.busy || !g) return;
  const rst = reloadSpec(g, gunCls(g), true, cfg, (p) => meshIn(bones[g + '_' + p])).st;   // same style the first-person hands play (one source of truth)
  const tube = g === 'shotgun' || g === 'revolver' || !!cfg.rk || rst === 'shells', full = cfg.mag + (tube ? 0 : 1); if (S.ammo[g] >= full) return;
  S.busy = true; S.ads = false; const empty = S.ammo[g] === 0;
  // timings come from the first-person choreography (fp.js reloadSpec / RL_SHELL / RL_HC, measured off the user's D2 reference video),
  // so the third-person clip, the ammo refill and every sound land on the same beats as the hands
  const t0 = S.time, at = (t) => waitT(Math.max(0, t0 + t - S.time));
  if (g === 'shotgun' || cfg.rk === 'shells' || rst === 'shells') {                                     // shell by shell into the tube, fire to stop early, rack at the end
    const { T0, per, tail } = RL_SHELL;
    S.reloadKind = g; S.reloadT = S.time; S.reloadEmpty = empty; S.reloadN = cfg.mag - S.ammo[g]; S.reloadDur = T0 + S.reloadN * per + tail; sfx('cloth');
    for (let i = 0; i < S.reloadN; i++) { await at(T0 + (i + 0.62) * per); S.ammo[g]++; sfx(cfg.rk ? 'shell' : 'click'); hud();
      if (S.trigger && i < S.reloadN - 1) { S.reloadN = i + 1; S.reloadDur = T0 + S.reloadN * per + tail; break; } }
    await at(T0 + S.reloadN * per + 0.3); sfx(cfg.rk ? 'pump' : 'rack'); await at(S.reloadDur);
  } else if (cfg.rk === 'drum') {                           // drum: thumb the release, feed grenades through the gate one by one (indexing each), snap shut
    S.reloadKind = g; S.reloadT = S.time; S.reloadEmpty = empty; S.reloadN = cfg.mag - S.ammo[g]; S.reloadDur = 0.45 + S.reloadN * 0.4 + 0.5;
    sfx('click'); await waitT(0.45);
    for (let i = 0; i < S.reloadN; i++) { await waitT(0.4); S.ammo[g]++; S.idx[g] = (S.idx[g] || 0) + 1; sfx('ratchet'); hud(); }
    sfx('rack'); await waitT(0.5);
  } else if (cfg.rk === 'cells') {                          // energy cylinder: latch, eject the spent cells upright, fresh cells from below, close pointing left
    S.reloadKind = g; S.reloadT = S.time; S.reloadEmpty = empty; S.reloadDur = RL_HC; const spent = cfg.mag - S.ammo[g]; sfx('cloth');
    await at(0.1); sfx('click'); await at(0.28); sfx('servo'); for (let i = 0; i < Math.min(spent, 6); i++) casing(g);
    await at(0.95); for (let i = 0; i < 3; i++) setTimeout(() => sfx('cell'), i * 110); S.ammo[g] = cfg.mag; hud(); await at(1.45); sfx('rack'); await at(RL_HC);
  } else if (g === 'revolver' || cfg.rk === 'swing') {                             // swing the cylinder out, eject upright, speedloader from below, flick it shut
    S.reloadKind = g; S.reloadT = S.time; S.reloadEmpty = empty; S.reloadDur = RL_HC; const spent = cfg.mag - S.ammo[g]; sfx('cloth');
    await at(0.1); sfx('click'); await at(0.28); sfx('drop'); for (let i = 0; i < Math.min(spent, 6); i++) casing(g);
    await at(0.95); sfx('magin'); S.ammo[g] = cfg.mag; hud(); await at(1.45); sfx('rack'); await at(RL_HC);
  } else {
    const sp = reloadSpec(g, gunCls(g), empty, cfg, (p) => meshIn(bones[g + '_' + p])), cl = clips['mx_' + K(g) + '_reload'];
    const D = g === 'harrow' || !(sp.D > 0) ? cl.duration / (g === 'harrow' ? HTS : 1) : sp.D, a = playUpper('mx_' + K(g) + '_reload', 0.12, true, true); a.timeScale = cl.duration / D;
    S.reloadKind = g; S.reloadT = S.time; S.reloadEmpty = empty; S.reloadDur = D;
    for (const [t, k] of sp.ev) at(t * D / (sp.D || D)).then(() => { if (S.reloadT === t0 && S.reloadKind === g) sfx(k); });
    await finished(a); S.ammo[g] = cfg.mag + (empty || gunCls(g) === 'hcannon' || cfg.burst ? 0 : 1); hud();   // revolvers / burst cell guns have no chamber round
    if (g === 'sniper') { toBase(0.15); S.shotAt = S.time - 0.3; await waitT(0.95); }   // work the bolt to chamber
    else if ((g === 'rifle' || g === 'harrow' || g === 'reissue') && empty) { S.shotAt = S.time; S.kicks.length = 0; }   // bolt release (third-person bolt cycle)
    else if (g === 'peb') { sfx('vent'); S.shotAt = S.time - 0.15; }
    else if (g === 'amr') S.shotAt = S.time - 0.5;
  }
  S.reloadKind = null; S.busy = false; toBase(0.12); hud();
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
const REC = { reissue: [0.03, 0.05, 0.07, 0.02, 0.045], defender: [0.07, 0.12, 0.14, 0.04, 0.07], trusted: [0.055, 0.1, 0.09, 0.02, 0.09],
  peb: [0.035, 0.1, 0.05, 0.03, 0.08], response: [0.045, 0.05, 0.55, 0.06, 0.075], hvr: [0.06, 0.07, 0.7, 0.08, 0.09], vpr: [0.016, 0.022, 0.04, 0.012, 0.028], amr: [0.08, 0.14, 0.12, 0.02, 0.1], rifle: [0.018, 0.025, 0.045, 0.012, 0.03], shotgun: [0.065, 0.11, 0.13, 0.035, 0.065], sniper: [0.05, 0.09, 0.08, 0, 0.075],
  charge: [0.04, 0.14, 0.06, 0.05, 0.09], pistol: [0.02, 0.012, 0.24, 0.025, 0.035], revolver: [0.045, 0.05, 0.62, 0.07, 0.075] };
for (const g of ORDER) { if (GUNS[g].rate) RATE[g] = GUNS[g].rate; if (!REC[g]) REC[g] = REC[GUNS[g].base === 'pistol' ? 'pistol' : GUNS[g].pistolClass ? 'revolver' : GUNS[g].base] || REC.rifle; }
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
function flight(o, d, spd, gs) {             // integrate the bullet (1/120 s steps, swept ray per step) to its first hit
  const p = o.clone(), v = d.clone().multiplyScalar(spd), h = 1 / 120, G = 750 * HU * gs;
  for (let t = 0; t < 2; t += h) { const n = p.clone().addScaledVector(v, h); n.y -= 0.5 * G * h * h; v.y -= G * h;
    _bD.subVectors(n, p); const L = _bD.length(); _bR.set(p, _bD.normalize()); _bR.far = L; const hit = _bR.intersectObjects(targets, false)[0];
    if (hit) return { point: hit.point.clone(), t: t + h * hit.distance / L, h: hit };
    if (n.y <= 0 && p.y > 0) { const k = p.y / (p.y - n.y); return { point: p.clone().lerp(n, k), t: t + h * k, h: null, ground: true }; }
    p.copy(n); }
  return { point: p, t: 2, h: null }; }
function kickAim(g) {                        // spray pattern: moves where you are actually aiming (pull down to control it)
  const B = BAL[gunCls(g)] || BAL.ar; if (S.time - (S.sprayT ?? -9) > B[7] + (RATE[g] || 0.1)) S.sprayN = 0; S.sprayT = S.time; const n = S.sprayN++;
  const up = B[4] * (n < 4 ? 1.25 : 0.85) * (0.92 + Math.random() * 0.16), side = B[5] * Math.sin(n / B[6] * Math.PI * 2 + 0.6) * (n < 2 ? 0.3 : 1) + B[5] * 0.2 * (Math.random() * 2 - 1);
  S.pitch = THREE.MathUtils.clamp(S.pitch + up * Math.PI / 180, -0.6, 0.6); S.yaw -= side * Math.PI / 180;
  S.bloom = Math.min(1, (S.bloom || 0) + 0.15); S.bloomT = S.time; }
function impact(g, R) { const cfg = GUNS[g];
  if (R.h) { S.hitT = S.time; S.hitCrit = R.h.point.y > R.h.object.position.y + 0.22; R.h.object.userData.hit = 1;
    for (let i = 0; i < 6; i++) spark(R.point, R.h.face ? R.h.face.normal.clone().transformDirection(R.h.object.matrixWorld) : v2.set(0, 1, 0), cfg.fcol || (cfg.purple ? 0xc080ff : 0xffc060)); }
  else if (R.ground) for (let i = 0; i < 3; i++) spark(R.point, v2.set(0, 1, 0), 0xb0a080); }
S.idx = {}; S.reachW = 0; S.time = 0; S.timers = []; S.shotAt = -99; S.reloadT = -99; S.kicks = []; S.cyl = 0; S.relM = new THREE.Matrix4(); S.freeW = 0; S.rhW = 0; S.lhW = 0; S.pumpY = 0; S.cfix = 0; S.tilt = 0; S.roll = 0;
async function fire() {
  const g = S.gun, cfg = GUNS[g], now = performance.now() / 1000;
  if (!g || S.busy) return;
  if (S.sprint) { S.noSprint = now + 0.9; S.sprint = false; }                 // shooting while sprinting drops to a jog
  if (now - S.lastShot < RATE[g]) return;
  if (!cfg.auto) S.trigger = false;
  if (S.ammo[g] <= 0) { sfx('dry'); S.trigger = false; return reload(); }
  S.lastShot = now;
  if (cfg.fireAt) {                                          // charge rifle: brace while it spools up, then a heavy shove
    S.busy = true; S.charging = true; S.chargeT = S.time; sfx(cfg.up || 'charge_up'); await waitT(cfg.fireAt / FPS); S.charging = false; S.busy = false; S.lastShot = performance.now() / 1000; if (S.gun !== g) return; }
  S.shotAt = S.time; S.shotN = (S.shotN || 0) + 1; S.kicks.push(S.time); if (g === 'revolver') S.cyl++; S.idx[g] = (S.idx[g] || 0) + 1;
  shot(g); kickAim(g);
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
  { const m = cfg.mech; if (m === 'pump') setTimeout(() => { sfx('pump'); casing(g); }, 300); else if (m === 'boltaction') setTimeout(() => { sfx('rack'); casing(g); }, 650); else if (m && m !== 'revolver' && cfg.cls !== 'hcannon' && cfg.rk !== 'shells' && !cfg.beam) casing(g); }
  if (g === 'amr') setTimeout(() => { sfx('rack'); casing(g); }, 650);
  if (S.ammo[g] === 0) waitT(g === 'sniper' ? 1.35 : g === 'shotgun' || g === 'defender' ? 0.7 : 0.35).then(() => { if (S.gun === g) reload(); });   // game time, not wall time
}
function setAds(on) { if (!S.gun || S.ads === on) return; if (on && (S.busy || S.sprint)) return; S.ads = on; }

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
  for (const n of ORDER.filter((n) => GUNS[n].base)) part(n + '_trigger', 0, AXX, g === n ? -0.35 * bump(t + (S.charging && g === n ? 0.05 : 0), 0, 0.02, 0.1) : 0);
  // First Reissue: piston-driven bolt cycles fast and returns, charging handle locks back on empty
  part('reissue_bolt', g === 'reissue' ? Math.max(0.05 * bump(t, 0, 0.018, 0.08), S.ammo.reissue === 0 && rk !== 'reissue' ? 0.05 : 0) : 0);
  // All-Trusted: drum indexes 60 deg after each shot (ratchet), and per grenade loaded; charging handle snaps on reload end
  part('trusted_cylinder', 0, AXY, ((S.idx.trusted || 0) - 1 + (g === 'trusted' ? ramp(t, 0.22, 0.4) : 1)) * Math.PI / 3);
  part('trusted_bolt', g === 'trusted' && rk === 'trusted' ? 0.03 * bump(R, S.reloadDur - 0.55, S.reloadDur - 0.4, S.reloadDur - 0.25) : 0);
  if (g === 'trusted' && rk === 'trusted') { S.tilt = 0.35 * (ramp(R, 0.1, 0.35) - ramp(R, S.reloadDur - 0.4, S.reloadDur - 0.1)); S.lhW = S.tilt / 0.35;
    const u = ((R - 0.45) % 0.4) / 0.4, on = R > 0.45 && R < S.reloadDur - 0.5; S.lhF = (out) => bones.trusted_cylinder.getWorldPosition(out).lerp(pouch(_w2.clone()), on ? bump(u, 0, 0.35, 0.7) : 0); }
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
  for (const n of ORDER) { const m = GUNS[n].mech; if (!m) continue; const on = g === n;
    if (m === 'slide') part(n + '_slide', on ? Math.max(0.026 * bump(t, 0, 0.02, 0.07), S.ammo[n] === 0 && rk !== n ? 0.026 : 0) : 0);
    if (m === 'revolver') { part(n + '_cylinder', 0, AXY, ((S.idx[n] || 0) - 1 + (on ? ramp(t, 0.08, 0.26) : 1)) * Math.PI / 3 + (on && rk === n ? 4 * Math.PI * ramp(R, 0.4, 1.1) : 0));
      part(n + '_aux', 0, AXX, on && t < 0.3 ? 0.6 * (1 - ramp(t, 0.12, 0.3)) : 0); }
    if (m === 'pump') part(n + '_pump', on ? 0.085 * Math.max(bump(t, 0.26, 0.4, 0.56), rk === n ? bump(R, S.reloadDur - 0.5, S.reloadDur - 0.35, S.reloadDur - 0.15) : 0) : 0);
    if (m === 'bolt') part(n + '_bolt', on ? 0.04 * bump(t, 0, 0.02, 0.08) : 0);
    if (m === 'boltaction') part(n + '_bolt', on ? 0.09 * bump(t, 0.5, 0.65, 0.85) : 0);
    if (GUNS[n].parts.Bipod) part(n + '_aux', 0, AXX, on && S.ads ? -0.9 : 0);
  }
  // HV-50: hammer falls and re-cocks, cylinder indexes 60 deg; latch thumbed on reload
  part('hvr_cylinder', 0, AXY, ((S.idx.hvr || 0) - 1 + (g === 'hvr' ? ramp(t, 0.08, 0.26) : 1)) * Math.PI / 3 + (g === 'hvr' && rk === 'hvr' ? 4 * Math.PI * ramp(R, 0.4, 1.1) : 0));
  part('hvr_aux', 0, AXX, g === 'hvr' ? 0.6 * (1 - ramp(t, 0.12, 0.3)) * (t < 0.3 ? 1 : 0) : 0);
  part('hvr_aux2', g === 'hvr' && rk === 'hvr' ? -0.006 * (ramp(R, 0, 0.15) - ramp(R, 1.6, 1.8)) : 0);
  // VIPER-9X: reciprocating charging handle on every shot, locked back on empty
  part('vpr_bolt', g === 'vpr' ? Math.max(0.035 * bump(t, 0, 0.015, 0.06), S.ammo.vpr === 0 && rk !== 'vpr' ? 0.035 : 0) : 0);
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
let flashT = 0;
const casings = [], caseGeo = new THREE.CylinderGeometry(0.006, 0.006, 0.03, 8), caseMat = new THREE.MeshStandardMaterial({ color: 0xc9a040, metalness: 1, roughness: 0.3 });
const sparks = [];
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
  battle: [300, 3.6, 0.009, 0xffb860, 1, 0, 0, 3.2], smg: [280, 1.8, 0.005, 0xffe08a, 1, 0.012, 0, 2.8], lmg: [280, 4.2, 0.011, 0xff9a40, 1, 0.006, 0, 3.4],
  marksman: [420, 5, 0.006, 0xffffff, 1, 0, 0.25, 3], sniper: [600, 9, 0.008, 0xffffff, 1, 0, 0.7, 3.5], pump: [240, 1.4, 0.004, 0xffc870, 9, 0.05, 0, 2.6],
  hcannon: [320, 3, 0.012, 0xffc040, 1, 0, 0, 3.6], sidearm: [300, 2, 0.006, 0xffe6a0, 1, 0, 0, 3], launcher: [70, 1.1, 0.07, 0xffa040, 1, 0, 1.6, 5],
  fusion: [260, 2.2, 0.008, 0xd090ff, 7, 0.03, 0, 3.4] };
const tracers = window.__tracers = [], trcGeo = new THREE.CylinderGeometry(1, 1, 1, 6, 1, true).translate(0, 0.5, 0).rotateX(Math.PI / 2);
function tracer(g, end) {
  const cfg = GUNS[g], cl = gunCls(g), [spd, len, r, kcol, n, spr, smoke, gs] = TRC[cl] || TRC.ar, col = cfg.fcol || cfg.gcol || kcol;
  const a = beamStart(g, new THREE.Vector3()), dir0 = end.clone().sub(a), dist = dir0.length(); dir0.normalize();
  for (let i = 0; i < n; i++) {
    const d = dir0.clone(); if (spr) d.add(new THREE.Vector3((Math.random() - 0.5) * 2, (Math.random() - 0.5) * 2, (Math.random() - 0.5) * 2).multiplyScalar(spr)).normalize();
    const mk = (c, rr, op) => { const m = new THREE.Mesh(trcGeo, new THREE.MeshBasicMaterial({ color: c, transparent: true, opacity: op, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
      m.frustumCulled = false; m.renderOrder = 4; m.userData.r = rr; scene.add(m); return m; };
    const R0 = r * 2.6, parts = [mk(0xffffff, R0 * 0.45, 1), mk(col, R0, 0.9), mk(col, R0 * gs * 1.7, 0.3)];   // readable at range: hot core + coloured streak + wide soft glow
    const trail = smoke ? mk(cl === 'launcher' ? 0xb0aaa2 : 0xdfe6ee, r * (cl === 'launcher' ? 3.2 : 1.2), cl === 'launcher' ? 0.55 : 0.22) : null;
    if (trail) { trail.material.blending = THREE.NormalBlending; }
    tracers.push({ a: a.clone(), d, dist: n > 1 ? dist * (0.85 + Math.random() * 0.3) : dist, spd: Math.min(spd, dist / (cl === 'launcher' ? 0.35 : 0.09)) * (n > 1 ? 0.8 + Math.random() * 0.4 : 1), /* every streak stays on screen >= ~5 frames */ len, parts, trail, smoke, s: 0, done: -1, t: 0 });
  }
}
function tickTracers(dt) {
  for (let i = tracers.length - 1; i >= 0; i--) { const T = tracers[i]; T.t += dt;
    if (T.done < 0) { T.s = Math.min(T.dist, T.s + T.spd * dt); if (T.s >= T.dist) T.done = T.t; }
    const head = T.s, tailS = Math.max(0, head - T.len), p0 = T.a.clone().addScaledVector(T.d, tailS), p1 = T.a.clone().addScaledVector(T.d, head), L = Math.max(0.001, head - tailS);
    const k = T.done < 0 ? 1 : Math.max(0, 1 - (T.t - T.done) / 0.1);
    const dm = Math.max(1, p0.clone().lerp(p1, 0.5).distanceTo(camera.getWorldPosition(v2)) / 2.5);   // screen-steady width: thicker with distance
    for (const m of T.parts) { m.position.copy(p0); m.lookAt(p1); const rr = m.userData.r * dm; m.scale.set(rr, rr, L); m.material.opacity = m.material.opacity && k ? m.material.opacity : 0; m.visible = k > 0; }
    if (T.trail) { const m = T.trail; m.position.copy(T.a); m.lookAt(p1); const rr = m.userData.r * (1 + T.t * 3); m.scale.set(rr, rr, Math.max(0.001, head)); const fade = T.done < 0 ? 1 : Math.max(0, 1 - (T.t - T.done) / T.smoke); m.material.opacity = (m.userData.op ??= m.material.opacity) * fade; }
    if (T.slug) { T.slug.position.copy(p1); T.slug.lookAt(p1.clone().add(T.d)); T.slug.scale.copy(T.slug.userData.s0).multiplyScalar(Math.max(1, p1.distanceTo(camera.getWorldPosition(v2)) / T.slugK)); T.slug.visible = T.done < 0; }
    const gone = T.done >= 0 && T.t - T.done > Math.max(0.1, T.smoke);
    if (gone) { for (const m of [...T.parts, T.trail, T.slug]) if (m) { m.removeFromParent(); m.material.dispose(); } tracers.splice(i, 1); } }
}
// ---- real projectiles (on top of the per-class tracer streaks):
//  kinetic guns  -> a brass slug with a hot glowing tip riding the streak head
//  energy guns   -> laser bolts: long glowing capsule in the gun's glow colour
//  shoulder launchers -> a finned rocket with a flame plume + smoke puffs, explodes on impact
//  grenade launchers  -> a lobbed grenade on an arc (any gun in GL_IDS), explodes on impact
const GL_IDS = ['c45', 'bby', 'kbl', 'thc'];
const isEnergy = (cfg) => !!(cfg.energy || cfg.gcol || cfg.fcol || cfg.purple);
const slugGeo = new THREE.CapsuleGeometry(1, 3, 3, 8).rotateX(Math.PI / 2), slugMat = new THREE.MeshStandardMaterial({ color: 0xc8963c, metalness: 1, roughness: 0.25, emissive: 0xff7a20, emissiveIntensity: 0.6 });
function projectile(g, end) {
  const cfg = GUNS[g], cl = gunCls(g);
  if (GL_IDS.includes(g)) return lob(g, end);
  if (cl === 'launcher') return rocket(g, end);
  const n0 = tracers.length; tracer(g, end);
  for (const t of tracers.slice(n0)) {
    let m;
    if (isEnergy(cfg)) { const c = cfg.fcol || cfg.gcol || 0xb070ff; m = new THREE.Mesh(slugGeo, new THREE.MeshBasicMaterial({ color: c, toneMapped: false })); m.scale.set(0.012, 0.012, 0.09 * (cl === 'sniper' ? 2 : 1)); t.parts[0].material.color.set(c); t.slugK = 2.2; }
    else { const k = cl === 'pump' ? 0.5 : cl === 'hcannon' || cl === 'sniper' || cl === 'lmg' ? 1.3 : 1; m = new THREE.Mesh(slugGeo, slugMat); m.scale.set(0.0045 * k, 0.0045 * k, 0.006 * k); t.slugK = 3.5; }
    m.frustumCulled = false; m.userData.s0 = m.scale.clone(); scene.add(m); t.slug = m;
  }
}
const rockets = [], puffs = [], smokeTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'); const gr = x.createRadialGradient(32, 32, 0, 32, 32, 32);
  gr.addColorStop(0, 'rgba(220,215,205,0.9)'); gr.addColorStop(0.6, 'rgba(160,155,150,0.35)'); gr.addColorStop(1, 'rgba(120,120,120,0)'); x.fillStyle = gr; x.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); })();
function rocket(g, end) {
  const a = beamStart(g, new THREE.Vector3()), grp = new THREE.Group(), bm = new THREE.MeshStandardMaterial({ color: 0x4a4d38, metalness: 0.5, roughness: 0.5 });
  grp.add(new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.035, 0.32, 10).rotateX(Math.PI / 2), bm));
  grp.add(new THREE.Mesh(new THREE.ConeGeometry(0.035, 0.12, 10).rotateX(Math.PI / 2).translate(0, 0, 0.22), new THREE.MeshStandardMaterial({ color: 0x8a2a1a, metalness: 0.4, roughness: 0.4 })));
  for (let k = 0; k < 4; k++) { const f = new THREE.Mesh(new THREE.BoxGeometry(0.004, 0.06, 0.07), bm); f.position.set(0, 0, -0.14); f.rotation.z = k * Math.PI / 2; f.translateY(0.04); grp.add(f); }
  const fl = new THREE.Sprite(new THREE.SpriteMaterial({ map: flashTex, color: 0xffa040, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, toneMapped: false })); fl.position.set(0, 0, -0.24); fl.scale.setScalar(0.35); grp.add(fl);
  const L = new THREE.PointLight(0xff9040, 30, 6); L.position.set(0, 0, -0.3); grp.add(L);
  grp.position.copy(a); grp.lookAt(end); grp.traverse((o) => { o.frustumCulled = false; }); scene.add(grp);
  rockets.push({ grp, fl, a: a.clone(), end: end.clone(), d: end.clone().sub(a).normalize(), dist: a.distanceTo(end), s: 0, v: 18, puffT: 0 });
}
function lob(g, end) {
  const a = beamStart(g, new THREE.Vector3()), big = g === 'thc' || g === 'kbl', gc = GUNS[g].gcol;
  const m = new THREE.Mesh(new THREE.CapsuleGeometry(big ? 0.028 : 0.022, 0.04, 4, 10), new THREE.MeshStandardMaterial({ color: g === 'thc' ? 0x2a3a48 : 0x5e6040, metalness: 0.5, roughness: 0.45, emissive: gc || 0x000000, emissiveIntensity: gc ? 0.6 : 0 }));
  m.castShadow = true; scene.add(m); grenades.push({ m, from: a.clone(), end: end.clone(), T: Math.max(0.25, a.distanceTo(end) / 32), t0: S.time, glow: gc });
}
function boomAt(p, col = 0xffb070, size = 1) {
  sfx('boom'); const fb = new THREE.Sprite(new THREE.SpriteMaterial({ map: flashTex, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, color: col }));
  fb.position.copy(p); scene.add(fb); const L = new THREE.PointLight(0xffa040, 400 * size, 16); L.position.copy(p).add(v2.set(0, 0.3, 0)); scene.add(L); booms.push({ fb, L, t: 0, size });
  for (let k = 0; k < 60 * size; k++) spark(p, v2.set(0, 1, 0), k % 3 ? 0xffa040 : 0x808080);
  for (let k = 0; k < 10 * size; k++) puff(p.clone().add(new THREE.Vector3((Math.random() - 0.5) * 0.6, Math.random() * 0.4, (Math.random() - 0.5) * 0.6)), 0.6 + Math.random() * 0.6, 1.6);
}
function puff(p, s0, life) { const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: smokeTex, transparent: true, depthWrite: false, opacity: 0.55 })); sp.position.copy(p); sp.scale.setScalar(s0); scene.add(sp); puffs.push({ sp, s0, life, t: 0 }); }
function stepRockets(dt) {
  for (let i = rockets.length - 1; i >= 0; i--) { const R = rockets[i]; R.v = Math.min(70, R.v + dt * 160); R.s = Math.min(R.dist, R.s + R.v * dt);
    R.grp.position.copy(R.a).addScaledVector(R.d, R.s); R.grp.rotateZ(dt * 12); R.fl.scale.setScalar(0.3 + Math.random() * 0.2);
    R.puffT -= dt; if (R.puffT <= 0) { R.puffT = 0.012; puff(R.grp.position.clone().addScaledVector(R.d, -0.3), 0.12, 0.9); }
    if (R.s >= R.dist) { scene.remove(R.grp); rockets.splice(i, 1); boomAt(R.end, 0xffb070, 1.3); } }
  for (let i = puffs.length - 1; i >= 0; i--) { const P = puffs[i]; P.t += dt; const u = P.t / P.life; P.sp.scale.setScalar(P.s0 * (1 + u * 4)); P.sp.material.opacity = 0.55 * (1 - u); P.sp.position.y += dt * 0.3;
    if (u >= 1) { scene.remove(P.sp); P.sp.material.dispose(); puffs.splice(i, 1); } }
}
function tickBeams(dt) {
  for (let i = beams.length - 1; i >= 0; i--) { const b = beams[i]; b.t += dt; const k = Math.max(0, 1 - b.t / b.life);
    b.parts.forEach((m, j) => { m.material.opacity = [1, 0.75, 0.22][j] * k; const r = [0.35, 1, 3][j] * b.w * (0.4 + 0.6 * k); m.scale.x = m.scale.y = r; });
    if (b.t >= b.life) { b.parts.forEach((m) => { m.removeFromParent(); m.material.dispose(); }); beams.splice(i, 1); } }
}
function shot(g) { if (LFX[g]) LFX[g].surge = 0.9;
  const cfg = GUNS[g]; S.ammo[g]--; hud();
  muzzle(g, v1); flash.position.copy(v1); flash.scale.setScalar(cfg.flash); flash.material.color.set(cfg.fcol || (cfg.purple ? 0xb070ff : 0xffffff)); flash.visible = !S.fp;   // first person: the viewmodel draws its own flash
  flashLight.position.copy(v1); flashLight.color.set(cfg.fcol || (cfg.purple ? 0x9a50ff : 0xffb060)); flashLight.intensity = 25 * cfg.flash; flashT = cfg.purple || cfg.energy ? 0.12 : 0.05;
  sfxGun(g, gunCls(g), !!(GUNS[g].energy || GUNS[g].gcol || GUNS[g].fcol)); shakeShot(g); if (g === 'rifle') casing(g);
  // Apex-style shot: from the eye through the crosshair, inside the current spread cone, flown as a real projectile
  camera.updateMatrixWorld(); const o = camera.getWorldPosition(new THREE.Vector3()), fwd = camera.getWorldDirection(new THREE.Vector3());
  const cl = gunCls(g), B = BAL[cl] || BAL.ar, shotgun = cl === 'pump' || g === 'shotgun' || g === 'defender';
  if (cfg.beam) {                                            // lasers stay hitscan
    ray.set(o, dirAt(fwd, coneDeg(g) * Math.sqrt(Math.random()), Math.random() * 6.283)); const h = ray.intersectObjects(targets, false)[0];
    beam(g, h ? h.point.clone() : ray.ray.at(80, new THREE.Vector3())); if (h) impact(g, { h, point: h.point }); return; }
  if (g === 'trusted') return;
  const n = shotgun ? 9 : 1, R = [];                         // shotguns: fixed pattern (centre + ring of 8), tighter in ADS
  for (let i = 0; i < n; i++) { const d = shotgun ? dirAt(fwd, i ? 3.2 - 1.0 * adsAmt() : 0, (i - 1) / 8 * 6.283) : dirAt(fwd, coneDeg(g) * Math.sqrt(Math.random()), Math.random() * 6.283);
    R.push(flight(o, d, B[0] * HU, B[1])); }
  const n0 = tracers.length; projectile(g, R[0].point.clone());
  for (const t of tracers.slice(n0)) t.spd = t.dist / Math.max(R[0].t, 1 / 90);   // streak flies at the bullet's real speed
  if (!GL_IDS.includes(g) && cl !== 'launcher') for (const r of R) waitT(r.t).then(() => impact(g, r));
}
const cellMat = new THREE.MeshStandardMaterial({ color: 0x30383c, emissive: 0x30e0d0, emissiveIntensity: 0.8, metalness: 0.6, roughness: 0.4 });
// All-Trusted: a real lobbed round (arc to the crosshair point), detonation = fireball sprite + light + debris + delayed boom
const grenades = [], booms = [];
function grenade() {
  ray.setFromCamera(new THREE.Vector2(0, 0), camera); const h = ray.intersectObjects(targets, false)[0]; muzzle('trusted', v1);
  const end = h ? h.point.clone() : camera.getWorldPosition(new THREE.Vector3()).add(camera.getWorldDirection(new THREE.Vector3()).multiplyScalar(30));
  const m = new THREE.Mesh(new THREE.CapsuleGeometry(0.02, 0.03, 4, 8), new THREE.MeshStandardMaterial({ color: 0x5e6040, metalness: 0.4, roughness: 0.5 })); m.castShadow = true; scene.add(m);
  if (h) h.object.userData.hit = 1;
  grenades.push({ m, from: v1.clone(), end, T: Math.max(0.2, v1.distanceTo(end) / 40), t0: S.time });
}
function stepGrenades(dt) {
  for (let i = grenades.length - 1; i >= 0; i--) { const g = grenades[i], u = Math.min((S.time - g.t0) / g.T, 1);
    g.m.position.lerpVectors(g.from, g.end, u); g.m.position.y += Math.sin(u * Math.PI) * g.T * 1.2; g.m.rotation.x += dt * 20;
    if (u >= 1) { scene.remove(g.m); grenades.splice(i, 1); boomAt(g.end, g.glow ? 0x9fe8ff : 0xffb070, 1); } }
  for (let i = booms.length - 1; i >= 0; i--) { const b = booms[i]; b.t += dt; b.fb.scale.setScalar((1.6 + 7 * Math.sqrt(b.t)) * (b.size || 1)); b.fb.material.opacity = Math.max(0, 1 - b.t * 1.8); b.L.intensity = 400 * Math.max(0, 1 - b.t * 2.5);
    if (b.t > 0.6) { scene.remove(b.fb, b.L); booms.splice(i, 1); } }
}
function casing(g) {
  const b = bones[g + '_root']; if (!b) return; b.getWorldPosition(v1); b.getWorldQuaternion(q1);
  const m = new THREE.Mesh(caseGeo, g === 'shotgun' || g === 'defender' ? new THREE.MeshStandardMaterial({ color: g === 'defender' ? 0x203a70 : 0xa02018, roughness: 0.5 }) : GUNS[g].energy ? cellMat : caseMat); m.position.copy(v1).add(v2.set(0, 0.05, 0));
  if (g === 'shotgun' || g === 'defender') m.scale.set(2.2, 2, 2.2); if (g === 'reissue') m.scale.set(1.25, 1.6, 1.25); if (GUNS[g].energy) m.scale.set(1.5, 1.3, 1.5); m.castShadow = true; scene.add(m);
  const side = new THREE.Vector3(-1, 0, 0).applyQuaternion(man.quaternion);
  casings.push({ m, v: side.multiplyScalar(1.6 + Math.random()).add(v2.set(0, 2 + Math.random(), 0)), w: new THREE.Vector3(Math.random() * 20, Math.random() * 20, 0), t: 0 });
}
function spark(p, n, col) {
  const m = new THREE.Mesh(new THREE.SphereGeometry(0.012, 4, 4), new THREE.MeshBasicMaterial({ color: typeof col === 'number' ? col : col ? 0xc080ff : 0xffc060, toneMapped: false }));
  m.position.copy(p); scene.add(m); sparks.push({ m, v: n.clone().multiplyScalar(2 + Math.random() * 3).add(new THREE.Vector3(Math.random() - 0.5, Math.random(), Math.random() - 0.5).multiplyScalar(2)), t: 0 });
}
// procedural audio: layered per-gun recipes live in sfx.js
let AC = null;
function sfx(k) { SFXP(k); }

// ---------------------------------------------------------------- input
const keys = {};
addEventListener('keydown', (e) => {
  keys[e.code] = true;
  if (e.code.startsWith('Digit') || e.code === 'Minus') { const i = e.code === 'Minus' ? 10 : (+e.code.slice(5) + 9) % 10; if (ORDER[i]) equip(ORDER[i]); }
  if (e.code === 'KeyR') { if (S.dead) die(); else reload(); }
  if ((e.code === 'KeyC' || e.code === 'ControlLeft') && !S.dead && !e.repeat) { if (S.move === 'slide') { S.move = 'normal'; S.crouch = false; } else if (!S.airborne && hsp() >= MV.slideMin * 0.97) startSlide(); else if (S.move === 'normal' && !S.airborne) S.crouch = !S.crouch; }
  if (e.code === 'Space' && !INS.on) { e.preventDefault(); if (!S.dead) jump(); }
  if (e.code === 'KeyH' && !S.dead) { sfx('drop'); playFull('mx_hit_react', { fade: 0.06 }); }
  if (e.code === 'KeyK') die();
  if (e.code === 'KeyV') { S.fp = !S.fp; if (!S.fp && fp) fp.hide(); }
  if (e.code === 'KeyF' && S.fp && fp) fp.inspect();
  if (e.code === 'KeyQ') equip(ORDER[(ORDER.indexOf(S.want || S.gun) + ORDER.length - 1) % ORDER.length]);
  if (e.code === 'KeyE') equip(ORDER[(ORDER.indexOf(S.want || S.gun) + 1) % ORDER.length]);
});
addEventListener('keyup', (e) => { keys[e.code] = false; });
canvas.addEventListener('mousedown', (e) => {
  if (INS.on) return;
  if (!AC) AC = audioStart();
  if (document.pointerLockElement !== canvas) { try { const p = canvas.requestPointerLock(); if (p && p.catch) p.catch(() => {}); } catch (_) {} return; }
  if (e.button === 0) { S.trigger = true; fire(); }
  if (e.button === 2) setAds(true);
});
addEventListener('mouseup', (e) => { if (e.button === 0) S.trigger = false; if (e.button === 2) setAds(false); });
canvas.addEventListener('contextmenu', (e) => e.preventDefault());
addEventListener('mousemove', (e) => { if (document.pointerLockElement !== canvas) return; S.yaw -= e.movementX * 0.0022; S.pitch = THREE.MathUtils.clamp(S.pitch - e.movementY * 0.0022, -0.6, 0.6); });
addEventListener('wheel', (e) => !INS.on && equip(ORDER[(ORDER.indexOf(S.want || S.gun) + (e.deltaY > 0 ? 1 : ORDER.length - 1)) % ORDER.length]));

function hud() {
  if (!S.gun) return; const c = GUNS[S.gun];
  hudEl.innerHTML = `<b>${c.label}</b><span>${S.ammo[S.gun]} / ${c.mag}</span><div class=k>I: animation inspector · 1-9 0 - / Q E / wheel: weapon · LMB fire${c.auto ? ' (hold)' : ''} · RMB aim · R reload · WASD move · Shift sprint (any direction) · C crouch / slide while sprinting · Space jump · jump into a ledge + W: mantle · W into a wall in the air: climb · H hit · K die/get up · V first/third person · F inspect (first person)</div><div class=k>arms: ${S.upperAct ? S.upperAct.getClip().name.replace('_up', '') : ''} | ${S.vel.length().toFixed(1)} m/s</div>`;
}

// ---------------------------------------------------------------- loop
const clock = new THREE.Clock(); let hudT = 0;
const camPos = new THREE.Vector3(), camLook = new THREE.Vector3();
function frame() {
  requestAnimationFrame(frame);
  if (window.__hold || window.__pause) { clock.getDelta(); return; }        // test harness drives step() instead (__pause keeps the per-gun hold, __hold overrides it)
  const dt = clock.getDelta(), t0 = performance.now(); step(Math.min(dt, 0.05)); lfxTick(performance.now() / 1000, Math.min(dt, 0.05));
  // dynamic resolution: if frames run long, drop the render scale (down to 0.7) and creep back up when there is headroom
  DYN.cpu = DYN.cpu * 0.95 + (performance.now() - t0) * 0.05;
  if (!HQ && dt < 0.25) { DYN.ft = DYN.ft * 0.95 + dt * 1000 * 0.05; if (++DYN.n > 30) { const pr = renderer.getPixelRatio();
    if (DYN.ft > 24 && pr > 0.71) { renderer.setPixelRatio(Math.max(0.7, pr - 0.1)); DYN.n = 0; } else if (DYN.ft < 15 && pr < 1) { renderer.setPixelRatio(Math.min(1, pr + 0.05)); DYN.n = 0; } } }
}
const DYN = { ft: 16, n: 0, cpu: 5 }; window.__DYN = DYN;
let XH = null; { const el = document.getElementById('x'); if (el && el.getContext) XH = createCrosshair(el); }
const _xhRay = new THREE.Raycaster(), _xhC = new THREE.Vector2(0, 0); let _xhN = 0, _xhOver = false;
function xhExtra() {   // crosshair state: ADS amount, over-target tint (ray every 3rd frame), ammo, reload progress
  const fp = window.__fp, g = S.gun, cfg = GUNS[g] || {}; if (g && fp && fp.FPG && fp.FPG[g] && fp.FPG[g].ucClass && !cfg.ucClass) cfg.ucClass = fp.FPG[g].ucClass;
  if ((_xhN++ % 3) === 0 && targets.length) { camera.updateMatrixWorld(); _xhRay.setFromCamera(_xhC, camera); _xhRay.far = 120; _xhOver = _xhRay.intersectObjects(targets, true).length > 0; }
  const rl = S.busy && S.reloadKind === g && S.reloadDur > 0 ? Math.min(1, (S.time - S.reloadT) / S.reloadDur) : -1;
  const cone = g ? THREE.MathUtils.degToRad(coneDeg(g)) : 0, conePx = Math.tan(cone) / Math.tan(THREE.MathUtils.degToRad(camera.fov / 2)) * innerHeight / 2;
  return { conePx, ads: S.fp && fp && fp.state ? fp.state.ads : (S.ads ? 1 : 0), over: _xhOver, ammo: S.ammo && S.ammo[g], mag: cfg.mag, reload: rl };
}
function step(dt) {
  if (!mixer) return;
  if (INS.on) { inspectorFrame(dt); renderer.render(scene, camera); return; }
  S.time += dt; for (let i = S.timers.length - 1; i >= 0; i--) if (S.time >= S.timers[i][0]) { const res = S.timers[i][1]; S.timers.splice(i, 1); res(); }
  const f = (keys.KeyW ? 1 : 0) - (keys.KeyS ? 1 : 0), r = (keys.KeyD ? 1 : 0) - (keys.KeyA ? 1 : 0);
  if (S.dead || S.fullAct) { S.vel.multiplyScalar(Math.exp(-dt * 8)); locomotion(dt, 0, 0); blend(dt); mixer.update(dt); placeHolstered(); enforceGun(); renderer.render(scene, camera); return; }
  const moving = f || r;
  const sprint = S.move === 'normal' && keys.ShiftLeft && f > 0 && !S.ads && !S.crouch && !(S.trigger && S.gun) && !(performance.now() / 1000 < (S.noSprint || 0));
  S.sprintFwd = f > 0 && !r;
  if (sprint !== S.sprint) { S.sprint = sprint; if (sprint) S.ads = false; }
  const fw = new THREE.Vector3(Math.sin(S.yaw), 0, Math.cos(S.yaw)), rt = new THREE.Vector3(-Math.cos(S.yaw), 0, Math.sin(S.yaw));
  const dir = fw.clone().multiplyScalar(f).addScaledVector(rt, r); if (moving) dir.normalize();
  let face = S.yaw;
  if (S.move === 'slide' && hsp() > 0.3) face = Math.atan2(S.vel.x, S.vel.z);   // slide: body turns into the travel direction
  man.rotation.y = face;
  const speed = locomotion(dt, f, r);                       // ground speed the leg clips are playing at (= Apex wish speed)
  apexMove(dt, dir, moving ? speed : 0);
  if (S.time - (S.bloomT || 0) > 0.12) S.bloom = Math.max(0, (S.bloom || 0) - dt * 2.5);
  if (S.trigger && S.gun && GUNS[S.gun].auto) fire();
  climbUndo();
  blend(dt);
  mixer.update(dt);
  if (S.airborne) {                                         // physics owns the height: keep the clip's hips from adding its own rise
    const h = bones.mixamorigHips; man.updateMatrixWorld(true); const wp = h.getWorldPosition(new THREE.Vector3());
    const dy = wp.y - (man.position.y + 0.93); if (dy > 0) { wp.y -= dy; h.position.copy(h.parent.worldToLocal(wp)); h.updateMatrixWorld(true); }
  }
  procFrame();
  S.cfix = THREE.MathUtils.damp(S.cfix, S.cfixT, 10, dt);
  chestFix(S.cfix, S.one ? S.one.getClip().name.replace('_up', '') : S.poseName);
  lookForward(S.pitch);                                     // lean/look first, then lock the hands onto the gun
  wrist();
  hW = THREE.MathUtils.damp(hW, handTarget(), 30, dt);
  applyGrips(dt, S.upperAct && S.upperAct.getClip().name, S.upperAct);
  aimAtCrosshair(dt);
  recoil();
  placeHolstered();
  enforceGun();
  // fx
  if (flashT > 0) { flashT -= dt; if (S.gun) { muzzle(S.gun, v1); flash.position.copy(v1); flashLight.position.copy(v1); } if (flashT <= 0) { flash.visible = false; flashLight.intensity = 0; } }
  if (S.charging && S.gun && !S.fp) { muzzle(S.gun, v1); flash.position.copy(v1); flash.visible = true; flash.material.color.set(0x9050ff); flash.scale.setScalar(0.08 + Math.random() * 0.12); }
  tickBeams(dt); tickTracers(dt); stepRockets(dt);
  for (let i = casings.length - 1; i >= 0; i--) { const c = casings[i]; c.t += dt; c.v.y -= 9.8 * dt; c.m.position.addScaledVector(c.v, dt); c.m.rotation.x += c.w.x * dt; c.m.rotation.z += c.w.y * dt;
    if (c.m.position.y < 0.01) { c.m.position.y = 0.01; c.v.multiplyScalar(0.35); c.v.y = Math.abs(c.v.y) * 0.5; c.w.multiplyScalar(0.5); }
    if (c.t > 6) { scene.remove(c.m); casings.splice(i, 1); } }
  stepGrenades(dt);
  for (let i = sparks.length - 1; i >= 0; i--) { const s = sparks[i]; s.t += dt; s.v.y -= 9.8 * dt; s.m.position.addScaledVector(s.v, dt); s.m.scale.setScalar(Math.max(0.01, 1 - s.t * 3)); if (s.t > 0.35) { scene.remove(s.m); sparks.splice(i, 1); } }
  for (const t of targets) if (t.userData.hit > 0) { t.userData.hit = Math.max(0, t.userData.hit - dt * 3); t.rotation.x = -t.userData.hit * 0.5; }
  // camera
  if (S.fp && fp) {                                       // first person: steady eye at the body (no head-bone jitter) + recoil kick
    S.eyeH = THREE.MathUtils.damp(S.eyeH || 1.62, S.move === 'slide' ? 0.95 : S.crouch ? 1.15 : 1.62, 12, dt);
    const cb = fp.cam || { y: 0, roll: 0 };                 // footstep head bob / sprint roll from the viewmodel (subtle)
    camPos.set(man.position.x, man.position.y + S.eyeH + cb.y, man.position.z); camera.position.copy(camPos);
    SHK.t += dt * 60; SHK.a *= Math.exp(-dt * 18); SHK.f *= Math.exp(-dt * 14);
    const p = S.pitch + fp.kick.p + SHK.a * Math.sin(SHK.t * 1.7) * (S.ads ? 0.5 : 1), y = S.yaw + fp.kick.y + SHK.a * Math.sin(SHK.t * 2.3 + 1) * (S.ads ? 0.5 : 1);
    camLook.set(Math.sin(y) * Math.cos(p), Math.sin(p), Math.cos(y) * Math.cos(p)).add(camPos); camera.lookAt(camLook); if (cb.roll) camera.rotateZ(cb.roll); camera.near = 0.05;
  } else {
    const dist = S.ads ? 1.25 : 1.9, sh = S.ads ? -0.5 : -0.62;   // negative = camera over the RIGHT shoulder (gun side)
    const fw = new THREE.Vector3(Math.sin(S.yaw) * Math.cos(S.pitch), Math.sin(S.pitch), Math.cos(S.yaw) * Math.cos(S.pitch));
    const rt = new THREE.Vector3(-Math.cos(S.yaw), 0, Math.sin(S.yaw));
    camPos.copy(man.position).add(new THREE.Vector3(0, S.move === 'slide' ? 1.05 : S.crouch ? 1.2 : 1.66, 0)).addScaledVector(fw, -dist).addScaledVector(rt, -sh);
    camera.position.lerp(camPos, 1 - Math.exp(-dt * 18)); camLook.copy(camera.position).add(fw); camera.lookAt(camLook); camera.near = 0.05;
  }
  camera.fov = THREE.MathUtils.lerp(camera.fov, S.fp && fp ? fp.fov() : S.ads ? (S.gun === 'sniper' ? 25 : 40) : 55, 1 - Math.exp(-dt * 12)) + SHK.f * (S.ads ? 0.4 : 1) * 0.35; camera.updateProjectionMatrix();   // shot punch widens the view for a beat
  sun.position.set(man.position.x + 4, 8, man.position.z - 3); sun.target.position.copy(man.position);
  if (window.__cam) { const [x, y, z, tx, ty, tz] = window.__cam; camera.position.set(x, y, z).add(man.position); camera.lookAt(man.position.x + tx, ty, man.position.z + tz); camera.fov = 35; camera.updateProjectionMatrix(); }
  hudT += dt; if (hudT > 0.2) { hudT = 0; hud(); }
  man.visible = !(S.fp && fp && !window.__cam);
  if (fp && fp.tpsSight) fp.tpsSight(S.gun);   // rocket launchers: physical side sight on the third-person gun too
  if (S.fp && fp && !window.__cam) { camera.updateMatrixWorld(); fp.update(dt, camera); }
  renderer.render(scene, camera);
  if (S.fp && fp && !window.__cam) fp.render();
  if (XH) XH.update(dt, S, GUNS, S.sprint || S.dead || !!window.__cam || INS.on, xhExtra());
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
  if (!INS.skel) { INS.skel = new THREE.SkeletonHelper(man); INS.skel.visible = false; INS.skel.material.depthTest = false; scene.add(INS.skel); }
  if (on) { hW = 1; S.freeW = S.rhW = S.lhW = S.pumpY = 0; if (document.pointerLockElement) document.exitPointerLock(); man.position.set(0, 0, 0); man.rotation.y = 0; insBuild(); insView('3/4'); }
  else { camera.clearViewOffset(); mixer.stopAllAction(); W.clear(); S.one = null; const g = S.gun; S.gun = null; S.busy = false; for (const n of ORDER) setGunVisible(n, false); equip(g || 'rifle'); }
}
let drag = null;
canvas.addEventListener('pointerdown', (e) => { if (INS.on) { drag = [e.clientX, e.clientY]; canvas.setPointerCapture(e.pointerId); } });
canvas.addEventListener('pointermove', (e) => { if (INS.on && drag) { INS.yaw -= (e.clientX - drag[0]) * 0.008; INS.pit = THREE.MathUtils.clamp(INS.pit + (e.clientY - drag[1]) * 0.006, -0.3, 1.4); drag = [e.clientX, e.clientY]; } });
canvas.addEventListener('pointerup', () => { drag = null; });
canvas.addEventListener('wheel', (e) => { if (INS.on) INS.dist = THREE.MathUtils.clamp(INS.dist * (e.deltaY > 0 ? 1.1 : 0.9), 0.4, 8); });
addEventListener('keydown', (e) => {
  if (e.code === 'KeyI') insToggle(!INS.on);
  if (!INS.on) return;
  if (e.code === 'ArrowRight') insStep(1); if (e.code === 'ArrowLeft') insStep(-1);
  if (e.code === 'Space') { e.preventDefault(); insEl.querySelector('#iplay').click(); }
});
function inspectorFrame(dt) {
  mixer.update(INS.playing ? dt * INS.speed : 0);
  if (!/death|jump|hit|boxing/.test(INS.clipName)) { lookForward(0); applyGrips(null, INS.clipName, INS.act); }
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

function resize() { const w = innerWidth, h = innerHeight; renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix(); if (fp) fp.resize(w, h); }
addEventListener('resize', resize); resize();
init().then(() => { fp = createFP({ studio: STUDIO, man, mainBones: bones, GRIP, S, renderer, scene, sun, clips, ORDER, K, sfx, GUNS, flashTex }); fp.resize(innerWidth, innerHeight); if (!HQ) for (const sc of [scene, fp.vmScene]) sc.traverse((o) => { if (o.isMesh) for (const m of [].concat(o.material)) if (m.transmission > 0) {   // transmission glass re-renders the whole scene into a second pass: swap for plain see-through glass
      m.transmission = 0; m.transparent = true; m.opacity = Math.min(m.opacity, 0.35); m.depthWrite = false; m.needsUpdate = true; } });
  { // share one Skeleton between skinned meshes bound to the same bones with the same bind matrices (the outfit is ~200 pieces:
    // separate skeletons recomputed + re-uploaded 134 bone matrices per piece per frame)
    let shared = 0; for (const sc of [scene, fp.vmScene]) { const pool = new Map();
      sc.traverse((o) => { if (!o.isSkinnedMesh) return; const sk = o.skeleton, key = sk.bones.map((b) => b.id).join(',') + '|' + sk.boneInverses.map((m) => m.elements.map((v) => v.toFixed(4)).join(',')).join(';');
        const hit = pool.get(key); if (hit) { if (hit !== sk) { o.skeleton = hit; shared++; } } else pool.set(key, sk); }); }
    window.__skShared = shared; }
  window.__fp = fp; window.__renderer = renderer; window.__scene = scene; try { const bad = fp.reloadAudit(); for (const g of Object.keys(fp.sock)) { const a = reloadSpec(g, gunCls(g), true, GUNS[g] || {}, (p) => meshIn(bones[g + "_" + p])).st, b = fp.styleOf(g); if (a !== b) bad.push([g, b, "gameplay reload style " + a + " != hands " + b]); } if (bad.length) console.error("RELOAD GATE FAIL", JSON.stringify(bad)); window.__reloadAudit = bad; } catch (e) { console.error("reload gate", e); } if (location.search.includes('fp')) S.fp = true; loadEl.style.display = 'none'; holsterTo('pistol', 'H'); equip('rifle'); frame(); if (location.search.includes('inspect')) setTimeout(() => insToggle(true), 50); window.__S = S; window.__man = man; window.__mixer = mixer; window.__equip = equip; window.__fire = fire; window.__reload = reload; window.__clips = clips; window.__bones = bones; window.__GRIP = GRIP; window.__jump = jump; window.__startSlide = startSlide; window.__W = W; window.__slotOf = slotOf; window.__camera = camera; window.__step = step; window.__keys = keys; })
  .catch((e) => { loadEl.textContent = 'LOAD ERROR: ' + e.message; console.error(e); });
// weapon archetype for sounds / tracers: Rare `cls`, Uncommon class from fp.js, else the base-gun table
const SHAKE = { ar: [0.0045, 0.9], carbine: [0.004, 0.8], pulse: [0.004, 0.8], battle: [0.007, 1.4], smg: [0.003, 0.6], lmg: [0.0055, 1.1], marksman: [0.009, 1.8],
  sniper: [0.014, 2.8], pump: [0.013, 2.6], hcannon: [0.011, 2.2], sidearm: [0.004, 0.8], launcher: [0.016, 3.2], fusion: [0.012, 2.4] };
const SHK = { a: 0, f: 0, t: 0 };
function shakeShot(g) { const [a, f] = SHAKE[gunCls(g)] || SHAKE.ar; SHK.a = Math.min(0.03, Math.max(SHK.a, a) + a * 0.3); SHK.f = Math.max(SHK.f, f); }
function gunCls(g) { if (window.__fp && window.__fp.CLS) return window.__fp.CLS(g); const cfg = GUNS[g] || {}; const P = window.__fp && window.__fp.FPG && window.__fp.FPG[g]; return archOf(g, P && P.ucClass ? { ...cfg, ucClass: P.ucClass } : cfg); }
