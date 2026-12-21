// Bundles three.js + game code + GLB + textures into one offline HTML file.
// Usage: node build.mjs [pistol|shotgun|revolver|rifle|sniper|charge|tenna]
import { build } from 'esbuild';
import { readFileSync, writeFileSync, mkdirSync, existsSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const which = process.argv[2] || 'pistol';
const CFG = {
  pistol: { assets: 'assets', glb: 'sidearm09.glb', entry: 'src/main.js', dist: 'index.html', out: 'SIDEARM09.html', html: [] },
  shotgun: {
    assets: 'assets_sg', glb: 'shotgun.glb', entry: 'src/shotgun.gen.js', part: 'src/shotgun.part.js', dist: 'shotgun.html', out: 'KNOCKEMDEAD.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Knock ’Em Dead — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>KNOCK ’EM <b>DEAD</b></h1><p>1974 PUMP SHOTGUN · RL-UN-0DOS4 // SN: 114389</p>'],
      ['LOADING SIDEARM.09', 'LOADING KNOCK ’EM DEAD'], ['>17+1<', '>5+1<']],
  },
  revolver: {
    assets: 'assets_rv', glb: 'revolver.glb', entry: 'src/revolver.gen.js', part: 'src/revolver.part.js', dist: 'revolver.html', out: 'BIGDADY.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Big Dady — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>BIG <b>DADY</b></h1><p>1974 HAND CANNON · CF-A4 // UNIT 71</p>'],
      ['LOADING SIDEARM.09', 'LOADING BIG DADY'], ['>17+1<', '>6/6<']],
  },
  rifle: {
    assets: 'assets_ar', glb: 'rifle.glb', entry: 'src/rifle.gen.js', part: 'src/rifle.part.js', dist: 'rifle.html', out: 'MILITARY.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Military — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>MILI<b>TARY</b></h1><p>1974 ASSAULT RIFLE · MODEL C-G / PROD-UTIL · SN: DK-6784-B</p>'],
      ['LOADING SIDEARM.09', 'LOADING MILITARY'], ['>17+1<', '>20+1<']],
  },
  sniper: {
    assets: 'assets_sn', glb: 'sniper.glb', entry: 'src/sniper.gen.js', part: 'src/sniper.part.js', dist: 'sniper.html', out: 'RAMPAGER.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Rampager — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>RAM<b>PAGER</b></h1><p>1974 SNIPER RIFLE · MASS-PRODUCTION UNIT · SN. ODO-UA-11384</p>'],
      ['LOADING SIDEARM.09', 'LOADING RAMPAGER'], ['>17+1<', '>5+1<']],
  },
  mbz: {
    assets: 'assets_leg_mbz', glb: 'mbz.glb', entry: 'src/mbz.gen.js', part: 'src/mbz.part.js', dist: 'mbz.html', out: 'MOARBOOLETZ.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Moar Booletz — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>MOAR <b>BOOLETZ</b></h1><p>MYTHIC DRUM-FED AUTO SHOTGUN · 32-ROUND ROTARY DRUM · 12 GA</p>'],
      ['LOADING SIDEARM.09', 'LOADING MOAR BOOLETZ'], ['>17+1<', '>32+0<'], ['--cu:#d0803f', '--cu:#ffa030']],
  },
  vld: {
    assets: 'assets_leg_vld', glb: 'vld.glb', entry: 'src/vld.gen.js', part: 'src/vld.part.js', dist: 'vld.html', out: 'VILELEAD.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Vile Lead — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>VILE <b>LEAD</b></h1><p>MYTHIC VIPER BELT-FED LMG · TWIN 60-ROUND DRUMS · .308</p>'],
      ['LOADING SIDEARM.09', 'LOADING VILE LEAD'], ['>17+1<', '>120+0<'], ['--cu:#d0803f', '--cu:#30ff86']],
  },
  lsk: {
    assets: 'assets_leg_lsk', glb: 'lsk.glb', entry: 'src/lsk.gen.js', part: 'src/lsk.part.js', dist: 'lsk.html', out: 'LILSHOCKA.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Lil Shocka Jr — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>LIL <b>SHOCKA JR</b></h1><p>MYTHIC ARC TARGET SIDEARM · BRASS BULL BARREL · LIGHTNING CELL</p>'],
      ['LOADING SIDEARM.09', 'LOADING LIL SHOCKA JR'], ['>17+1<', '>10/10<'], ['--cu:#d0803f', '--cu:#a24cff']],
  },
  ppc: {
    assets: 'assets_leg_ppc', glb: 'ppc.glb', entry: 'src/ppc.gen.js', part: 'src/ppc.part.js', dist: 'ppc.html', out: 'POPCORNPOPPER.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Popcorn Popper — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>POPCORN POPPER</h1><p>MYTHIC GLASS-DRUM GRENADE LAUNCHER · BRASS HOPPER · RED SKELETON STOCK</p>'],
      ['LOADING SIDEARM.09', 'LOADING POPCORN POPPER'], ['>17+1<', '>6/6<'], ['--cu:#d0803f', '--cu:#ffa22a']],
  },
  pbx: {
    assets: 'assets_leg_pbx', glb: 'pbx.glb', entry: 'src/pbx.gen.js', part: 'src/pbx.part.js', dist: 'pbx.html', out: 'PROTOTYPEBLASTER.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Prototype Blaster — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>PROTOTYPE BLASTER</h1><p>MYTHIC TWIN-RAIL TRACE RIFLE · CRYSTAL EMITTER · HOSE-LOOP STOCK</p>'],
      ['LOADING SIDEARM.09', 'LOADING PROTOTYPE BLASTER'], ['>17+1<', '>80/80<'], ['--cu:#d0803f', '--cu:#4ab8ff']],
  },
  twl: {
    assets: 'assets_leg_twl', glb: 'twl.glb', entry: 'src/twl.gen.js', part: 'src/twl.part.js', dist: 'twl.html', out: 'THEWALL.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>The Wall — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>THE WALL</h1><p>MYTHIC PATROL SLUG SHOTGUN · STRAPPED SHROUD · GLOWING CHRONO RING</p>'],
      ['LOADING SIDEARM.09', 'LOADING THE WALL'], ['>17+1<', '>5/5<'], ['--cu:#d0803f', '--cu:#ff9a2a']],
  },
  old: {
    assets: 'assets_leg_old', glb: 'old.glb', entry: 'src/old.gen.js', part: 'src/old.part.js', dist: 'old.html', out: 'THEOLDENDAYS.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>The Olden Days — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>THE OLDEN DAYS</h1><p>MYTHIC GLOW-CELL BATTLE RIFLE · SOLDIER ORDER · BAYONET</p>'],
      ['LOADING SIDEARM.09', 'LOADING THE OLDEN DAYS'], ['>17+1<', '>10/10<'], ['--cu:#d0803f', '--cu:#ffb040']],
  },
  rgl: {
    assets: 'assets_leg_rgl', glb: 'rgl.glb', entry: 'src/rgl.gen.js', part: 'src/rgl.part.js', dist: 'rgl.html', out: 'RO9UEL1KE.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>RO9UEL1KE — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>RO9UEL1KE</h1><p>MYTHIC RETRO-CARTRIDGE SHOTGUN · FOUR BARRELS · TWIN PLASMA CHAMBERS</p>'],
      ['LOADING SIDEARM.09', 'LOADING RO9UEL1KE'], ['>17+1<', '>2/2<'], ['--cu:#d0803f', '--cu:#40a8ff']],
  },
  fbe: {
    assets: 'assets_leg_fbe', glb: 'fbe.glb', entry: 'src/fbe.gen.js', part: 'src/fbe.part.js', dist: 'fbe.html', out: 'FLAMEBURSTENGINE.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Flameburst Engine — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>FLAMEBURST ENGINE</h1><p>MYTHIC ENGINE ROCKET LAUNCHER · EXHAUST STACKS · EXPOSED PULLEYS</p>'],
      ['LOADING SIDEARM.09', 'LOADING FLAMEBURST ENGINE'], ['>17+1<', '>1/1<'], ['--cu:#d0803f', '--cu:#ff7a20']],
  },
  aac: {
    assets: 'assets_leg_aac', glb: 'aac.glb', entry: 'src/aac.gen.js', part: 'src/aac.part.js', dist: 'aac.html', out: 'ALLAMERICANCOMPENSATOR.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>All-American Compensator — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>ALL-AMERICAN COMPENSATOR</h1><p>MYTHIC LIBERTY PUMP SHOTGUN · LED STRIP · GLOWING TUBE</p>'],
      ['LOADING SIDEARM.09', 'LOADING ALL-AMERICAN COMPENSATOR'], ['>17+1<', '>7/7<'], ['--cu:#d0803f', '--cu:#40a0ff']],
  },
  asg: {
    assets: 'assets_leg_asg', glb: 'asg.glb', entry: 'src/asg.gen.js', part: 'src/asg.part.js', dist: 'asg.html', out: 'ASG.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>A.S.G — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>A.S.G</h1><p>MYTHIC ADAPTIVE SUPER GUN · GOLD BULLPUP · GLOW-CELL HANDGUARD · CLEAR SHELL DRUM</p>'],
      ['LOADING SIDEARM.09', 'LOADING A.S.G'], ['>17+1<', '>40/40<'], ['--cu:#d0803f', '--cu:#ffa030']],
  },
  bct: {
    assets: 'assets_leg_bct', glb: 'bct.glb', entry: 'src/bct.gen.js', part: 'src/bct.part.js', dist: 'bct.html', out: 'BEARCAT.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Bearcat — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>BEARCAT</h1><p>MYTHIC RAT-KING PISTOL · CARVED BONE SLIDE · SKULL CAP · RED CORD GRIP</p>'],
      ['LOADING SIDEARM.09', 'LOADING BEARCAT'], ['>17+1<', '>9/9<'], ['--cu:#d0803f', '--cu:#38ff30']],
  },
  bdx: {
    assets: 'assets_leg_bdx', glb: 'bdx.glb', entry: 'src/bdx.gen.js', part: 'src/bdx.part.js', dist: 'bdx.html', out: 'BLACKDEATH.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Black Death — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>BLACK DEATH</h1><p>MYTHIC REAPER SHOULDER LAUNCHER · SKULL RELIEF · TATTERED WRAP</p>'],
      ['LOADING SIDEARM.09', 'LOADING BLACK DEATH'], ['>17+1<', '>1/1<'], ['--cu:#d0803f', '--cu:#9a3cff']],
  },
  cpk: {
    assets: 'assets_leg_cpk', glb: 'cpk.glb', entry: 'src/cpk.gen.js', part: 'src/cpk.part.js', dist: 'cpk.html', out: 'COMPACTKILLER.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Compact Killer — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>COMPACT KILLER</h1><p>MYTHIC ASTRAL PISTOL · STAR-CRYSTAL CHAMBER · GOLD ASTROLABE ENGRAVING</p>'],
      ['LOADING SIDEARM.09', 'LOADING COMPACT KILLER'], ['>17+1<', '>12/12<'], ['--cu:#d0803f', '--cu:#8a40ff']],
  },
  dmf: {
    assets: 'assets_leg_dmf', glb: 'dmf.glb', entry: 'src/dmf.gen.js', part: 'src/dmf.part.js', dist: 'dmf.html', out: 'DAMNFINE.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Damn Fine — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>DAMN FINE</h1><p>MYTHIC THUNDER BULLPUP · GOLD ENGRAVED RECEIVER · LIGHTNING EMITTER</p>'],
      ['LOADING SIDEARM.09', 'LOADING DAMN FINE'], ['>17+1<', '>30/30<'], ['--cu:#d0803f', '--cu:#30f0ff']],
  },
  ddg: {
    assets: 'assets_leg_ddg', glb: 'ddg.glb', entry: 'src/ddg.gen.js', part: 'src/ddg.part.js', dist: 'ddg.html', out: 'DARKDRAGOON.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Dark Dragoon — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>DARK DRAGOON</h1><p>MYTHIC VOID-DRAGON SNIPER · DRAGON-HEAD MUZZLE · SCALED OPTIC</p>'],
      ['LOADING SIDEARM.09', 'LOADING DARK DRAGOON'], ['>17+1<', '>5/5<'], ['--cu:#d0803f', '--cu:#9a66ff']],
  },
  dch: {
    assets: 'assets_leg_dch', glb: 'dch.glb', entry: 'src/dch.gen.js', part: 'src/dch.part.js', dist: 'dch.html', out: 'DEADCROWHUNTER.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Dead Crow Hunter — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>DEAD CROW HUNTER</h1><p>MYTHIC THUNDERBIRD BULLPUP · GOLD WING · RUNE SHROUD</p>'],
      ['LOADING SIDEARM.09', 'LOADING DEAD CROW HUNTER'], ['>17+1<', '>30/30<'], ['--cu:#d0803f', '--cu:#8a50ff']],
  },
  djd: {
    assets: 'assets_leg_djd', glb: 'djd.glb', entry: 'src/djd.gen.js', part: 'src/djd.part.js', dist: 'djd.html', out: 'DRAGONICJADE.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Dragonic Jade — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>DRAGONIC JADE</h1><p>MYTHIC JADE PUMP SHOTGUN · ENGRAVED RED RECEIVER · PORTED SHIELDS</p>'],
      ['LOADING SIDEARM.09', 'LOADING DRAGONIC JADE'], ['>17+1<', '>7/7<'], ['--cu:#d0803f', '--cu:#30ff60']],
  },
  dyb: {
    assets: 'assets_leg_dyb', glb: 'dyb.glb', entry: 'src/dyb.gen.js', part: 'src/dyb.part.js', dist: 'dyb.html', out: 'DYNABEAM.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Dynabeam — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>DYNABEAM</h1><p>MYTHIC TWIN-PRONG ARC RIFLE · PLASMA TUBES · ENGRAVED BRONZE</p>'],
      ['LOADING SIDEARM.09', 'LOADING DYNABEAM'], ['>17+1<', '>32/32<'], ['--cu:#d0803f', '--cu:#40d8ff']],
  },
  xrr: {
    assets: 'assets_leg_xrr', glb: 'xrr.glb', entry: 'src/xrr.gen.js', part: 'src/xrr.part.js', dist: 'xrr.html', out: 'EXTREMERADROCKET.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>EXTREME RADROCKET — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>EXTREME RADROCKET</h1><p>MYTHIC GRAFFITI ROCKET LAUNCHER · BOOM BADGE · RAINBOW HEX GLOW</p>'],
      ['LOADING SIDEARM.09', 'LOADING EXTREME RADROCKET'], ['>17+1<', '>1/1<'], ['--cu:#d0803f', '--cu:#60ff30']],
  },
  eac: {
    assets: 'assets_leg_eac', glb: 'eac.glb', entry: 'src/eac.gen.js', part: 'src/eac.part.js', dist: 'eac.html', out: 'ELECTRICACCELERATOR.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Electric Accelerator — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>ELECTRIC ACCELERATOR</h1><p>MYTHIC ENGRAVED ARC SMG · RUNE BRAKE · GLASS ENERGY TUBES</p>'],
      ['LOADING SIDEARM.09', 'LOADING ELECTRIC ACCELERATOR'], ['>17+1<', '>36/36<'], ['--cu:#d0803f', '--cu:#40d0ff']],
  },
  elk: {
    assets: 'assets_leg_elk', glb: 'elk.glb', entry: 'src/elk.gen.js', part: 'src/elk.part.js', dist: 'elk.html', out: 'ENIGMATICLUCK.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Enigmatic Luck — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>ENIGMATIC LUCK</h1><p>MYTHIC VOID-COIL SMG · GOLD FILIGREE · VOID CHAMBER</p>'],
      ['LOADING SIDEARM.09', 'LOADING ENIGMATIC LUCK'], ['>17+1<', '>40/40<'], ['--cu:#d0803f', '--cu:#9a30ff']],
  },
  fex: {
    assets: 'assets_leg_fex', glb: 'fex.glb', entry: 'src/fex.gen.js', part: 'src/fex.part.js', dist: 'fex.html', out: 'FINEDEXPLOSIVES.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Fined Explosives — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>FINED EXPLOSIVES</h1><p>MYTHIC CELTIC REVOLVER GRENADE LAUNCHER · TARTAN DRUM · THISTLE ENGRAVING</p>'],
      ['LOADING SIDEARM.09', 'LOADING FINED EXPLOSIVES'], ['>17+1<', '>6/6<'], ['--cu:#d0803f', '--cu:#30ff70']],
  },
  fwk: {
    assets: 'assets_leg_fwk', glb: 'fwk.glb', entry: 'src/fwk.gen.js', part: 'src/fwk.part.js', dist: 'fwk.html', out: 'FIREWORKS.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Fireworks — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>FIREWORKS</h1><p>MYTHIC CELESTIAL FIREWORK LAUNCHER · CONSTELLATION ENGRAVING · LIT GLYPHS</p>'],
      ['LOADING SIDEARM.09', 'LOADING FIREWORKS'], ['>17+1<', '>4/4<'], ['--cu:#d0803f', '--cu:#ffa020']],
  },
  fac: {
    assets: 'assets_leg_fac', glb: 'fac.glb', entry: 'src/fac.gen.js', part: 'src/fac.part.js', dist: 'fac.html', out: 'FLAMINGACCELERATOR.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Flaming Accelerator — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>FLAMING ACCELERATOR</h1><p>MYTHIC ENGRAVED FIRE SMG · RUNE BRAKE · BURNING GLASS TUBES</p>'],
      ['LOADING SIDEARM.09', 'LOADING FLAMING ACCELERATOR'], ['>17+1<', '>36/36<'], ['--cu:#d0803f', '--cu:#ff8a20']],
  },
  gry: {
    assets: 'assets_leg_gry', glb: 'gry.glb', entry: 'src/gry.gen.js', part: 'src/gry.part.js', dist: 'gry.html', out: 'GODRAY.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>God Ray — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>GOD RAY</h1><p>MYTHIC CELESTIAL LIGHTNING RAY RIFLE · GLASS STORM CHAMBERS · HOLO PLATE</p>'],
      ['LOADING SIDEARM.09', 'LOADING GOD RAY'], ['>17+1<', '>32/32<'], ['--cu:#d0803f', '--cu:#40e8ff']],
  },
  gsx: {
    assets: 'assets_leg_gsx', glb: 'gsx.glb', entry: 'src/gsx.gen.js', part: 'src/gsx.part.js', dist: 'gsx.html', out: 'GODSLAYERGX.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Godslayer GX — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>GODSLAYER GX</h1><p>MYTHIC CELESTIAL ARC SNIPER · GLYPH SCOPE OS · ARC CABLES</p>'],
      ['LOADING SIDEARM.09', 'LOADING GODSLAYER GX'], ['>17+1<', '>5/5<'], ['--cu:#d0803f', '--cu:#5ef0ff']],
  },
  hlj: {
    assets: 'assets_leg_hlj', glb: 'hlj.glb', entry: 'src/hlj.gen.js', part: 'src/hlj.part.js', dist: 'hlj.html', out: 'HALLELUJAH.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Hallelujah — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>HALLELUJAH</h1><p>MYTHIC ENGRAVED HOLY-FIRE REVOLVER · EIGHT-WINDOW CYLINDER · BONE GRIP</p>'],
      ['LOADING SIDEARM.09', 'LOADING HALLELUJAH'], ['>17+1<', '>6/6<'], ['--cu:#d0803f', '--cu:#ff9a20']],
  },
  jjr: {
    assets: 'assets_leg_jjr', glb: 'jjr.glb', entry: 'src/jjr.gen.js', part: 'src/jjr.part.js', dist: 'jjr.html', out: 'JUMPINGJACKRABBIT.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Jumping Jackrabbit — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>JUMPING JACKRABBIT</h1><p>MYTHIC SPRINGLOADED BULLPUP · RABBIT-EAR SIGHT · ENGRAVED HARE PANEL</p>'],
      ['LOADING SIDEARM.09', 'LOADING JUMPING JACKRABBIT'], ['>17+1<', '>30/30<'], ['--cu:#d0803f', '--cu:#c080ff']],
  },
  kgk: {
    assets: 'assets_leg_kgk', glb: 'kgk.glb', entry: 'src/kgk.gen.js', part: 'src/kgk.part.js', dist: 'kgk.html', out: 'KINGKILLER.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Kingkiller — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>KINGKILLER</h1><p>MYTHIC SUPPRESSED ARCANE SNIPER · HOLO RING SCOPE · GREEN CIRCUIT GLOW</p>'],
      ['LOADING SIDEARM.09', 'LOADING KINGKILLER'], ['>17+1<', '>5/5<'], ['--cu:#d0803f', '--cu:#30ff70']],
  },
  ltl: {
    assets: 'assets_leg_ltl', glb: 'ltl.glb', entry: 'src/ltl.gen.js', part: 'src/ltl.part.js', dist: 'ltl.html', out: 'LETTHEREBELIGHT.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Let There Be Light — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>LET THERE BE LIGHT</h1><p>MYTHIC RADIANT PUMP SHOTGUN · FLAME VENTS · GOLD CHAMBER CORE</p>'],
      ['LOADING SIDEARM.09', 'LOADING LET THERE BE LIGHT'], ['>17+1<', '>6/6<'], ['--cu:#d0803f', '--cu:#ffb030']],
  },
  lnh: {
    assets: 'assets_leg_lnh', glb: 'lnh.glb', entry: 'src/lnh.gen.js', part: 'src/lnh.part.js', dist: 'lnh.html', out: 'LIONHUNTER.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Lionhunter — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>LIONHUNTER</h1><p>MYTHIC ENGRAVED MARKSMAN RIFLE · GOLD VINE SUPPRESSOR · LION MEDALLION</p>'],
      ['LOADING SIDEARM.09', 'LOADING LIONHUNTER'], ['>17+1<', '>20/20<'], ['--cu:#d0803f', '--cu:#d8b050']],
  },
  lsw: {
    assets: 'assets_leg_lsw', glb: 'lsw.glb', entry: 'src/lsw.gen.js', part: 'src/lsw.part.js', dist: 'lsw.html', out: 'LITESHOW.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Liteshow — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>LITESHOW</h1><p>MYTHIC GILDED CRYSTAL SMG · ENGRAVED GOLD BODY · GLOWING GLYPHS</p>'],
      ['LOADING SIDEARM.09', 'LOADING LITESHOW'], ['>17+1<', '>40/40<'], ['--cu:#d0803f', '--cu:#e0c060']],
  },
  mgc: {
    assets: 'assets_leg_mgc', glb: 'mgc.glb', entry: 'src/mgc.gen.js', part: 'src/mgc.part.js', dist: 'mgc.html', out: 'MAGMA_CANNON.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Magma Cannon — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>MAGMA CANNON</h1><p>MYTHIC VOLCANIC PUMP SHOTGUN · ROCK-CLAD BODY · FLAME WINDOWS</p>'],
      ['LOADING SIDEARM.09', 'LOADING MAGMA CANNON'], ['>17+1<', '>5/5<'], ['--cu:#d0803f', '--cu:#ff6a20']],
  },
  mdw: {
    assets: 'assets_leg_mdw', glb: 'mdw.glb', entry: 'src/mdw.gen.js', part: 'src/mdw.part.js', dist: 'mdw.html', out: 'MEDAL_OF_WAR.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Medal Of War — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>MEDAL OF WAR</h1><p>MYTHIC CAMO BULLPUP CARBINE · SERPENT ENGRAVING · BATTERY LIGHT</p>'],
      ['LOADING SIDEARM.09', 'LOADING MEDAL OF WAR'], ['>17+1<', '>30/30<'], ['--cu:#d0803f', '--cu:#8ac060']],
  },
  mgd: {
    assets: 'assets_leg_mgd', glb: 'mgd.glb', entry: 'src/mgd.gen.js', part: 'src/mgd.part.js', dist: 'mgd.html', out: 'MEGA_DEATH.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Mega Death — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>MEGA DEATH</h1><p>MYTHIC VOID-STREAM BULLPUP · GLASS VOID CAPSULE · CAGED CORE</p>'],
      ['LOADING SIDEARM.09', 'LOADING MEGA DEATH'], ['>17+1<', '>24/24<'], ['--cu:#d0803f', '--cu:#b060ff']],
  },
  msd: {
    assets: 'assets_leg_msd', glb: 'msd.glb', entry: 'src/msd.gen.js', part: 'src/msd.part.js', dist: 'msd.html', out: 'MONSTEROUS_DESTROYER.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Monsterous Destroyer — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>MONSTEROUS DESTROYER</h1><p>MYTHIC DRAGON-SCALE SHOULDER LAUNCHER · GOLD HORNS · TOOTHED NOZZLE</p>'],
      ['LOADING SIDEARM.09', 'LOADING MONSTEROUS DESTROYER'], ['>17+1<', '>1/1<'], ['--cu:#d0803f', '--cu:#30e8ff']],
  },
  plt: {
    assets: 'assets_leg_plt', glb: 'plt.glb', entry: 'src/plt.gen.js', part: 'src/plt.part.js', dist: 'plt.html', out: 'PLUNDERERS_TREASURE.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Plunderer\'s Treasure — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>PLUNDERER\'S TREASURE</h1><p>MYTHIC ENGRAVED GOLD SMG · SHIP\'S WHEEL · STARFIELD STOCK</p>'],
      ['LOADING SIDEARM.09', 'LOADING PLUNDERER\'S TREASURE'], ['>17+1<', '>32/32<'], ['--cu:#d0803f', '--cu:#ffa040']],
  },
  pbl: {
    assets: 'assets_leg_pbl', glb: 'pbl.glb', entry: 'src/pbl.gen.js', part: 'src/pbl.part.js', dist: 'pbl.html', out: 'PORTABLE_BLACK_LAUNCHER.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Portable Black Launcher — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>PORTABLE BLACK LAUNCHER</h1><p>MYTHIC VOID-ORB SHOULDER LAUNCHER · HONEYCOMB CELLS · BRONZE CAGE</p>'],
      ['LOADING SIDEARM.09', 'LOADING PORTABLE BLACK LAUNCHER'], ['>17+1<', '>1/1<'], ['--cu:#d0803f', '--cu:#a040ff']],
  },
  rmp: {
    assets: 'assets_leg_rmp', glb: 'rmp.glb', entry: 'src/rmp.gen.js', part: 'src/rmp.part.js', dist: 'rmp.html', out: 'RAMPARTER.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Ramparter — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>RAMPARTER</h1><p>MYTHIC ENGRAVED GOLD SNIPER · GLOWING COILS · HEX CARBON STOCK</p>'],
      ['LOADING SIDEARM.09', 'LOADING RAMPARTER'], ['>17+1<', '>5/5<'], ['--cu:#d0803f', '--cu:#ff5a18']],
  },
  rhg: {
    assets: 'assets_leg_rhg', glb: 'rhg.glb', entry: 'src/rhg.gen.js', part: 'src/rhg.part.js', dist: 'rhg.html', out: 'RED_HOT_GUN.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Red Hot Gun — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>RED HOT GUN</h1><p>MYTHIC CRIMSON RIFLE · SUN CORE · GOLD FILIGREE</p>'],
      ['LOADING SIDEARM.09', 'LOADING RED HOT GUN'], ['>17+1<', '>30/30<'], ['--cu:#d0803f', '--cu:#ff6010']],
  },
  smr: {
    assets: 'assets_leg_smr', glb: 'smr.glb', entry: 'src/smr.gen.js', part: 'src/smr.part.js', dist: 'smr.html', out: 'SAINT_MARCHING.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Saint Marching — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>SAINT MARCHING</h1><p>MYTHIC RUNE-FORGED CROSSBOW HAND CANNON · AMBER ORB · GEAR CYLINDER</p>'],
      ['LOADING SIDEARM.09', 'LOADING SAINT MARCHING'], ['>17+1<', '>6/6<'], ['--cu:#d0803f', '--cu:#ffa030']],
  },
  sep: {
    assets: 'assets_leg_sep', glb: 'sep.glb', entry: 'src/sep.gen.js', part: 'src/sep.part.js', dist: 'sep.html', out: 'SIMONS_EARTH_PIERCING_LAUNCHER.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Simon\'s Earth Piercing Launcher — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>SIMON\'S EARTH PIERCING LAUNCHER</h1><p>MYTHIC DRILL-ROCKET DRUM LAUNCHER · CRYSTAL DRILLS · TERRA BRONZE</p>'],
      ['LOADING SIDEARM.09', 'LOADING SIMON\'S EARTH PIERCING LAUNCHER'], ['>17+1<', '>6/6<'], ['--cu:#d0803f', '--cu:#ff7a18']],
  },
  smw: {
    assets: 'assets_leg_smw', glb: 'smw.glb', entry: 'src/smw.gen.js', part: 'src/smw.part.js', dist: 'smw.html', out: 'SOMETHING_WONDERFUL.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Something Wonderful — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>SOMETHING WONDERFUL</h1><p>MYTHIC SUPPRESSED CONTRACT PISTOL · HONEYCOMB CAN · BLADE FORE-GRIP</p>'],
      ['LOADING SIDEARM.09', 'LOADING SOMETHING WONDERFUL'], ['>17+1<', '>14/14<'], ['--cu:#d0803f', '--cu:#8a5aff']],
  },
  sdr: {
    assets: 'assets_leg_sdr', glb: 'sdr.glb', entry: 'src/sdr.gen.js', part: 'src/sdr.part.js', dist: 'sdr.html', out: 'SOULDRAINER.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Souldrainer — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>SOULDRAINER</h1><p>MYTHIC SOUL-FIRE REVOLVER · BRASS CYLINDER · LIGHTNING SADDLE PLATE</p>'],
      ['LOADING SIDEARM.09', 'LOADING SOULDRAINER'], ['>17+1<', '>6/6<'], ['--cu:#d0803f', '--cu:#20d088']],
  },
  spd: {
    assets: 'assets_leg_spd', glb: 'spd.glb', entry: 'src/spd.gen.js', part: 'src/spd.part.js', dist: 'spd.html', out: 'SPEEDSTER.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Speedster — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>SPEEDSTER</h1><p>MYTHIC LIGHTNING MACHINE PISTOL · CAGED COIL SUPPRESSOR · LION CREST</p>'],
      ['LOADING SIDEARM.09', 'LOADING SPEEDSTER'], ['>17+1<', '>36/36<'], ['--cu:#d0803f', '--cu:#20d0e8']],
  },
  sgn: {
    assets: 'assets_leg_sgn', glb: 'sgn.glb', entry: 'src/sgn.gen.js', part: 'src/sgn.part.js', dist: 'sgn.html', out: 'SUNGUN.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Sungun — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>SUNGUN</h1><p>MYTHIC CAGED-SUN HAND CANNON · PLASMA BEAM · TWIN BLADES</p>'],
      ['LOADING SIDEARM.09', 'LOADING SUNGUN'], ['>17+1<', '>8/8<'], ['--cu:#d0803f', '--cu:#ff9a28']],
  },
  obr: {
    assets: 'assets_leg_obr', glb: 'obr.glb', entry: 'src/obr.gen.js', part: 'src/obr.part.js', dist: 'obr.html', out: 'ONEBARREL.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>One Barrel — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>ONE <b>BARREL</b></h1><p>MYTHIC SINGLE-SHOT BREECH REVOLVER · CRIMSON ALLOY · VAPOUR CHAMBER</p>'],
      ['LOADING SIDEARM.09', 'LOADING ONE BARREL'], ['>17+1<', '>1/1<'], ['--cu:#d0803f', '--cu:#ff8a2a']],
  },
  tmu: {
    assets: 'assets_leg_tmu', glb: 'tmu.glb', entry: 'src/tmu.gen.js', part: 'src/tmu.part.js', dist: 'tmu.html', out: 'TIMESUP.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Times Up — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>TIMES <b>UP</b></h1><p>MYTHIC CHRONO SIDEARM · VEX CHRONOMETRIC DIVISION · 20:05:11</p>'],
      ['LOADING SIDEARM.09', 'LOADING TIMES UP'], ['>17+1<', '>12/12<'], ['--cu:#d0803f', '--cu:#36f0ff']],
  },
  nhk: {
    assets: 'assets_leg_nhk', glb: 'nhk.glb', entry: 'src/nhk.gen.js', part: 'src/nhk.part.js', dist: 'nhk.html', out: 'NIGHTHAWK.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Nighthawk — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>NIGHT<b>HAWK</b></h1><p>MYTHIC SCOPED .50 REVOLVER · TWIN-TUBE SHROUD · CARBON &amp; BRASS</p>'],
      ['LOADING SIDEARM.09', 'LOADING NIGHTHAWK'], ['>17+1<', '>6/6<'], ['--cu:#d0803f', '--cu:#38e0ff']],
  },
  slj: {
    assets: 'assets_slj', glb: 'slj.glb', entry: 'src/slj.gen.js', part: 'src/slj.part.js', dist: 'slj.html', out: 'SLEEPINGJOE.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Sleeping Joe — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>SLEEPING <b>JOE</b></h1><p>MYTHIC VOID SNIPER · GOLD FILIGREE &amp; WALNUT · 5-ROUND BOLT ACTION</p>'],
      ['LOADING SIDEARM.09', 'LOADING SLEEPING JOE'], ['>17+1<', '>5+1<'], ['--cu:#d0803f', '--cu:#9a86ff']],
  },
  charge: {
    assets: 'assets_cr', glb: 'charge.glb', entry: 'src/charge.gen.js', part: 'src/charge.part.js', dist: 'charge.html', out: 'ANTIMATTER.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Portable Anti-Matter — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>PORTABLE <b>ANTI-MATTER</b></h1><p>1974 CHARGE RIFLE · 8-COIL EMITTER</p>'],
      ['LOADING SIDEARM.09', 'LOADING ANTI-MATTER'], ['>17+1<', '>100%<']],
  },
  tenna: {
    assets: 'assets_ch', tenna: true, entry: 'src/tenna.gen.js', part: 'src/tenna.part.js', dist: 'tenna.html', out: 'TENNA.html',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>Tenna — Player Models</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>TEN<b>NA</b></h1><p>PLAYER MODELS · MALE / FEMALE · 1974 ARMORY</p>'],
      ['LOADING SIDEARM.09', 'LOADING TENNA'], ['>17+1<', '>MALE<']],
  },
}[which];
const assets = join(here, CFG.assets);

