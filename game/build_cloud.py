"""Stage the hosted build of Machino Range into ../cloud/ : index.html (+vfs.js), anim.js, vfs_index.json, pack0..N.bin.
Every game asset is concatenated into packs of at most PACK bytes; a file may span two packs (the 45 MB character GLB does).
usage: python -I build_cloud.py"""
import os, json, shutil
H = os.path.dirname(os.path.abspath(__file__))
SRC = r'C:/Users/USER/Downloads/Armor Wars Royale/Machino Range/game'
OUT = os.path.join(os.path.dirname(H), 'cloud')
PACK = 28 * 1024 * 1024
SKIP_TOP = {'index.html', 'anim.js', 'machino.glb', 'NIGHTHAWK_inspect.html', 'VILELEAD_inspect.html', 'qa.js', 'adsqa.js', 'adssheet.js', 'gripjob.js', 'hands.js', 'rel.js'}

shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
files = []
for root, _, fs in os.walk(SRC):
    for f in sorted(fs):
        p = os.path.join(root, f); rel = os.path.relpath(p, SRC).replace('\\', '/')
        if rel in SKIP_TOP or rel == 'sfx/manifest.json': continue
        files.append((rel, p))
files.sort(key=lambda x: (x[0].split('.')[-1], x[0]))      # group by type so a level's textures sit together
import zipfile, struct
index, sizes, cur = {}, [], []          # cur: [(member, bytes, rel)] of the open pack
def flush():
    if not cur: return
    k = len(sizes); p = os.path.join(OUT, 'pack%d.zip' % k)
    with zipfile.ZipFile(p, 'w', zipfile.ZIP_STORED) as z:
        for m, d, _ in cur: z.writestr(zipfile.ZipInfo(m, (2026, 1, 1, 0, 0, 0)), d)
    raw = open(p, 'rb').read()
    with zipfile.ZipFile(p) as z:
        for zi, (m, d, rel) in zip(z.infolist(), cur):
            o = zi.header_offset; nl, el = struct.unpack('<HH', raw[o + 26:o + 30]); off = o + 30 + nl + el
            assert raw[off:off + len(d)] == d
            index.setdefault(rel, []).append([k, off, len(d)])
    sizes.append(len(raw)); cur.clear()
used = 0
for rel, p in files:
    data = open(p, 'rb').read(); pos = 0; part = 0
    while pos < len(data):
        if used >= PACK: flush(); used = 0
        n = min(len(data) - pos, PACK - used)
        cur.append((rel + ('' if n == len(data) else '#%d' % part), data[pos:pos + n], rel)); used += n; pos += n; part += 1
flush()
json.dump({'packs': sizes, 'urls': ['pack%d.zip' % i for i in range(len(sizes))], 'files': index}, open(os.path.join(OUT, 'vfs_index.json'), 'w'), separators=(',', ':'))
shutil.copy(os.path.join(SRC, 'anim.js'), OUT); shutil.copy(os.path.join(H, 'vfs.js'), OUT)
html = open(os.path.join(SRC, 'index.html'), encoding='utf8').read()
meta = ('<meta name="claude:search" content="Machino Range is a browser third- and first-person shooter range. You play the robot Machino, '
        'swap between more than a hundred detailed guns including Mythic weapons, aim, fire, reload, sprint, slide, mantle and fly with a jet boost '
        'through a city street range with targets. Similar to a weapons test range or arena shooter.">')
html = html.replace('<title>Machino Range</title>', '<title>Machino Range</title>' + meta, 1)
html = html.replace('<script src="anim.js', '<script src="vfs.js"></script><script src="anim.js', 1)
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf8').write(html)
print(len(files), 'files ->', len(sizes), 'packs', round(sum(sizes) / 1e6), 'MB; largest', round(max(sizes) / 1e6, 1), 'MB')
