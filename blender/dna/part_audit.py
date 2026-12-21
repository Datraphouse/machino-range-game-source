# Per-part audit of the D2 weapon library (numbers only, from the audit JSONs: part bboxes, tris, material names).
# Weapon space: origin = grip socket, muzzle = -Y, Z up.  Output: part_audit.md + part_audit.json
import json, glob, os, statistics as st
here = os.path.dirname(os.path.abspath(__file__))
rows = {r['name']: r for r in json.load(open(os.path.join(here, 'rows.json')))}
ROLES = [('glass', ['glass', 'lens']), ('reticle', ['reticle', 'reticule']), ('counter', ['ammo counter', 'ammo bar', 'display', 'light', 'screen']),
         ('decal', ['decal']), ('mag', ['magazine', 'mag', 'ammo', 'cartridge', 'drum']), ('cylinder', ['cylinder']),
         ('scope', ['scope', 'sight', 'red dot', 'hcs', 'ors', 'raptor', 'thermal', 'spo-']), ('stock', ['stock', 'butt']),
         ('barrel', ['barrel', 'muzzle', 'front', 'handguard']), ('grip', ['grip']), ('body', ['main', 'body', 'frame', 'receiver', 'top', 'middle', 'base', 'reciever'])]
def role(p):
    s = (' '.join(p['mats']) + ' ' + p['name']).lower()
    for r, keys in ROLES:
        if any(k in s for k in keys): return r
    return 'other'
def arch(L):
    return 'sidearm' if L < 0.56 else 'compact' if L < 0.78 else 'rifle' if L < 1.12 else 'long'
skip = set()
for f in glob.glob(os.path.join(here, 'json', '*.json')):
    d = json.load(open(f))
    if d['long_axis'] != 'Y': skip.add(f)
S = {}
for f in glob.glob(os.path.join(here, 'json', '*.json')):
    if f in skip: continue
    d = json.load(open(f)); L, H, W = d['dims'][1], d['dims'][2], d['dims'][0]
    if L < 0.2 or L > 2.0: continue
    a = arch(L); tot = max(1, sum(p['tris'] for p in d['parts']))
    seen = set()
    for p in d['parts']:
        r = role(p); mn, mx = p['min'], p['max']
        pl, ph, pw = mx[1] - mn[1], mx[2] - mn[2], mx[0] - mn[0]
        if pl <= 0 or pl > 2.5: continue
        S.setdefault(a, {}).setdefault(r, []).append(dict(
            fwd0=-mx[1] / L, fwd1=-mn[1] / L, lenL=pl / L, z0=mn[2], z1=mx[2], h=ph, w=pw, tri=p['tris'] / tot, mm=(pl * 1000, ph * 1000, pw * 1000)))
        seen.add(r)
    S[a].setdefault('_n', []).append(1)
med = lambda v: round(st.median(v), 3) if v else None
out = {}; md = ['# D2 library: per-part audit (numbers only)', '',
               'Weapon space: grip socket at 0, forward = muzzle. fwd0/fwd1 = where the part starts/ends ahead of the grip as a share of L '
               '(negative = behind the grip). z in metres from the grip socket. Medians over every part with that role.', '']
for a in ('sidearm', 'compact', 'rifle', 'long'):
    if a not in S: continue
    n = len(S[a]['_n']); md += ['## %s (%d guns)' % (a, n), '', '| part | share of guns | fwd0 | fwd1 | len/L | z bottom | z top | height mm | width mm | tris share |', '|---|---|---|---|---|---|---|---|---|---|']
    out[a] = {}
    for r, _ in ROLES + [('other', [])]:
        v = S[a].get(r)
        if not v: continue
        row = dict(n=len(v), fwd0=med([x['fwd0'] for x in v]), fwd1=med([x['fwd1'] for x in v]), lenL=med([x['lenL'] for x in v]),
                   z0=med([x['z0'] for x in v]), z1=med([x['z1'] for x in v]), h=round(1000 * st.median([x['h'] for x in v])), w=round(1000 * st.median([x['w'] for x in v])),
                   tri=med([x['tri'] for x in v]))
        out[a][r] = row
        md.append('| %s | %d%% | %s | %s | %s | %s | %s | %d | %d | %s |' % (r, min(100, round(100 * len(v) / n)), row['fwd0'], row['fwd1'], row['lenL'], row['z0'], row['z1'], row['h'], row['w'], row['tri']))
    md.append('')
json.dump(out, open(os.path.join(here, 'part_audit.json'), 'w'), indent=1)
open(os.path.join(here, 'part_audit.md'), 'w').write('\n'.join(md))
print('\n'.join(md))
