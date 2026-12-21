# python -I sheet8.py <dir> <tag> [tag...]  -> <dir>/sheet_<tag>.jpg (8 views, 4x2) ; "ALL" -> front/top/q_front_hi strip per gun
import sys, os, glob
from PIL import Image, ImageDraw
D = sys.argv[1]; tags = sys.argv[2:]
V = ['q_front_hi', 'q_rear_hi', 'q_front_low', 'q_rear_right', 'front', 'rear', 'top', 'under']
def load(t, v, w=450, h=300):
    p = os.path.join(D, f'{t}__{v}.jpg')
    im = Image.open(p).convert('RGB').resize((w, h)) if os.path.exists(p) else Image.new('RGB', (w, h), (40, 40, 40))
    ImageDraw.Draw(im).text((6, 4), f'{t}  {v}', fill=(255, 255, 120)); return im
if tags == ['ALL']:
    tags = sorted({os.path.basename(p).split('__')[0] for p in glob.glob(os.path.join(D, '*__front.jpg'))})
    cols = ['q_front_hi', 'front', 'top', 'q_rear_right']
    for k in range(0, len(tags), 7):
        ch = tags[k:k + 7]
        S = Image.new('RGB', (4 * 360, len(ch) * 240), (20, 20, 20))
        for r, t in enumerate(ch):
            for c, v in enumerate(cols): S.paste(load(t, v, 360, 240), (c * 360, r * 240))
        S.save(os.path.join(D, f'overview_{k // 7 + 1}.jpg'), quality=86)
else:
    for t in tags:
        S = Image.new('RGB', (4 * 450, 2 * 300))
        for i, v in enumerate(V): S.paste(load(t, v), ((i % 4) * 450, (i // 4) * 300))
        S.save(os.path.join(D, f'sheet_{t}.jpg'), quality=86)
print('ok')
