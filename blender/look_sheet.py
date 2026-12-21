# python look_sheet.py <gid> -> renders/look/<gid>_sheet.jpg : reference | model | 50% overlay | edges (ref = red, model = cyan) + zoomed crops
import sys, os, numpy as np
from PIL import Image, ImageFilter, ImageDraw
G = sys.argv[1]; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); L = os.path.join(ROOT, 'renders', 'look')
REFS = {'pistol': 'weapons1/pistol.jpeg', 'shotgun': 'weapons1/shotgun.jpeg', 'revolver': 'weapons1/revolver.jpeg', 'rifle': 'weapons1/rifle.jpeg',
        'charge': 'weapons1/charge.jpeg', 'reissue': 'weapons2/first_reissue.jpg', 'defender': 'weapons2/home_defender.jpg',
        'trusted': 'weapons2/all_trusted.jpg', 'peb': 'weapons2/peb.jpg', 'response': 'weapons2/first_response.jpg'}
ref = Image.open(os.path.join(ROOT, 'refs', REFS[G])).convert('RGB'); m = Image.open(os.path.join(L, G + '_model.png')).convert('RGBA')
bg = Image.new('RGBA', m.size, (230, 230, 230, 255)); mod = Image.alpha_composite(bg, m).convert('RGB')
ov = Image.blend(ref, mod, 0.5)
def edges(im): return np.array(im.convert('L').filter(ImageFilter.FIND_EDGES)) > 40
er, em = edges(ref), edges(mod)
E = (np.array(ref).astype(np.float32) * 0.35 + 150).astype(np.uint8)
E[er] = (230, 40, 40); E[em] = (20, 200, 255); E[er & em] = (255, 255, 255)
E = Image.fromarray(E)
W = 900
def sc(i): return i.resize((W, int(i.height * W / i.width)), Image.LANCZOS)
tiles = [sc(ref), sc(mod), sc(ov), sc(E)]; h = tiles[0].height
rows = Image.new('RGB', (W * 2, h * 2), 'white')
for k, t in enumerate(tiles): rows.paste(t, ((k % 2) * W, (k // 2) * h))
d = ImageDraw.Draw(rows)
for k, t in enumerate(['REFERENCE', 'MODEL (same camera)', '50% OVERLAY', 'EDGES  red=ref  cyan=model  white=match']): d.text(((k % 2) * W + 10, (k // 2) * h + 8), t, fill=(255, 200, 0))
# zoomed crops: 3x2 grid over the gun's bbox, ref above model
a = np.array(m)[..., 3] > 10; ys, xs = np.nonzero(a); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
cw = (x1 - x0) / 3; ch = (y1 - y0) / 2; crops = []
for j in range(2):
    for i in range(3):
        b = (int(x0 + i * cw), int(y0 + j * ch), int(x0 + (i + 1) * cw), int(y0 + (j + 1) * ch))
        cr = ref.crop(b); cm = mod.crop(b); s = 600 / cr.width; sz = (600, max(1, int(cr.height * s)))
        p = Image.new('RGB', (600, sz[1] * 2 + 4), 'black'); p.paste(cr.resize(sz), (0, 0)); p.paste(cm.resize(sz), (0, sz[1] + 4)); crops.append(p)
ch2 = crops[0].height; Z = Image.new('RGB', (1800, ch2 * 2 + 6), 'black')
for k, p in enumerate(crops): Z.paste(p, ((k % 3) * 600, (k // 3) * (ch2 + 6)))
out = Image.new('RGB', (1800, rows.height * 1800 // rows.width + Z.height), 'white')
out.paste(rows.resize((1800, rows.height * 1800 // rows.width)), (0, 0)); out.paste(Z, (0, rows.height * 1800 // rows.width))
out.save(os.path.join(L, G + '_sheet.jpg'), quality=88); print('sheet', out.size)
