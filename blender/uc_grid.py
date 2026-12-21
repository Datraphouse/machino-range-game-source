# Crop a side view out of an Uncommon Grade reference, optionally rotate it, and overlay a labelled 20 px grid for tracing.
# python -I uc_grid.py "<file.jpg>" out_id x0 y0 x1 y1 [rot] [scale]
#   rot: 0 | 90 (CCW: top -> left) | 270 ; scale: upsample factor (default 1)
import sys, os
from PIL import Image, ImageDraw
src = r'C:\Users\USER\Downloads\Armor Wars Royale\Uncommon Grade'
f, oid = sys.argv[1], sys.argv[2]
x0, y0, x1, y1 = map(int, sys.argv[3:7])
rot = int(sys.argv[7]) if len(sys.argv) > 7 else 0
sc = float(sys.argv[8]) if len(sys.argv) > 8 else 1.0
im = Image.open(os.path.join(src, f)).convert('RGB').crop((x0, y0, x1, y1))
if rot: im = im.rotate(rot, expand=True)
if sc != 1: im = im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'refs', 'uncommon')
os.makedirs(out, exist_ok=True)
im.save(os.path.join(out, oid + '_side.png'))
g = im.copy(); d = ImageDraw.Draw(g)
for x in range(0, g.width, 20):
    d.line([(x, 0), (x, g.height)], fill=(255, 0, 0) if x % 100 == 0 else (255, 170, 170), width=1)
    if x % 100 == 0: d.text((x + 2, 2), str(x), fill=(200, 0, 0))
for y in range(0, g.height, 20):
    d.line([(0, y), (g.width, y)], fill=(0, 0, 255) if y % 100 == 0 else (170, 170, 255), width=1)
    if y % 100 == 0: d.text((2, y + 2), str(y), fill=(0, 0, 200))
g.save(os.path.join(out, oid + '_grid.png'))
print(g.size)
