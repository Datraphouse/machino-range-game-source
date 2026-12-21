# Derives game GUNS entries for the Rare guns from meta/<id>.json (world bboxes, metres, muzzle at x=0) + each build's GROUPS.
# python -I rare_entries.py  -> prints problems, writes rare_entries.js (one line per gun)
import json, re, ast, os
H = os.path.dirname(os.path.abspath(__file__))
INFO = {  # id: (label, base, class, auto/rate, mag, flash, extra) - same tuple layout as rare_entries
 'slj': ('SLEEPING JOE — Mythic void sniper rifle', 'rifle', 'sniper', 0, 1.3, 5, 2.6),
 'kgc': ('KING CANNON — Mythic lion-head hand cannon', 'pistol', 'hcannon', 0, 0.45, 7, 1.6),
 'hhr': ('HEADHUNTER — Mythic engraved bolt rifle', 'rifle', 'marksman', 0, 0.9, 5, 1.6),
 'ems': ('ELECTROSTATIC — Mythic arc railgun', 'rifle', 'marksman', 0, 0.35, 8, 2.2),
 'dlt': ('DELTA — Mythic bullpup burst rifle', 'rifle', 'ar', 1, 0.075, 36, 1.8),
 'bhn': ('BLACK HUNTER — Mythic void rifle', 'rifle', 'ar', 1, 0.1, 28, 2.0),
 'bjx': ('BURNING JUSTICE — Mythic crystal-core assault rifle', 'rifle', 'ar', 1, 0.09, 30, 2.2),
 'bnm': ('BOOMNIMYTE — Mythic star-map rocket launcher', 'rifle', 'launcher', 0, 0.9, 3, 3.0),
 'lsk': ('LIL SHOCKA JR — Mythic arc target sidearm', 'pistol', 'hcannon', 0, 0.3, 10, 1.6),
 'fsk': ('FLYING SKIES — Mythic eagle rocket launcher', 'rifle', 'launcher', 0, 1.0, 1, 2.6),
 'ppc': ('POPCORN POPPER — Mythic glass-drum grenade launcher', 'rifle', 'launcher', 0, 0.55, 6, 2.8),
 'pbx': ('PROTOTYPE BLASTER — Mythic twin-rail trace rifle', 'rifle', 'ar', 1, 0.075, 80, 2.4),
 'twl': ('THE WALL — Mythic patrol slug shotgun', 'rifle', 'pump', 0, 0.85, 5, 2.8),
 'old': ('THE OLDEN DAYS — Mythic glow-cell battle rifle', 'rifle', 'marksman', 0, 0.32, 10, 2.6),
 'rgl': ('RO9UEL1KE — Mythic retro double-barrel shotgun', 'shotgun', 'pump', 0, 0.35, 2, 2.0),
 'fbe': ('FLAMEBURST ENGINE — Mythic engine-driven rocket launcher', 'rifle', 'launcher', 0, 1.1, 1, 3.2),
 'aac': ('ALL-AMERICAN COMPENSATOR — Mythic liberty pump shotgun', 'rifle', 'pump', 0, 0.8, 7, 2.8),
 'asg': ('A.S.G — Mythic adaptive gold bullpup', 'rifle', 'ar', 1, 0.085, 40, 2.3),
 'bct': ('BEARCAT — Mythic rat-king pistol', 'pistol', 'hcannon', 0, 0.28, 9, 1.6),
 'bdx': ('BLACK DEATH — Mythic reaper shoulder launcher', 'rifle', 'launcher', 0, 1.2, 1, 3.4),
 'cpk': ('COMPACT KILLER — Mythic astral star-crystal pistol', 'pistol', 'hcannon', 0, 0.26, 12, 1.6),
 'dmf': ('DAMN FINE — Mythic thunder-engraved bullpup', 'rifle', 'ar', 1, 0.09, 30, 2.2),
 'ddg': ('DARK DRAGOON — Mythic void-dragon sniper', 'rifle', 'sniper', 0, 1.3, 5, 3.0),
 'dch': ('DEAD CROW HUNTER — Mythic thunderbird bullpup', 'rifle', 'ar', 1, 0.09, 30, 2.3),
 'djd': ('DRAGONIC JADE — Mythic jade pump shotgun', 'rifle', 'pump', 0, 0.85, 7, 2.8),
 'dyb': ('DYNABEAM — Mythic twin-prong arc rifle', 'rifle', 'ar', 1, 0.11, 32, 2.4),
 'xrr': ('EXTREME RADROCKET — Mythic graffiti rocket launcher', 'rifle', 'launcher', 0, 1.1, 1, 3.2),
 'eac': ('ELECTRIC ACCELERATOR — Mythic engraved arc SMG', 'rifle', 'smg', 1, 0.07, 36, 2.0),
 'elk': ('ENIGMATIC LUCK — Mythic void-coil SMG', 'rifle', 'smg', 1, 0.065, 40, 1.9),
 'fex': ('FINED EXPLOSIVES — Mythic Celtic revolver grenade launcher', 'rifle', 'launcher', 0, 0.55, 6, 3.6),
 'fwk': ('FIREWORKS — Mythic solar firework-bomb pump shotgun', 'rifle', 'pump', 0, 0.85, 6, 2.8),
 'fac': ('FLAMING ACCELERATOR — Mythic engraved fire SMG', 'rifle', 'smg', 1, 0.07, 36, 2.0),
 'gry': ('GOD RAY — Mythic celestial lightning ray rifle', 'rifle', 'smg', 1, 0.1, 32, 2.3),
 'gsx': ('GODSLAYER GX — Mythic celestial arc sniper', 'rifle', 'sniper', 0, 1.3, 5, 2.8),
 'hlj': ('HALLELUJAH — Mythic engraved holy-fire revolver', 'pistol', 'hcannon', 0, 0.45, 6, 2.2),
 'jjr': ('JUMPING JACKRABBIT — Mythic springloaded bullpup', 'rifle', 'ar', 1, 0.085, 30, 2.1),
 'kgk': ('KINGKILLER — Mythic suppressed arcane sniper', 'rifle', 'sniper', 0, 1.25, 5, 2.7),
 'ltl': ('LET THERE BE LIGHT — Mythic radiant flame pump shotgun', 'shotgun', 'pump', 0, 0.8, 6, 2.4),
 'lnh': ('LIONHUNTER — Mythic engraved marksman rifle', 'rifle', 'marksman', 0, 0.32, 20, 2.4),
 'lsw': ('LITESHOW — Mythic gilded crystal SMG', 'rifle', 'ar', 1, 0.07, 40, 1.9),
 'mgc': ('MAGMA CANNON — Mythic volcanic pump shotgun', 'shotgun', 'pump', 0, 0.85, 5, 2.6),
 'mdw': ('MEDAL OF WAR — Mythic camo bullpup carbine', 'rifle', 'ar', 1, 0.09, 30, 2.2),
 'mgd': ('MEGA DEATH — Mythic void-stream bullpup projector', 'rifle', 'ar', 1, 0.11, 24, 2.6),
 'msd': ('MONSTEROUS DESTROYER — Mythic dragon-scale shoulder launcher', 'rifle', 'launcher', 0, 1.25, 1, 3.6),
 'plt': ("PLUNDERER'S TREASURE — Mythic engraved gold pirate SMG", 'rifle', 'smg', 1, 0.075, 32, 1.9),
 'pbl': ('PORTABLE BLACK LAUNCHER — Mythic void-orb shoulder launcher', 'rifle', 'launcher', 0, 1.3, 1, 3.6),
 'rmp': ('RAMPARTER — Mythic engraved gold coil sniper', 'rifle', 'sniper', 0, 1.3, 5, 3.0),
 'rhg': ('RED HOT GUN — Mythic crimson sun-core rifle', 'rifle', 'ar', 1, 0.085, 30, 2.2),
 'smr': ('SAINT MARCHING — Mythic rune-forged crossbow hand cannon', 'pistol', 'hcannon', 0, 0.5, 6, 2.4),
 'sep': ("SIMON'S EARTH PIERCING LAUNCHER — Mythic drill-rocket drum launcher", 'rifle', 'launcher', 0, 0.9, 6, 3.4),
 'smw': ('SOMETHING WONDERFUL — Mythic suppressed contract pistol', 'pistol', 'sidearm', 0, 0.16, 14, 1.7),
 'sdr': ('SOULDRAINER — Mythic soul-fire revolver', 'pistol', 'hcannon', 0, 0.45, 6, 2.4),
 'spd': ('SPEEDSTER — Mythic lightning machine pistol', 'rifle', 'smg', 1, 0.066, 36, 2.1),
 'sgn': ('SUNGUN — Mythic caged-sun hand cannon', 'pistol', 'hcannon', 0, 0.42, 8, 2.3),
 'obr': ('ONE BARREL — Mythic single-shot breech revolver', 'pistol', 'hcannon', 0, 0.9, 1, 1.4),
 'tmu': ('TIMES UP — Mythic chrono sidearm', 'pistol', 'hcannon', 0, 0.22, 12, 1.5),
 'mbz': ('MOAR BOOLETZ — Mythic drum-fed auto shotgun', 'rifle', 'pump', 1, 0.2, 32, 2.6),
 'vld': ('VILE LEAD — Mythic viper belt-fed LMG', 'rifle', 'lmg', 1, 0.08, 120, 1.8),
 'nhk': ('NIGHTHAWK — Mythic scoped .50 revolver', 'pistol', 'hcannon', 0, 0.55, 6, 1.8),
 'cif': ('COMES IN THE FAMILY — Mythic gothic hand cannon', 'pistol', 'hcannon', 0, 0.5, 6, 1.6),
 'csw': ('CANT STOP WINNING — Mythic slot-machine hand cannon', 'pistol', 'hcannon', 0, 0.5, 6, 1.6),
 'ckm': ('CACKLING KAMALA — Mythic hyena-skull heavy machine gun', 'rifle', 'lmg', 1, 0.075, 100, 1.8),
 'mlw': ('MALWARE — Mythic cyber-virus submachine gun', 'rifle', 'smg', 1, 0.065, 36, 1.4),
 'gbl': ('GUNBLADE — Mythic sidearm / energy longsword hybrid', 'pistol', 'hcannon', 0, 0.3, 12, 1.6),
 'cqc': ('CQC — Mythic hand cannon / pump-shotgun hybrid', 'pistol', 'hcannon', 0, 0.55, 6, 2.0),
 'bmx': ('BLOODY MASSACRE — Mythic bayonet hand cannon', 'pistol', 'hcannon', 0, 0.6, 6, 1.8),
 'bzg': ('BLAZING GATLER — Mythic hot-lead gatling', 'rifle', 'lmg', 1, 0.045, 120, 2.0),
 'srk': ('SHOOTIN RAWKET — Mythic micro-rocket revolver rifle', 'rifle', 'marksman', 0, 0.5, 6, 2.2),
 'bok': ('BEAM OF KELPA-67 — Mythic planetary-core beam rifle', 'rifle', 'pulse', 1, 0.1, 30, 2.4),
 'abc': ('ABSOLUTE COLD — Mythic cryo sniper', 'rifle', 'sniper', 0, 1.3, 5, 2.6),
 'wnf': ('WONDERFOUL — AO4-5 suppressed SMG', 'rifle', 'smg', 1, 0.07, 40, 1.9),
 'vk3': ('VALKYRIE-32 — Valkyr over-under revolver', 'pistol', 'hcannon', 0, 0.55, 6, 2.0),
 'upc': ('UPPER CLASS — Aegis Core drum rifle', 'rifle', 'ar', 1, 0.11, 36, 2.4),
 'ttr': ('TOTALLY TUBULAR ROCKET — First Timer JR-02', 'rifle', 'launcher', 0, 0.8, 1, 2.6),
 'tok': ('THE ONE THAT KNOCKS — Voidhawk Model IV', 'rifle', 'launcher', 0, 0.8, 1, 3.2),
 'tgm': ('TARGETMASTER — Voidfall Mark IX', 'rifle', 'ar', 1, 0.1, 30, 2.2),
 'sam': ('SMALL AND MIGHTY — Voidhawk crystal pistol', 'pistol', 'hcannon', 0, 0.7, 8, 1.8),
 'skm': ('SKYMASTER — Aetherborn launcher', 'rifle', 'launcher', 0, 0.8, 1, 3.0),
 'sho': ('SHINING ONE — Aurora Vanguard-7', 'rifle', 'ar', 1, 10, 30, 1.6),
 'rfd': ("ROOKIE'S FIRST DEFENDER — Crime-Killer HK-44", 'pistol', 'hcannon', 0, 0.5, 12, 1.4),
 'rk3': ('ROCKET III — Celestial Forge launcher', 'rifle', 'launcher', 0, 0.8, 1, 3.0),
 'rew': ('READ EM N WEEP — Aegis-6 energy revolver', 'pistol', 'hcannon', 0, 0.9, 6, 2.2),
 'rat': ('RATGUN — engraved rat-pack pistol', 'pistol', 'hcannon', 0, 1.0, 8, 1.6),
 'rsh': ('RADICAL SHOTTY — JR-01 First Timer', 'shotgun', 'pump', 0, 1.4, 6, 1.8),
 'pru': ('PROPER USE — Vulcan IV launcher', 'rifle', 'launcher', 0, 0.8, 1, 2.8),
 'phm': ('PREMUIM HAMMER — Solaris-67 hand cannon', 'pistol', 'hcannon', 0, 2, 6, 1.6),
 'prd': ('PRECISION DEFINED — Voidstriker marksman', 'rifle', 'marksman', 0, 2.5, 10, 2.2),
 'pdw': ('PORTABLE DEFENSE WEAPON — plasma core pistol', 'pistol', 'hcannon', 0, 4, 14, 1.0),
 'ptb': ('POINT BLANK — Crimson Vanguard pump', 'shotgun', 'pump', 0, 1.4, 6, 1.8),
 'ptl': ('PLATINUM LASER — Voidstrider bullpup laser', 'rifle', 'ar', 1, 9, 30, 1.6),
 'pkp': ('PACKIN PISTUL — winged energy pistol', 'pistol', 'hcannon', 0, 3, 12, 0.9),
 'otb': ('ONE OF THE BEST — void pump shotgun', 'shotgun', 'pump', 0, 1.4, 8, 1.8),
 'nmg': ('NO MANS GUN — gryphon PDW', 'rifle', 'smg', 1, 12, 36, 1.0),
 'nob': ('NIGHT OPS BLASTER RIFLE — JR-03 bullpup blaster', 'rifle', 'ar', 1, 10, 30, 1.4),
 'mmv': ("MARKSMAN'S MOST VALUABLE — crimson DMR", 'rifle', 'marksman', 0, 4, 10, 2.0),
 'mtd': ('MARCHING TO DAETH — chrono SMG', 'rifle', 'smg', 1, 13, 40, 0.9),
 'mgj': ('MAGNETIC JOY — drum pump shotgun', 'shotgun', 'pump', 0, 2, 20, 1.6),
 'mgm': ('MAGIC MISSILE — arcane rail launcher', 'rifle', 'ar', 0, 3, 6, 2.2),
 'lkc': ('LEKTRIC C1T1 — star reactor arc rifle', 'rifle', 'ar', 1, 9, 28, 1.2),
 'lbt': ('LASER BLASTA — pearl coil laser rifle', 'rifle', 'ar', 1, 8, 24, 1.2),
 'kgp': ('KINGSMAN PORTABLE — void over-under cannon', 'pistol', 'hcannon', 0, 0.5, 6, 1.5),
 'jsm': ('JERUSULEM — chameleon skeletal PDW', 'rifle', 'smg', 1, 13, 30, 0.9),
 'jkg': ('JACKKER GUN — navy & gold carbine', 'rifle', 'ar', 1, 10, 30, 1.2),
 'imc': ('IMPROVISED COUNTERMEASURES — cobalt SMG', 'rifle', 'smg', 1, 11, 32, 1.0),
 'hgg': ('HIGH GRADE GRADUATE — bullpup marksman', 'rifle', 'marksman', 0, 2.2, 12, 1.6),
 'gti': ('GIGANTIC IRON — blued long hand cannon', 'pistol', 'hcannon', 0, 0.5, 6, 1.5),
 'gdn': ('GENEROUS DONATOR — violet & gold void hand cannon', 'pistol', 'hcannon', 0, 0.45, 6, 1.4),
 'fou': ('FINEST OF USES — pearl & rose-gold energy rifle', 'rifle', 'ar', 1, 0.09, 30, 1.2),
 'ftl': ('FINE TOOLED — engraved teal & brass SMG', 'rifle', 'smg', 1, 0.07, 32, 1.0),
 'fcb': ('FACE BLASTER — plasma pump shotgun', 'shotgun', 'pump', 0, 1.0, 6, 2.2),
 'dkh': ('DUCK HUNTA — rope-lashed twin-bore hunting rifle', 'rifle', 'sniper', 0, 1.1, 5, 1.6),
 'ddo': ('DIDDLY DOO — violet-coil bullpup plasma rifle', 'rifle', 'ar', 1, 0.095, 30, 1.2),
 'dgm': ('DAD GUM — pearl & bronze plasma hand cannon', 'pistol', 'hcannon', 0, 0.42, 6, 2.2),
 'cnb': ('CANNONBLASTER — violet-gold coil shotgun', 'shotgun', 'pump', 0, 1.2, 6, 2.8),
 'brb': ('BREACHER BLASTER — violet-core engraved pump shotgun', 'shotgun', 'pump', 0, 1.0, 8, 2.6),
 'bdl': ('BOOMDILE — croc-jaw scrap rocket launcher', 'rifle', 'launcher', 0, 1.0, 1, 2.6),
 'bkc': ('BLACK CLANKER — cyan-drum combat shotgun', 'shotgun', 'pump', 0, 1.1, 12, 2.8),
 'bab': ('BIG AZZ BUSTA! — gold-pinstripe rocket launcher', 'rifle', 'launcher', 0, 0.9, 1, 1.0),
 'bcb': ('BEARCAT BLOWER — panther-head grenade launcher', 'rifle', 'launcher', 0, 0.75, 4, 1.0),
 'ana': ('ANACONDREAD — void-coil pump shotgun', 'shotgun', 'pump', 0, 0.85, 6, 0.75),
 'asr': ('A.S.R — auto-aim storm sniper ray', 'rifle', 'sniper', 0, 1.15, 5, 0.85),
 'art': ("ARTHUR'S BLADE — mossy stone relic revolver", 'pistol', 'hcannon', 0, 0.5, 6, 0.5),
 'vov': ('VICTORY OF VICTORIES — LED racing-stripe hand cannon', 'pistol', 'hcannon', 0, 0.5, 12, 0.5),
 'sgf': ('SPECIAL GIFT — floral void rocket sidearm', 'pistol', 'launcher', 0, 0.9, 3, 1.0),
 'snp': ('SN1PR-EXE — coil-pack carbon sniper', 'rifle', 'sniper', 0, 1.15, 5, 0.85),
 'sht': ('SHTGN-EXE — strapped-cell carbon pump shotgun', 'shotgun', 'pump', 0, 0.85, 6, 0.75),
 'stn': ('SATANUS — crimson energy-weave revolver', 'pistol', 'hcannon', 0, 0.5, 6, 0.5),
 'abd': ('ABBADON — void-core sniper', 'rifle', 'sniper', 0, 1.1, 5, 0.8),
 'azz': ('AZAZEL — void heavy grenade launcher', 'rifle', 'launcher', 0, 0.75, 12, 1.0),
 'bel': ('BELIAL — energy-lattice pump shotgun', 'shotgun', 'pump', 0, 0.85, 6, 0.75),
 'bls': ("DA BLASTOO — scrap-built box blaster", 'rifle', 'carbine', 0.12, 0.12, 24, 0.6),
 'hol': ('HAND OF THE LAW — HK-44 peacekeeper revolver', 'pistol', 'hcannon', 0, 0.5, 6, 0.5),
 'ezm': ('EZMG-EXE — copper cell SMG', 'rifle', 'smg', 0.07, 0.07, 45, 0.35),
 'crs': ('CRIME STOPPER — candy-blue bullpup rifle', 'rifle', 'ar', 0.08, 0.08, 30, 0.4),
 'cel': ('CELEBRATION OF WAR — arc trace rifle', 'rifle', 'ar', 0.06, 0.06, 60, 0.35),
 'asm': ('ASMODEUS — pressure-canister sniper', 'rifle', 'sniper', 0, 1.15, 5, 0.85),
 'hpt': ('HAPPY TIMES — LOT-49 fusion rifle', 'rifle', 'fusion', 0, 0.9, 25, 0.6),
 'pain': ('HERE COMES THE PAIN — vented bullpup auto rifle', 'rifle', 'ar', 0.085, 0.085, 36, 0.4),
 'ofb': ('OFFICERS BELOVED — navy tactical pump shotgun', 'shotgun', 'pump', 0, 0.85, 7, 0.75),
 'mxs': ('MAX SECURITY — six-shot riot drum launcher', 'rifle', 'launcher', 0, 0.55, 6, 1.0),
 'lcf': ('LUCIFER — arc-core crimson energy auto rifle', 'rifle', 'ar', 0.08, 0.08, 36, 0.4),
 'r3v': ('R3V0LV3R — HAMMR-EXE copper-core revolver', 'pistol', 'hcannon', 0, 0.5, 6, 0.5),
 'pcm': ('PEACEMAKER — navy SWAT badge assault rifle', 'rifle', 'ar', 0.09, 0.09, 30, 0.45),
 'pkh': ('PACKIN HEAT — navy filigree canister energy pistol', 'pistol', 'carbine', 0, 0.2, 14, 0.45),
 'lhu': ('LIL HUSTLA — candy-blue lowrider pistol', 'pistol', 'carbine', 0, 0.16, 17, 0.4),
 'lbs': ('LIL BESSIE — Old Gatler rope-wrapped heavy MG', 'rifle', 'ar', 0.075, 0.075, 100, 0.55),
 'knm': ('KNIGHTMARE — Thunderhawk turbine rocket launcher', 'rifle', 'launcher', 0, 0.9, 4, 1.0),
 'irbk': ('I-RIFLE BLACK — I-Rifle Pro smart carbine', 'rifle', 'ar', 0.09, 0.09, 30, 0.35),
 'icn': ('I-CANNON — I-Volver Pro translucent smart revolver', 'pistol', 'hcannon', 0, 0.5, 6, 0.5),
}
GCOL = {'sgn': '0xff7a14', 'spd': '0x18d4ec', 'sdr': '0x18e080', 'smw': '0x6a38ff', 'sep': '0xff7a18', 'smr': '0xffa030', 'rhg': '0xff6010', 'rmp': '0xff5a18', 'pbl': '0xa040ff', 'plt': '0xffa040', 'msd': '0x30e8ff', 'mgd': '0xa040ff', 'mdw': '0x30ff60', 'mgc': '0xff5a10', 'lsw': '0x50ffd8', 'lnh': '0x5a50ff', 'ltl': '0xffb030', 'kgk': '0x30ff70', 'jjr': '0xc080ff', 'hlj': '0xff9a20', 'gsx': '0x5ef0ff', 'gry': '0x40e8ff', 'fac': '0xff8a20', 'fwk': '0xffa020', 'fex': '0x30ff70', 'elk': '0x9a30ff', 'eac': '0x40d0ff', 'xrr': '0x60ff30', 'dyb': '0x40d8ff', 'djd': '0x30ff60', 'dch': '0x8a50ff', 'ddg': '0x9a66ff', 'dmf': '0x30f0ff', 'cpk': '0x8a40ff', 'bdx': '0x9a3cff', 'bct': '0x38ff30', 'asg': '0xffa030', 'aac': '0x40a0ff', 'fbe': '0xff7a20', 'rgl': '0x40a8ff', 'old': '0xffb040', 'twl': '0xff9a2a', 'pbx': '0x4ab8ff', 'ppc': '0xffa22a', 'lsk': '0xa24cff', 'fsk': '0xffa030', 'obr': '0xff8a2a', 'tmu': '0x36f0ff', 'mbz': '0xffa030', 'vld': '0x30ff86', 'nhk': '0x38e0ff', 'slj': '0x7a66ff', 'kgc': '0xff8a20', 'hhr': '0xffb040', 'ems': '0x8ef4ff', 'dlt': '0x2ee6ff', 'bhn': '0x7a4cff', 'cif': '0xff2a2a', 'csw': '0xffc040', 'ckm': '0xffb060', 'mlw': '0x18ff6d', 'gbl': '0x38e2ff', 'cqc': '0xffa030', 'bjx': '0xff8a1e', 'bnm': '0xff8a24', 'bmx': '0xff1a24', 'bzg': '0xff6a14', 'srk': '0xff7a1c', 'bok': '0x50f0ff', 'abc': '0x7ff4ff', 'wnf': '0xffb050', 'vk3': '0x30e8f0', 'upc': '0xa060ff', 'ttr': '0x8acc30', 'tok': '0xa050ff', 'tgm': '0xa050ff', 'sam': '0x9a50ff', 'skm': '0x30f4f0', 'sho': '0x70f0ff', 'rfd': '0x30e8f8', 'rk3': '0xa050ff', 'rew': '0x30f0e8', 'rat': '0x30f0ff', 'rsh': '0x40f0ff', 'pru': '0xb060ff', 'phm': '0xb060ff', 'prd': '0xa050ff', 'pdw': '0xb070ff', 'ptb': '0x30f0e0', 'ptl': '0xa050ff', 'pkp': '0x30f0e0', 'otb': '0xb060ff', 'nmg': '0x30f0e0', 'nob': '0x40ff60', 'mmv': '0xa060ff', 'mtd': '0x30f0e0', 'mgj': '0x30f0e0', 'mgm': '0x9a4aff', 'lkc': '0x30f0e0', 'lbt': '0x30f0d0', 'kgp': '0x8a4aff', 'jsm': '0x30f0e0', 'jkg': '0x30e8f0', 'imc': '0x9a3aff', 'hgg': '0x30f0e0', 'gti': '0x30f0e0', 'gdn': '0xa040ff', 'fou': '0x40f0ff', 'ftl': '0x30f0ff', 'fcb': '0x9a40ff', 'dkh': '0xff4020', 'ddo': '0xa040ff', 'dgm': '0xa040ff', 'cnb': '0x30f0e8', 'brb': '0xb050ff', 'bdl': '0xff7a20', 'bkc': '0x30f0e0', 'bab': '0xff9a30', 'bcb': '0xffb030', 'ana': '0xa040ff', 'asr': '0x40c8ff', 'art': '0x60d8ff', 'vov': '0xff40c0', 'sgf': '0x9a40ff', 'snp': '0xff9a20', 'sht': '0xffa020', 'stn': '0x40f0ff', 'r3v': '0xffa030', 'pcm': '0x40e8ff', 'pkh': '0x2ae0d8', 'ofb': '0x22d4e0', 'mxs': '0x30e8ff', 'lcf': '0xc060ff', 'lhu': '0xffb84a', 'lbs': '0xff7a2a', 'knm': '0x40e8ff', 'irbk': '0x3cf2ff', 'icn': '0x30f0e0', 'pain': '0xff2a3c', 'hpt': '0xff40e0', 'hol': '0x40d8ff', 'ezm': '0xff8a1a', 'crs': '0xffb900', 'cel': '0xff3cd8', 'bls': '0x40f0e0', 'bel': '0xff40c0', 'azz': '0xb048ff', 'abd': '0xc050ff', 'asm': '0x7cff7a'}
OV0 = {'lzb': {'sight': (-326, 125)}, 'thc': {'sight': (-385, 205)}, 'atm': {'anchor': (-690, -140), 'lt': (-380, -95), 'sight': (-501, 113)}}
GCOL2 = {'asg': '0xffd080', 'sgn': '0xffd070', 'rgl': '0xffd060', 'wnf': '0xc87828', 'vk3': '0x9a9ca2', 'upc': '0x9a9ca4', 'ttr': '0xf07018', 'tok': '0xc8a058', 'tgm': '0xc8a058', 'sam': '0xc8a058', 'skm': '0x3a2a62', 'sho': '0xd8dcec', 'rfd': '0x1e2a48', 'rk3': '0x9a96b8', 'rew': '0x5a3a8a', 'rat': '0xa88a58', 'rsh': '0x8acc28', 'pru': '0x9a6a48', 'phm': '0xe4d4c8', 'prd': '0xc8a058', 'pdw': '0xc0bcd0', 'ptb': '0xc8a058', 'ptl': '0xc8a860', 'pkp': '0xc8b080', 'otb': '0xc8a050', 'nmg': '0xc8a868', 'nob': '0xf07a18', 'mmv': '0x30e8f0', 'mtd': '0xc8a050', 'mgj': '0xc08a78', 'mgm': '0xd8b860', 'lkc': '0xc8a050', 'lbt': '0xc8b080', 'kgp': '0xc8a050', 'jsm': '0xc8a058', 'jkg': '0xc0a060', 'imc': '0x30e8f0', 'hgg': '0xc8a050', 'gti': '0xb88a5a', 'gdn': '0xc8a050', 'fou': '0xc8968a', 'ftl': '0xc8a25a', 'fcb': '0xffa030', 'dkh': '0xffa060', 'ddo': '0xc880ff', 'dgm': '0xc070ff', 'cnb': '0x60ffe0', 'brb': '0xd080ff', 'bdl': '0x7aff50', 'bkc': '0x40d8ff', 'bab': '0xff6a20', 'bcb': '0xffe070', 'ana': '0x9060ff', 'asr': '0xff3030', 'art': '0xffc040', 'vov': '0xff60d0', 'sgf': '0xff8a40', 'snp': '0xb040ff', 'sht': '0xffd040', 'stn': '0xff3080', 'r3v': '0xffc040', 'pcm': '0xff2a2a', 'pkh': '0xff2a2a', 'ofb': '0xff2a2a', 'mxs': '0xff2a3a', 'lhu': '0xff7a1a', 'knm': '0x7fd8ff', 'icn': '0x46ff8c', 'hol': '0xff2a2a', 'hpt': '0x4f8cff', 'pain': '0x3c8cff'}   # second FX colour: GlowAlt* = alternating flasher, Glow2* = steady second glow
EXTRA = {'slj': 'ltf: [-0.0197, 0, 0], ', 'cif': "rk: 'swing', ", 'hpt': 'fireAt: 30, burst: [5, 0.045], '}   # extra cfg keys (charge frames, burst [shots, gap s])
OV = {'sgn': {'sight': (-341.7, 64.0), 'anchor': (-404.0, -46.0), 'lt': (-394.2, -54.4)}, 'spd': {'sight': (-450.8, 73.1), 'anchor': (-475.6, -43.2), 'lt': (-353.3, -80.0)}, 'sdr': {'sight': (-293.2, 93.8), 'anchor': (-340.2, -19.0), 'lt': (-330.4, -27.4)}, 'smw': {'sight': (-424.4, 55.1), 'anchor': (-441.0, -75.6), 'lt': (-432.0, -82.0)}, 'sep': {'sight': (-697.5, 165.0), 'anchor': (-757.5, -82.5), 'lt': (-390.0, -60.0)}, 'smr': {'sight': (-315.0, 36.9), 'anchor': (-418.5, -63.0), 'lt': (-405.0, -76.5)}, 'rhg': {'sight': (-709.9, 89.3), 'anchor': (-756.0, -57.6), 'lt': (-432.0, -79.2)}, 'rmp': {'sight': (-998.8, 153.0), 'anchor': (-1096.5, -63.8), 'lt': (-646.0, -79.0)}, 'pbl': {'sight': (-526.0, 190.0), 'anchor': (-640.0, -125.0), 'lt': (-430.0, -115.0)}, 'plt': {'sight': (-250.0, 93.0), 'anchor': (-282.0, -66.0), 'lt': (-141.0, -93.0)}, 'msd': {'sight': (-618.0, 123.0), 'anchor': (-793.0, -119.0), 'lt': (-521.0, -133.0)}, 'mgd': {'sight': (-595.0, 132.0), 'anchor': (-733.5, -126.0), 'lt': (-560.0, -140.0)}, 'mdw': {'sight': (-530.0, 61.0), 'anchor': (-540.6, -135.2), 'lt': (-227.9, -55.7)}, 'mgc': {'sight': (-745.7, 70.2), 'anchor': (-826.8, -117.0), 'lt': (-631.8, -109.2)}, 'lsw': {'sight': (-458.7, 106.2), 'anchor': (-495.0, -90.8), 'lt': (-341.0, -86.0)}, 'lnh': {'sight': (-932.8, 65.1), 'anchor': (-1020.8, -96.8), 'lt': (-756.8, -70.4)}, 'ltl': {'sight': (-807.8, 95.7), 'anchor': (-956.8, -142.6), 'lt': (-561.2, -159.2)}, 'kgk': {'sight': (-981.0, 77.4), 'anchor': (-1057.0, -101.0), 'lt': (-864.0, -38.0)}, 'jjr': {'sight': (-440, 121), 'anchor': (-452, -153), 'lt': (-212, -91)}, 'hlj': {'sight': (-282.7, 58.5), 'anchor': (-334.0, -52.0), 'lt': (-324.0, -60.4)}, 'gsx': {'sight': (-1212.0, 115.0), 'anchor': (-1170.0, -105.0), 'lt': (-700.0, -80.0)}, 'gry': {'sight': (-392.0, 131.0), 'anchor': (-518.0, -72.0), 'lt': (-215.0, -72.0)}, 'fac': {'sight': (-498.6, 85.2), 'anchor': (-540.0, -90.0), 'lt': (-396.0, -126.0)}, 'fwk': {'sight': (-595.7, 79.9), 'anchor': (-764.0, -124.0), 'lt': (-259.0, -73.0)}, 'fex': {'sight': (-638.0, 108.8), 'anchor': (-704.0, -84.0), 'lt': (-284.0, -88.0)}, 'elk': {'sight': (-426.0, 66.6), 'anchor': (-444.0, -84.0), 'lt': (-240.0, -108.0)}, 'eac': {'sight': (-498.6, 85.2), 'anchor': (-540.0, -90.0), 'lt': (-396.0, -126.0)}, 'xrr': {'sight': (-713.7, 108.0), 'anchor': (-720.0, -108.0), 'lt': (-450.0, -133.0)}, 'dyb': {'sight': (-721.6, 169.6), 'anchor': (-828.0, -88.0), 'lt': (-512.0, -136.0)}, 'djd': {'sight': (-545.4, 87.4), 'anchor': (-728.9, -74.0), 'lt': (-259.0, -74.0)}, 'dch': {'sight': (-542.0, 82.0), 'anchor': (-590.0, -66.0), 'lt': (-285.0, -100.0)}, 'ddg': {'sight': (-885.6, 88.8), 'anchor': (-981.6, -57.6), 'lt': (-750.0, -30.0)}, 'dmf': {'sight': (-517.0, 69.0), 'anchor': (-538.0, -66.0), 'lt': (-312.0, -60.0)}, 'cpk': {'sight': (-308, 41), 'anchor': (-299, -87), 'lt': (-313, -119)}, 'bdx': {'sight': (-600.0, 175.0), 'anchor': (-748.0, -118.0), 'lt': (-488.0, -82.0)}, 'bct': {'sight': (-154.0, 34.0), 'anchor': (-200.0, -40.0), 'lt': (-214.0, -70.0)}, 'asg': {'sight': (-471.0, 118.2), 'anchor': (-432.0, -112.0), 'lt': (-215.0, -104.0)}, 'aac': {'sight': (-652.7, 45.6), 'anchor': (-779.0, -115.9), 'lt': (-356.0, -59.0)}, 'fbe': {'sight': (-360.0, 175.0), 'anchor': (-515.0, -198.0), 'lt': (-160.0, -173.0)}, 'rgl': {'sight': (-487.0, 52.0), 'anchor': (-592.0, -36.0), 'lt': (-300.0, -62.0)}, 'old': {'sight': (-512, 50), 'anchor': (-624, -116), 'lt': (-228, -76)}, 'twl': {'sight': (-706.0, 63.0), 'anchor': (-812.0, -88.0), 'lt': (-270.0, -66.0)}, 'pbx': {'sight': (-537.5, 100.9), 'anchor': (-669.9, -73.2), 'lt': (-300.3, -80.9)}, 'ppc': {'sight': (-583.2, 86.4), 'anchor': (-568.8, -108.0), 'lt': (-208.8, -93.6)}, 'lsk': {'sight': (-338.0, 36.0), 'anchor': (-343.0, -58.0), 'lt': (-353.0, -106.0)}, 'fsk': {'sight': (-740.0, 125.0), 'anchor': (-725.0, -185.0), 'lt': (-460.0, -135.0)}, 'obr': {'sight': (-252.0, 30.0), 'anchor': (-298.0, -55.0), 'lt': (-316.0, -96.0)}, 'tmu': {'sight': (-346.0, 48.0), 'anchor': (-295.0, -72.0), 'lt': (-311.0, -116.0)}, 'mbz': {'sight': (-703.0, 63.0), 'anchor': (-693.0, -97.0), 'lt': (-397.0, -155.0)}, 'vld': {'sight': (-672.0, 108.0), 'anchor': (-847.0, -106.0), 'lt': (-498.0, -98.0)}, 'nhk': {'sight': (-376.0, 46.0), 'anchor': (-366.0, -52.0), 'lt': (-352.0, -96.0)}, 'slj': {'sight': (-818.0, 43.7), 'anchor': (-778.0, -68.4), 'lt': (-456.0, -68.0)}, 'kgc': {'sight': (-329.7, 45.9), 'anchor': (-345.0, -54.0), 'lt': (-335.0, -97.2)}, 'hhr': {'sight': (-662.3, 78.9), 'anchor': (-775.2, -156.4), 'lt': (-306.0, -74.8)}, 'ems': {'sight': (-584.0, 152.0), 'anchor': (-824.0, -88.0), 'lt': (-456.0, -72.0)}, 'dlt': {'sight': (-487.2, 121.8), 'anchor': (-667.2, -106.2), 'lt': (-403.2, -70.2)}, 'bhn': {'sight': (-663.7, 84.5), 'anchor': (-736.8, -86.5), 'lt': (-424.3, -40.0)}, 'cif': {'sight': (-304.5, 28.8), 'anchor': (-331.5, -48.0), 'lt': (-316.5, -78.0)}, 'csw': {'sight': (-265.0, 44.0), 'anchor': (-302.0, -56.0), 'lt': (-296.0, -72.0)}, 'ckm': {'sight': (-746.0, 91.0), 'anchor': (-878.0, -119.0), 'lt': (-448.0, -87.0)}, 'mlw': {'sight': (-357.0, 84.0), 'anchor': (-426.0, -50.0), 'lt': (-258.0, -78.0)}, 'gbl': {'sight': (-197.5, 12.3), 'anchor': (-197.5, -62.0), 'lt': (-188.0, -86.0)}, 'cqc': {'sight': (-405.4, 34.1), 'anchor': (-435.6, -60.5), 'lt': (-424.0, -84.0)}, 'bjx': {'sight': (-706.3, 124.6), 'anchor': (-727.9, -68.4), 'lt': (-389.5, -68.4)}, 'bnm': {'sight': (-700.6, 133.9), 'anchor': (-736.0, -137.6), 'lt': (-461.0, -163.4)}, 'bmx': {'sight': (-340.0, 83.0), 'anchor': (-420.0, -51.0), 'lt': (-408.0, -75.0)}, 'bzg': {'sight': (-788.0, 151.0), 'anchor': (-753.0, -104.0), 'lt': (-609.0, -113.0)}, 'srk': {'sight': (-624.0, 69.0), 'anchor': (-787.0, -41.0), 'lt': (-356.0, -64.0)}, 'bok': {'sight': (-697.0, 86.0), 'anchor': (-704.0, -107.0), 'lt': (-330.0, -73.0)}, 'abc': {'sight': (-904.0, 117.0), 'anchor': (-994.0, -130.0), 'lt': (-627.0, -85.0)}, 'wnf': {'sight': (-470, 112)}, 'vk3': {'sight': (-255, 47)}, 'upc': {'sight': (-496, 94)}, 'ttr': {'sight': (-527, 75)}, 'tok': {'sight': (-817, 167)}, 'tgm': {'sight': (-530, 290)}, 'sam': {'sight': (-172, 44)}, 'skm': {'sight': (-754, 60)}, 'sho': {'sight': (-598, 105)}, 'rfd': {'sight': (-157, 17)}, 'rk3': {'sight': (-680, 146)}, 'rew': {'sight': (-257, 42)}, 'rat': {'sight': (-205, 46)}, 'rsh': {'sight': (-576, 50)}, 'pru': {'sight': (-684, 142)}, 'phm': {'sight': (-432, 66)}, 'prd': {'sight': (-684, 116)}, 'pdw': {'sight': (-198, 20)}, 'ptb': {'sight': (-683, 34)}, 'ptl': {'sight': (-606, 77)}, 'pkp': {'sight': (-246, 52)}, 'otb': {'sight': (-621, 66)}, 'nmg': {'sight': (-361, 96)}, 'nob': {'sight': (-532, 48)}, 'mmv': {'sight': (-832, 95)}, 'mtd': {'sight': (-320, 135)}, 'mgj': {'sight': (-602, 105)}, 'mgm': {'sight': (-360, 60)}, 'lkc': {'sight': (-468, 129)}, 'lbt': {'sight': (-615, 86)}, 'kgp': {'sight': (-365, 69)}, 'jsm': {'sight': (-236, 104)}, 'jkg': {'sight': (-570, 96)}, 'imc': {'sight': (-370, 94)}, 'hgg': {'sight': (-517, 92)}, 'gti': {'sight': (-299, 61)}, 'gdn': {'sight': (-268, 57)}, 'fou': {'sight': (-531, 92)}, 'ftl': {'sight': (-244, 101)}, 'fcb': {'sight': (-680, 40)}, 'dkh': {'sight': (-958, 120)}, 'ddo': {'sight': (-725, 110)}, 'dgm': {'sight': (-239, 37)}, 'cnb': {'sight': (-644, 82)}, 'brb': {'sight': (-620, 48)}, 'bdl': {'sight': (-860, 222)}, 'bkc': {'sight': (-754, 72)}, 'bab': {'sight': (-604, 117)}, 'bcb': {'sight': (-359.0, 184.0)}, 'ana': {'sight': (-576.0, 92.0)}, 'asr': {'sight': (-966.0, 95.0)}, 'art': {'sight': (-207.0, 48.0)}, 'vov': {'sight': (-197.8, 40.0)}, 'sgf': {'sight': (-106.0, 50.0)}, 'snp': {'sight': (-810.0, 108.0)}, 'sht': {'sight': (-612.0, 80.0)}, 'stn': {'sight': (-195.0, 23.0)}, 'r3v': {'sight': (-226.9, 56.0)}, 'pcm': {'sight': (-509.0, 46.0)}, 'pkh': {'sight': (-207.0, 32.0)}, 'ofb': {'sight': (-649.5, 49.0), 'lt': (-352.0, -80.0)}, 'mxs': {'anchor': (-720.0, -100.0), 'lt': (-300.0, -110.0)}, 'lcf': {'sight': (-560.0, 104.0), 'anchor': (-650.0, -70.0), 'lt': (-260.0, -62.0)}, 'lhu': {'sight': (-187.0, 17.6)}, 'lbs': {'sight': (-821.0, 110.0)}, 'knm': {'sight': (-474.0, 100.0)}, 'irbk': {'sight': (-562.0, 80.0)}, 'icn': {'sight': (-276.2, 29.0)}, 'pain': {'sight': (-399.6, 78.6)}, 'hpt': {'sight': (-449, 112.5), 'lt': (-190, -92)}, 'hol': {'sight': (-300, 49.2)}, 'ezm': {'anchor': (-446, -119), 'lt': (-157, -153), 'sight': (-184, 99), 'muzzle': (0, -58)}, 'crs': {'anchor': (-640, -90), 'lt': (-300, -70)}, 'cel': {'anchor': (-690, -95), 'lt': (-330, -50), 'sight': (-480, 91)}, 'bls': {'anchor': (-700, -130), 'lt': (-360, -120), 'sight': (-535, 78)}, 'bel': {'anchor': (-707, -80), 'lt': (-310, -110)}, 'azz': {'anchor': (-883, -96), 'lt': (-654, -125), 'sight': (-743, 92)}, 'abd': {'anchor': (-868, -80), 'lt': (-625, -95), 'sight': (-727, 72)}, 'asm': {'anchor': (-1028, -34), 'lt': (-640, -38), 'sight': (-922, 64)}}
PARTX = {'spd': {'Magazine': 'mag'}, 'smw': {'Magazine': 'mag'}, 'obr': {'SpinCyl': 'cylinder'}, 'nhk': {'SpinCyl': 'cylinder'}, 'cif': {'SpinCyl': 'cylinder', 'Crane': 'crane'}}   # per-gun part -> bone overrides (cif: crane swings the cylinder out)
PARTMAP = {'Trigger': 'trigger', 'Mag': 'mag', 'Hammer': 'aux', 'Cylinder': 'cylinder', 'Pump': 'pump', 'Bolt': 'bolt', 'Battery': 'mag', 'Drum': 'cylinder'}