if (CFG.part) {   // shared engine sections of main.js + shotgun-specific code
  const main = readFileSync(join(here, 'src/main.js'), 'utf8');
  const mark = (n) => { const i = main.indexOf('// ---------------------------------------------------------------- ' + n); if (i < 0) throw new Error('marker ' + n); return i; };
  const [a, b] = readFileSync(join(here, CFG.part), 'utf8').split('//@@SPLIT');
  writeFileSync(join(here, CFG.entry), main.slice(0, mark('state')) + a + main.slice(mark('tween engine'), mark('effects')) + b);
}

// PNG -> WebP (needs Pillow)
execFileSync('python', ['-c', `
import sys, os
from PIL import Image
d = sys.argv[1]
for f in os.listdir(d):
    if f.endswith('.png'):
        q = 93 if 'normal' in f else 88
        Image.open(os.path.join(d, f)).convert('RGB').save(os.path.join(d, f[:-4] + '.webp'), quality=q, method=6)
`, assets], { stdio: 'inherit' });

const out = await build({ entryPoints: [join(here, CFG.entry)], bundle: true, minify: true, format: 'esm', write: false, target: 'es2020' });
const js = out.outputFiles[0].text.replace(/<\/script/g, '<\\/script');
const b64 = (f) => readFileSync(join(assets, f)).toString('base64');
const glbUri = (f) => 'data:model/gltf-binary;base64,' + b64(f), webpUri = (f) => 'data:image/webp;base64,' + b64(f);
let A;
if (CFG.tenna) {             // both characters + all six weapons with reduced textures
  A = { tennaM: glbUri('tennaM.glb'), tennaF: glbUri('tennaF.glb') };
  for (const gun of ['pistol', 'revolver', 'shotgun', 'rifle', 'sniper', 'charge']) {
    A[gun + '_glb'] = glbUri(gun + '.glb');
    for (const g of ['upper', 'lower', 'attach']) for (const k of ['color', 'normal', 'orm']) A[`${gun}_${g}_${k}`] = webpUri(`${gun}_${g}_${k}.webp`);
  }
  for (const g of ['upper', 'lower', 'attach']) for (const k of ['color', 'normal', 'orm']) A[`${g}_${k}`] = A[`pistol_${g}_${k}`];
} else {
  A = { glb: glbUri(CFG.glb) };
  for (const g of ['upper', 'lower', 'attach']) for (const k of ['color', 'normal', 'orm']) A[`${g}_${k}`] = webpUri(`${g}_${k}.webp`);
}
let html = readFileSync(join(here, 'src/template.html'), 'utf8');
for (const [x, y] of CFG.html) { if (!html.includes(x)) throw new Error('template text missing: ' + x); html = html.replace(x, y); }
html = html.replace('/*ASSETS*/', () => 'window.ASSETS=' + JSON.stringify(A)).replace('/*BUNDLE*/', () => js);
const dist = join(here, 'dist'); if (!existsSync(dist)) mkdirSync(dist);
writeFileSync(join(dist, CFG.dist), html);
writeFileSync(join(here, '..', CFG.out), html);
console.log('built', CFG.out, (html.length / 1e6).toFixed(1) + ' MB');
