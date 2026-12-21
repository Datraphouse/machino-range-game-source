# composite: python -I leg_ovc.py id "<ref>"  -> renders/trace/<id>_ov.jpg (top: 50/50 overlay, bottom: silhouette diff)
import sys, os, numpy as np
from PIL import Image
g, ref = sys.argv[1], sys.argv[2]
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'renders', 'trace')
r = np.asarray(Image.open(ref).convert('RGB')).astype(np.float32) / 255
m = np.asarray(Image.open(os.path.join(D, g + '_ovm.png')).convert('RGBA')).astype(np.float32) / 255
h, w = min(r.shape[0], m.shape[0]), min(r.shape[1], m.shape[1]); r, m = r[:h, :w], m[:h, :w]
ma = m[..., 3] > 0.5; ra = r.min(2) < float(sys.argv[3]) if len(sys.argv) > 3 else r.min(2) < 0.93
ov = r.copy(); ov[ma] = r[ma] * 0.5 + m[ma, :3] * 0.5
df = np.full_like(r, 0.95); df[ra & ma] = 0.55; df[ra & ~ma] = (1, 0.2, 0.2); df[ma & ~ra] = (0.1, 0.8, 1)
out = np.concatenate([ov, np.ones((6, w, 3)), df], 0)
Image.fromarray((out * 255).astype(np.uint8)).save(os.path.join(D, g + '_ov.jpg'), quality=85)
print('IOU', round(float((ra & ma).sum() / (ra | ma).sum()), 3), 'ref-only', int((ra & ~ma).sum()), 'model-only', int((ma & ~ra).sum()))
