# Wire a new Mythic gun into the game sources (idempotent per id).
# usage: python -I add_myth.py spec.json
# spec: {id, info:[label,base,cls,auto,rate,mag,reload], gcol:'0x..', ov:{sight,anchor,lt}, mythr:[[part,anim],..] or null,
#        sfx: '<js block body without id>', rls_skin: '<js object>' or null, html_name, title, sub, accent, src_part: 'tmu'|'lsk'|...,
#        part_subs: [[a,b],..]}
import json, sys, os
S = json.load(open(sys.argv[1], encoding='utf8')); g = S['id']
import re as _re
_used = set(_re.findall(r"^\s*'([a-z0-9]{2,4})': \(", open('../blender/leg_entries.py', encoding='utf8').read(), _re.M)) | set(_re.findall(r"^\s*([a-z0-9]{2,4}): \{ label:", open('src/anim.js', encoding='utf8').read(), _re.M))
if g in _used and g not in S.get('allow_existing', []): sys.exit(f'ID CLASH: {g!r} is already used by another gun - pick a new id')
def sub(p, pairs):
    s = open(p, encoding='utf8').read()
    for a, b in pairs:
        if b in s: continue
        assert a in s, (p, a[:50]); s = s.replace(a, b, 1)
    open(p, 'w', encoding='utf8').write(s)
lab, base, cls, auto, rate, mag, rel = S['info']
sub('../blender/leg_entries.py', [(" 'obr': ('ONE BARREL", f" '{g}': ({lab!r}, {base!r}, {cls!r}, {auto}, {rate}, {mag}, {rel}),\n 'obr': ('ONE BARREL"),
                                  ("GCOL = {", f"GCOL = {{'{g}': '{S['gcol']}', "),
                                  ("OV = {", "OV = {'%s': {'sight': %r, 'anchor': %r, 'lt': %r}, " % (g, tuple(S['ov']['sight']), tuple(S['ov']['anchor']), tuple(S['ov']['lt'])))])
fp = [("export const LEG = { ", f"export const LEG = {{ {g}: ['{base}', '{cls}', {1 if cls == 'sniper' else 0}], ")]
if S.get('mythr'): fp.append(("const MYTHR = { ", "const MYTHR = { %s: %s, " % (g, json.dumps(S['mythr']).replace('"', "'"))))
if S.get('rls_skin'): fp.append(("export const RLS_GUNS = [", f"export const RLS_GUNS = ['{g}', "))
sub('src/fp.js', fp)
sub('src/anim.js', [("const TIER = { ", f"const TIER = {{ {g}: 'mythic', ")])
if S.get('rls_skin'):
    sub('src/sights.js', [("knm: 'holo', ", f"knm: 'holo', {g}: 'holo', "), ("  bnm: { shape:", f"  {g}: {S['rls_skin']},\n  bnm: {{ shape:")])
sub('src/sfx.js', [("  obr: { real: 1,", f"  {g}: {S['sfx']},\n  obr: {{ real: 1,")])
sub('pack_series2.py', [("'obr', 'tmu', ", f"'{g}', 'obr', 'tmu', ")])
t = open(f"src/{S['src_part']}.part.js", encoding='utf8').read()
for a, b in S.get('part_subs', []): t = t.replace(a, b)
t = t.replace(f"target '{S['src_part']}'", f"target '{g}'")
open(f'src/{g}.part.js', 'w', encoding='utf8').write(t)
sub('build.mjs', [("  obr: {\n", f"""  {g}: {{
    assets: 'assets_leg_{g}', glb: '{g}.glb', entry: 'src/{g}.gen.js', part: 'src/{g}.part.js', dist: '{g}.html', out: '{S['html_name']}',
    html: [['<title>SIDEARM.09 — Armory Inspector</title>', '<title>{S['title']} — Armory Inspector</title>'],
      ['<h1>SIDEARM<b>.09</b></h1><p>AETHELRED FOUNDRY // SITE-07 · SR-V114389</p>', '<h1>{S['title'].upper()}</h1><p>{S['sub']}</p>'],
      ['LOADING SIDEARM.09', 'LOADING {S['title'].upper()}'], ['>17+1<', '>{mag}/{mag}<'], ['--cu:#d0803f', '--cu:{S['accent']}']],
  }},
  obr: {{
""")])
print('wired', g)
