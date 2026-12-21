# register a legendary gun in leg_entries.py + fp.js LEG
# python -I leg_reg.py id "LABEL" base cls auto rate mag flash gcol gcol2 sightx sighty
import sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
gid, label, kind, cls, auto, rate, mag, fl, g1, g2, sx, sy = sys.argv[1:13]
p = 'leg_entries.py'; s = open(p, encoding='utf8').read()
head, tail = s.split('GCOL =', 1)
if f" '{gid}':" not in head:
    head = head.replace("INFO = {", "INFO = {", 1)
    i = head.index("INFO = {"); j = head.index('\n', i) + 1
    head = head[:j] + " '%s': (%r, '%s', '%s', %s, %s, %s, %s),\n" % (gid, label, kind, cls, auto, rate, mag, fl) + head[j:]
s = head + 'GCOL =' + tail
for key, val in (('GCOL = {', f"'{gid}': '{g1}', "), ('GCOL2 = {', f"'{gid}': '{g2}', "), ('OV = {', f"'{gid}': {{'sight': ({sx}, {sy})}}, ")):
    if key + f"'{gid}'" not in s: s = s.replace(key, key + val, 1)
open(p, 'w', encoding='utf8').write(s)
f = '../game/src/fp.js'; t = open(f, encoding='utf8').read()
if f" {gid}: [" not in t: t = t.replace("export const LEG = {", "export const LEG = { %s: ['%s', '%s', %d]," % (gid, kind, cls, 1 if cls == 'sniper' else 0), 1)
open(f, 'w', encoding='utf8').write(t)
print('registered', gid)