def groups_of(src):
    i = src.index('GROUPS = {') + 9; d = 0
    for j in range(i, len(src)):
        d += src[j] == '{'; d -= src[j] == '}'
        if d == 0: return ast.literal_eval(src[i:j + 1])

def box(d, *names):
    for n in names:
        for k in d:
            if k == n or (k.startswith(n) and n != ''): return d[k]
    return None

lines, probs = [], []
for g, (label, base, cls, auto, rate, mag, flash) in INFO.items():
    if not os.path.exists(os.path.join(H, 'meta', g + '.json')): print('skip (not baked)', g); continue
    d = json.load(open(os.path.join(H, 'meta', g + '.json')))
    src = open(os.path.join(H, 'build_%s.py' % g), encoding='utf8').read()
    G = groups_of(src)
    mm = lambda v: round(v * 1000, 1)
    gr = box(d, 'Grip') or box(d, 'Frame') or box(d, 'Lower') or box(d, 'Stock') or box(d, 'Body')
    if gr is None: probs.append(g + ': no grip'); continue
    # hand wraps the grip top: a little behind the front of the grip, 18 mm under its top
    ax = gr['min'][0] + 0.55 * (gr['max'][0] - gr['min'][0]); az = min(gr['max'][2] - 0.018, -0.02)
    if base == 'pistol' or cls == 'hcannon':
        gl = box(d, 'Grip') or gr; ax = gl['min'][0] + 0.5 * (gl['max'][0] - gl['min'][0]); az = gl['max'][2] - 0.02
    gl = None
    for n in ('OpticGlass', 'ScopeGlass', 'SightGlass', 'HoloGlass', 'Glass'):
        if n in d: gl = d[n]; break
    op = gl or box(d, 'Optic', 'Scope', 'Sight', 'Holo', 'Rail')
    if op:
        sx = (op['min'][0] + op['max'][0]) / 2; sz = (op['min'][2] + op['max'][2]) / 2 if gl else op['max'][2] - 0.012
    else:  # iron line: top of the gun over the grip
        top = max(v['max'][2] for v in d.values()); sx = ax - 0.02; sz = top
        probs.append(g + ': no optic, sight on top line')
    fo = box(d, 'Foregrip', 'ForeGrip', 'Pump', 'Handguard', 'Hand', 'Front', 'Pad')
    if fo: lx = (fo['min'][0] + fo['max'][0]) / 2; lz = fo['max'][2] - 0.02 if fo['max'][2] < 0 else fo['min'][2] + 0.02
    else:
        lx = ax * 0.55; lz = min(v['min'][2] for v in d.values() if v['min'][0] < lx < v['max'][0]) + 0.015 if any(v['min'][0] < lx < v['max'][0] for v in d.values()) else -0.04
    allnames = [n for v in G.values() for n in v]
    grp = ', '.join("%s: '%s'" % (n, k) for k, v in G.items() for n in v if not n.startswith('Glow'))
    PM = {**PARTMAP, **PARTX.get(g, {})}
    parts = ', '.join("%s: '%s'" % (n, PM[n]) for n in allnames if n in PM)
    pist = base == 'pistol'
    e = "  %s: { label: %s, base: '%s', bd: 1, leg: 1, lfx: 1, cls: '%s', " % (g, json.dumps(label, ensure_ascii=False), base, cls)
    if pist: e += "ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, "
    if any(n.startswith('Glow') for n in d): e += "gcol: %s, fcol: %s, " % (GCOL.get(g, '0x40e0ff'), GCOL.get(g, '0x40e0ff'))
    if g in GCOL2: e += "gcol2: %s, " % GCOL2[g]
    e += EXTRA.get(g, '')
    e += "anchor: [%s, %s], " % (mm(ax), mm(az))
    if not pist: e += "lt: [%s, %s], " % (mm(lx), mm(lz))
    e += "muzzle: [0, 0], sight: [%s, %s], auto: %s, flash: %s, mag: %d, rate: %s, mech: '%s', parts: { %s }, groups: { %s }, hide: [] }," % (
        mm(sx), mm(sz), auto, flash, mag, rate, 'pump' if cls == 'pump' else 'none', parts, grp)
    if g in OV:
        for k, v in OV[g].items(): e = re.sub(r"%s: \[[^\]]*\]" % k, "%s: [%s, %s]" % (k, v[0], v[1]), e)
    lines.append(e)
open(os.path.join(H, 'leg_entries.js'), 'w', encoding='utf8').write('\n'.join(lines) + '\n')
print('\n'.join(probs)); print(len(lines), 'entries')
