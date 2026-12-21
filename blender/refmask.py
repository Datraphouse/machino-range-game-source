# Reference silhouette masks for the gun overlay/trace pass.
# Background = bright, low-saturation pixels connected to the image border (flood fill), so shadows/holes inside the gun stay gun.
# Run: python refmask.py   -> refs/masks/<gun>.png (white gun on black) + refs/masks/<gun>_check.jpg
import os, numpy as np
from PIL import Image, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REFS = {'pistol': 'weapons1/pistol.jpeg', 'shotgun': 'weapons1/shotgun.jpeg', 'revolver': 'weapons1/revolver.jpeg', 'rifle': 'weapons1/rifle.jpeg',
        'sniper': 'weapons1/sniper.jpeg', 'charge': 'weapons1/charge.jpeg', 'reissue': 'weapons2/first_reissue.jpg', 'defender': 'weapons2/home_defender.jpg',
        'trusted': 'weapons2/all_trusted.jpg', 'peb': 'weapons2/peb.jpg', 'response': 'weapons2/first_response.jpg'}
CUT = {'charge': 0.80}          # charge ref has a floor reflection: drop everything below this fraction of the height

def mask(path, cut=None):
    im = np.asarray(Image.open(path).convert('RGB')).astype(np.float32)
    mx, mn = im.max(2), im.min(2)
    bgcol = np.median(np.concatenate([im[:8].reshape(-1, 3), im[-8:].reshape(-1, 3), im[:, :8].reshape(-1, 3), im[:, -8:].reshape(-1, 3)]), 0)
    near = (np.abs(im - bgcol).max(2) < 34) & ((mx - mn) < 26)            # looks like background
    h, w = near.shape
    seen = np.zeros_like(near)
    def fill(stack, seen):
      n = 0
      while stack:
        y, x = stack.pop()
        if y < 0 or y >= h or x < 0 or x >= w or seen[y, x] or not near[y, x]: continue
        x0 = x
        while x0 > 0 and near[y, x0 - 1] and not seen[y, x0 - 1]: x0 -= 1
        x1 = x
        while x1 < w - 1 and near[y, x1 + 1] and not seen[y, x1 + 1]: x1 += 1
        seen[y, x0:x1 + 1] = True; n += x1 - x0 + 1
        for yy in (y - 1, y + 1):
            if 0 <= yy < h:
                row = near[yy, x0:x1 + 1] & ~seen[yy, x0:x1 + 1]
                for xx in np.nonzero(row)[0]: stack.append((yy, x0 + xx))
      return n
    fill([(0, x) for x in range(w)] + [(h - 1, x) for x in range(w)] + [(y, 0) for y in range(h)] + [(y, w - 1) for y in range(h)], seen)
    # enclosed openings (trigger guards, thumbholes, skeleton frames): background-coloured islands bigger than 0.08% of the image
    left = near & ~seen
    for y, x in zip(*np.nonzero(left[::3, ::3])):
        y, x = y * 3, x * 3
        if seen[y, x] or not near[y, x]: continue
        tmp = seen.copy(); n = fill([(y, x)], tmp)
        if n > h * w * 0.0008: seen = tmp
        else: seen[y, x] = False
    m = ~seen
    if cut: m[int(h * cut):] = False
    img = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(5))
    return img

if __name__ == '__main__':
    out = os.path.join(ROOT, 'refs', 'masks'); os.makedirs(out, exist_ok=True)
    for g, p in REFS.items():
        m = mask(os.path.join(ROOT, 'refs', p), CUT.get(g)); m.save(os.path.join(out, g + '.png'))
        src = Image.open(os.path.join(ROOT, 'refs', p)).convert('RGB')
        tint = Image.new('RGB', src.size, (255, 0, 80)); chk = Image.composite(Image.blend(src, tint, 0.45), src, m)
        chk.thumbnail((700, 700)); chk.save(os.path.join(out, g + '_check.jpg'))
        print(g, m.size, round(np.asarray(m).mean() / 255, 3))
