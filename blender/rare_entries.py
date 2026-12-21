# Derives game GUNS entries for the Rare guns from meta/<id>.json (world bboxes, metres, muzzle at x=0) + each build's GROUPS.
# python -I rare_entries.py  -> prints problems, writes rare_entries.js (one line per gun)
import json, re, ast, os
H = os.path.dirname(os.path.abspath(__file__))
INFO = {  # id: (label, base, class, auto/rate, mag, flash, extra)
 'anr': ('ANARCHIST — void scatter emitter', 'rifle', 'fusion', 0, 0.5, 6, 0.5),
 'atm': ('ATOMIC AGE — orb-core pulse rifle', 'rifle', 'pulse', 0, 0.32, 24, 0.35),
 'bby': ('BABY BOUNCER — compact grenade launcher', 'rifle', 'launcher', 0, 0.9, 6, 0.9),
 'bdg': ('BULLDAWG — bullpup battle rifle', 'rifle', 'battle', 0, 0.2, 20, 0.45),
 'cob': ('COBALT ARMS — pump shotgun', 'shotgun', 'pump', 0, 0.85, 6, 0.7),
 'cyc': ('CYCLONE — top-break revolver', 'pistol', 'hcannon', 0, 0.45, 6, 0.45),
 'dog': ('DOGGYSHOT — coil SMG', 'rifle', 'smg', 0.07, 0.07, 32, 0.25),
 'dom': ('DOMESTIC ASSAULTER — energy carbine', 'rifle', 'carbine', 0.1, 0.1, 30, 0.3),
 'fal': ('FALCON-56 — long-range sniper', 'rifle', 'sniper', 0, 1.1, 5, 0.75),
 'fng': ('FINE N GORY — drum LMG', 'rifle', 'lmg', 0.08, 0.08, 75, 0.4),
 'hgl': ("HE GON' LET IT CLANK — heavy revolver", 'pistol', 'hcannon', 0, 0.5, 6, 0.5),
 'hns': ('HARD N STIFF — energy pump shotgun', 'shotgun', 'pump', 0, 0.85, 6, 0.7),
 'hyl': ('HYLEX-676 — bullpup kinetic rifle', 'rifle', 'ar', 0.09, 0.09, 30, 0.35),
 'jir': ("JOHN'S IRON — rail-mount hand cannon", 'pistol', 'hcannon', 0, 0.45, 6, 0.45),
 'kbl': ('KABLEW — drum grenade launcher', 'rifle', 'launcher', 0, 0.8, 6, 0.9),
 'lot': ('LOT-73 — kinetic SMG', 'rifle', 'smg', 0.065, 0.065, 32, 0.25),
 'ltm': ('LITTLE MAN — compact coil SMG', 'rifle', 'smg', 0.06, 0.06, 28, 0.22),
 'lzb': ('LAZZER BLAZZER — cell laser rifle', 'rifle', 'pulse', 0, 0.3, 30, 0.3),
 'mam': ("MAMA'S TOYS — arc tube rifle", 'rifle', 'fusion', 0, 0.55, 8, 0.5),
 'mna': ('MISTA NASTY — heavy revolver', 'pistol', 'hcannon', 0, 0.5, 6, 0.5),
 'mse': ('MISSLE EAGLE — rocket launcher', 'rifle', 'launcher', 0, 1.3, 1, 1.0),
 'ops': ('OPP STOPPA — scoped recoilless rifle', 'rifle', 'launcher', 0, 1.2, 1, 1.0),
 'pat': ('PORTABLE ATOMIZER — split-rail energy rifle', 'rifle', 'fusion', 0, 0.6, 10, 0.55),
 'pnk': ('PORTABLE NUKABOOM — cage launcher', 'rifle', 'launcher', 0, 1.3, 1, 1.0),
 'rbz': ('RICK BLASCHEZ — slab-shroud shotgun', 'shotgun', 'pump', 0, 0.85, 6, 0.7),
 'rwb': ('REFINED WARBEAST — cable pump shotgun', 'shotgun', 'pump', 0, 0.85, 6, 0.7),
 'sht': ('SHOT IT — skeleton marksman rifle', 'rifle', 'marksman', 0, 0.28, 12, 0.45),
 'spz': ('SPLATTERHOUZE — gear revolver', 'pistol', 'hcannon', 0, 0.5, 6, 0.5),
 'thc': ('THUNDERCATS — beast-head energy rifle', 'rifle', 'ar', 0.09, 0.09, 30, 0.35),
 'tmk': ('TEAMAKER — bipod battle rifle', 'rifle', 'battle', 0, 0.2, 20, 0.45),
 'vgd': ('VANGUARD — honeycomb revolver', 'pistol', 'hcannon', 0, 0.5, 6, 0.5),
 'vsp': ('VEIST SERPENT — bolt sniper', 'rifle', 'sniper', 0, 1.1, 5, 0.75),
 'wdm': ('WIDOWMAKER — thumbhole sniper', 'rifle', 'sniper', 0, 1.1, 5, 0.75),
 'wke': ('WHACK EM — holo canister carbine', 'rifle', 'carbine', 0.1, 0.1, 30, 0.3),
}
OV = {'lzb': {'sight': (-326, 125)}, 'thc': {'sight': (-385, 205)}, 'atm': {'anchor': (-690, -140), 'lt': (-380, -95), 'sight': (-501, 113)}}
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
    parts = ', '.join("%s: '%s'" % (n, PARTMAP[n]) for n in allnames if n in PARTMAP)
    pist = base == 'pistol'
    e = "  %s: { label: %s, base: '%s', bd: 1, rare: 1, cls: '%s', " % (g, json.dumps(label, ensure_ascii=False), base, cls)
    if pist: e += "ltf: [-0.0004, 0.2701, -0.0491], pistolClass: 1, "
    if any(n.startswith('Glow') for n in d): e += "gcol: 0x40e0ff, "
    e += "anchor: [%s, %s], " % (mm(ax), mm(az))
    if not pist: e += "lt: [%s, %s], " % (mm(lx), mm(lz))
    e += "muzzle: [0, 0], sight: [%s, %s], auto: %s, flash: %s, mag: %d, rate: %s, mech: '%s', parts: { %s }, groups: { %s }, hide: [] }," % (
        mm(sx), mm(sz), auto, flash, mag, rate, 'pump' if cls == 'pump' else 'none', parts, grp)
    if g in OV:
        for k, v in OV[g].items(): e = re.sub(r"%s: \[[^\]]*\]" % k, "%s: [%s, %s]" % (k, v[0], v[1]), e)
    lines.append(e)
open(os.path.join(H, 'rare_entries.js'), 'w', encoding='utf8').write('\n'.join(lines) + '\n')
print('\n'.join(probs)); print(len(lines), 'entries')
