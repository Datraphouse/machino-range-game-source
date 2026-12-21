import glob, os, json, sys
from PIL import Image, ImageDraw, ImageFont
D = 'renders/dna/shots'; OUT = 'renders/dna'
def cls(j, t=''):
    if t.startswith('Exo'): return 'exotics'
    d = j['dims']; L = max(d)
    if L < 0.56: return 'sidearms'
    if L < 0.75: return 'compacts'
    if L <= 1.12: return 'rifles'
    return 'long'
groups = {}
for f in sorted(glob.glob(D + '/*.json')):
    j = json.load(open(f)); t = os.path.basename(f)[:-5]
    if not os.path.exists(f'{D}/{t}__side.jpg'): continue
    groups.setdefault(cls(j, t), []).append(t)
try: font = ImageFont.truetype('arial.ttf', 22)
except Exception: font = ImageFont.load_default()
W, H, C = 700, 380, 4
for g, ts in groups.items():
    for k in range(0, len(ts), 24):
        chunk = ts[k:k + 24]; rows = (len(chunk) + C - 1) // C
        sheet = Image.new('RGB', (W * C, H * rows), (28, 29, 31)); dr = ImageDraw.Draw(sheet)
        for i, t in enumerate(chunk):
            im = Image.open(f'{D}/{t}__side.jpg').resize((W, H)); x, y = (i % C) * W, (i // C) * H
            sheet.paste(im, (x, y))
            name = t.split('__', 1)[1].split('--')[-1].replace('_', ' ')
            dr.text((x + 12, y + 8), f"{t.split('__')[0][:3]}  {name}", fill=(235, 235, 235), font=font)
        o = f'{OUT}/sheet_{g}_{k // 24 + 1}.jpg'; sheet.save(o, quality=85); print(o, len(chunk))
