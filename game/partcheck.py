import re, sys, json, struct
s = open('src/anim.js', encoding='utf8').read(); bad = 0
for g in sys.argv[1:]:
    m = re.search(r"^  %s: \{ label: .*?groups: \{(.*?)\}" % g, s, re.M); want = re.findall(r"(\w+): '", m.group(1)); d = open('dist/anim/%s.glb' % g, 'rb').read(); n = struct.unpack('<I', d[12:16])[0]
    have = {x['name'] for x in json.loads(d[20:20+n])['nodes'] if 'mesh' in x}; miss = [w for w in want if w not in have]; bad += len(miss); print(g, 'parts', len(have), 'MISSING' if miss else 'all present', miss)
sys.exit(1 if bad else 0)
