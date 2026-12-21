# compose the rectified side trace: reference (55%) over the model's side render (45%), silhouette diff, 10 mm grid with mm labels
# Run: python trace_sheet.py <gid>   -> renders/trace/<gid>_trace.jpg
import sys, os, json, numpy as np
from PIL import Image, ImageDraw
g = sys.argv[1]; D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'renders', 'trace')
J = json.load(open(os.path.join(D, g + '_cam.json')))['side']
ld = lambda n: np.asarray(Image.open(os.path.join(D, g + n)).convert('RGB')).astype(np.float32) / 255
ref, mod = ld('_side_ref.png'), ld('_side_model.png')[:, ::-1]          # model camera sees +X on the left: mirror to mm order
rm, mm = ld('_side_refmask.png')[..., 0] > 0.5, ld('_side_modelmask.png')[:, ::-1, 0] > 0.5
ov = ref * 0.55 + mod * 0.45
df = np.ones_like(ref) * 0.15; df[rm & mm] = 0.6; df[rm & ~mm] = (1, 0.15, 0.15); df[mm & ~rm] = (0.1, 0.9, 1); df = df * 0.8 + ref * 0.2
def grid(a):
    im = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)); d = ImageDraw.Draw(im); px = J['px']
    for xm in range(int(np.ceil(J['x0'] / 10)) * 10, int(J['x0'] + J['w'] * px), 10):
        X = (xm - J['x0']) / px; strong = xm % 50 == 0
        d.line([(X, 0), (X, im.height)], fill=(0, 0, 0) if strong else (120, 120, 120), width=1)
        if strong: d.text((X + 2, 2), str(xm), fill=(0, 0, 0))
    for zm in range(int(np.floor(J['z1'] / 10)) * 10, int(J['z1'] - J['h'] * px), -10):
        Z = (J['z1'] - zm) / px; strong = zm % 50 == 0
        d.line([(0, Z), (im.width, Z)], fill=(0, 0, 0) if strong else (120, 120, 120), width=1)
        if strong: d.text((2, Z + 1), str(zm), fill=(0, 0, 0))
    return im
a, b = grid(ov), grid(df)
out = Image.new('RGB', (a.width, a.height * 2 + 6), (255, 255, 255)); out.paste(a, (0, 0)); out.paste(b, (0, a.height + 6))
out.save(os.path.join(D, g + '_trace.jpg'), quality=88)
print('sheet', g, out.size, 'side iou', round(float((rm & mm).sum() / (rm | mm).sum()), 4))
