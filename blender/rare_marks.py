# Marker sheet: every object's side bbox + anchor (red), lt (green), sight (blue) per Rare gun, from rare_entries.js -> renders/rare_marks.jpg
import json, re, os
from PIL import Image, ImageDraw
H = os.path.dirname(os.path.abspath(__file__))
E = {m.group(1): m.group(0) for m in re.finditer(r"^  (\w+): \{.*$", open(os.path.join(H, 'rare_entries.js'), encoding='utf8').read(), re.M)}
cw, ch = 420, 260; ids = sorted(E); cols = 6
S = Image.new('RGB', (cw * cols, ch * ((len(ids) + cols - 1) // cols)), 'white'); D = ImageDraw.Draw(S)
for k, g in enumerate(ids):
    d = json.load(open(os.path.join(H, 'meta', g + '.json'))); ox, oy = (k % cols) * cw, (k // cols) * ch
    x0 = min(v['min'][0] for v in d.values()); x1 = max(v['max'][0] for v in d.values()); z0 = min(v['min'][2] for v in d.values()); z1 = max(v['max'][2] for v in d.values())
    sc = min((cw - 20) / (x1 - x0), (ch - 40) / (z1 - z0))
    P = lambda x, z: (ox + 10 + (x - x0) * sc, oy + 30 + (z1 - z) * sc)
    for n, v in d.items():
        a, b = P(v['min'][0], v['max'][2]), P(v['max'][0], v['min'][2]); D.rectangle([a, b], outline=(150, 150, 150))
    def pt(key, col):
        m = re.search(key + r": \[([-\d.]+), ([-\d.]+)\]", E[g])
        if m: x, y = P(float(m.group(1)) / 1000, float(m.group(2)) / 1000); D.ellipse([x - 5, y - 5, x + 5, y + 5], fill=col)
    pt('anchor', 'red'); pt(' lt', 'green'); pt('sight', 'blue')
    D.text((ox + 6, oy + 4), g, fill='black')
S.save(os.path.join(H, '..', 'renders', 'rare_marks.jpg'), quality=85)
