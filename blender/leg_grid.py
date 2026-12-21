# Rare Grade tracing grid: crop, de-shear (y' = y + k*x so the bore is level), optional rotate/scale, 20 px grid.
# python -I rare_grid.py "<file.jpg>" id x0 y0 x1 y1 shear [scale]
import sys, os
from PIL import Image, ImageDraw
src = r'C:\Users\USER\Downloads\Armor Wars Royale\Legendary Grade'
f, oid = sys.argv[1], sys.argv[2]; x0, y0, x1, y1 = map(int, sys.argv[3:7]); k = float(sys.argv[7]); sc = float(sys.argv[8]) if len(sys.argv) > 8 else 1
im = Image.open(os.path.join(src, f)).convert('RGB').crop((x0, y0, x1, y1))
if 'flip' in sys.argv[9:]: im = im.transpose(Image.FLIP_LEFT_RIGHT)
W, H = im.size; pad = int(abs(k) * W) + 2
# output (u,v) samples input (u, v - k*u - off)
off = pad if k < 0 else 0
im = im.transform((W, H + pad), Image.AFFINE, (1, 0, 0, -k, 1, -off), resample=Image.BICUBIC, fillcolor=(255, 255, 255))
if sc != 1: im = im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'refs', 'leg'); os.makedirs(out, exist_ok=True)
im.save(os.path.join(out, oid + '_side.png'))
g = im.copy(); d = ImageDraw.Draw(g)
for x in range(0, g.width, 20):
    d.line([(x, 0), (x, g.height)], fill=(255, 0, 0) if x % 100 == 0 else (255, 185, 185), width=1)
    if x % 100 == 0: d.text((x + 2, 2), str(x), fill=(200, 0, 0))
for y in range(0, g.height, 20):
    d.line([(0, y), (g.width, y)], fill=(0, 0, 255) if y % 100 == 0 else (185, 185, 255), width=1)
    if y % 100 == 0: d.text((2, y + 2), str(y), fill=(0, 0, 200))
g.save(os.path.join(out, oid + '_grid.png')); print(g.size)
