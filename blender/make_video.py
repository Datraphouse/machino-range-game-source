# Process video frames: renders/video/frames/00000.png ... (1280x720 @30fps), then encode with encode_video.py in Blender.
# Inputs: refs/<ref>, renders/video/<gid>_before.jpg / _after.jpg (trace sheets), renders/video/<gid>_profiles.jpg (optional),
#         renders/video/game_<gid>.jpg (in-game shot), renders/video/scores.json {gid: [before_side, after_side, before_persp, after_persp]}
import os, json, glob
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = os.path.join(ROOT, 'renders', 'video'); F = os.path.join(V, 'frames')
os.makedirs(F, exist_ok=True)
for f in glob.glob(os.path.join(F, '*.png')): os.remove(f)
W, H, FPS = 1280, 720, 30
def font(sz, bold=False):
    for n in (('arialbd.ttf' if bold else 'arial.ttf'), 'segoeui.ttf'):
        try: return ImageFont.truetype(n, sz)
        except Exception: pass
    return ImageFont.load_default()
F1, F2, F3 = font(46, True), font(26, True), font(20)
REFS = {'pistol': 'weapons1/pistol.jpeg', 'shotgun': 'weapons1/shotgun.jpeg', 'revolver': 'weapons1/revolver.jpeg', 'rifle': 'weapons1/rifle.jpeg',
        'sniper': 'weapons1/sniper.jpeg', 'charge': 'weapons1/charge.jpeg', 'reissue': 'weapons2/first_reissue.jpg', 'defender': 'weapons2/home_defender.jpg',
        'trusted': 'weapons2/all_trusted.jpg', 'peb': 'weapons2/peb.jpg', 'response': 'weapons2/first_response.jpg'}
NAMES = {'rifle': 'MILITARY assault rifle', 'shotgun': "KNOCK 'EM DEAD shotgun", 'charge': 'ANTIMATTER charge rifle', 'revolver': 'BIG DADDY revolver',
         'pistol': 'SIDEARM 09 pistol', 'reissue': 'FIRST REISSUE', 'defender': 'HOME DEFENDER', 'trusted': 'ALL-TRUSTED', 'peb': 'P.E.B.',
         'response': 'FIRST RESPONSE', 'sniper': 'RAMPAGER sniper (kept as is)'}
ORDER = ['rifle', 'shotgun', 'charge', 'revolver', 'pistol', 'reissue', 'defender', 'trusted', 'peb', 'response']
SC = json.load(open(os.path.join(V, 'scores.json'))) if os.path.exists(os.path.join(V, 'scores.json')) else {}
n = [0]
def emit(img, secs):
    for _ in range(int(secs * FPS)): img.save(os.path.join(F, '%05d.png' % n[0]), compress_level=1); n[0] += 1
def fit(im, box):
    bw, bh = box; im = im.convert('RGB'); s = min(bw / im.width, bh / im.height); return im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)
def card(title, sub=None, img=None, bg=(18, 20, 24), body=None, tag=None):
    c = Image.new('RGB', (W, H), bg); d = ImageDraw.Draw(c)
    if img is not None:
        f = fit(img, (W - 60, H - 150)); c.paste(f, ((W - f.width) // 2, 110 + (H - 150 - f.height) // 2))
    d.rectangle((0, 0, W, 96), fill=(10, 11, 14)); d.text((30, 14), title, font=F2, fill=(255, 205, 90))
    if sub: d.text((30, 54), sub, font=F3, fill=(220, 222, 228))
    if tag: tw = d.textlength(tag, font=F2); d.rectangle((W - tw - 46, 22, W - 18, 70), fill=(40, 120, 70)); d.text((W - tw - 32, 30), tag, font=F2, fill=(255, 255, 255))
    if body:
        y = 140
        for line in body: d.text((80, y), line, font=F3 if not line.startswith('#') else F2, fill=(230, 232, 236) if not line.startswith('#') else (255, 205, 90)); y += 40
    return c
def xfade(a, b, secs):
    k = int(secs * FPS)
    for i in range(k): Image.blend(a, b, (i + 1) / k).save(os.path.join(F, '%05d.png' % n[0]), compress_level=1); n[0] += 1
def load(p): return Image.open(p) if os.path.exists(p) else None

t = card('', None); d = ImageDraw.Draw(t)
d.text((80, 230), 'Rebuilding the weapons from their reference images', font=F1, fill=(255, 255, 255))
d.text((80, 300), 'Trace -> rebuild / conform -> compare -> bake -> in game', font=F2, fill=(255, 205, 90))
d.text((80, 360), '10 guns rebuilt  -  Rampager sniper kept as it was', font=F3, fill=(200, 202, 208))
emit(t, 3.0)
emit(card('How it works', None, body=[
    '#1. Camera match',
    'A Blender camera is fitted so the model lines up with the angled reference photo.',
    '#2. Unwrap the photo into a true side view (0.5 mm per pixel)',
    'Every point of the side plane is projected through that camera into the photo.',
    '#3. Trace and rebuild',
    'Part outlines (with their openings) are traced off the photo and extruded into new shells,',
    'or each part is reshaped column-by-column so its side silhouette matches - details kept.',
    '#4. Measure, bake 2048 px textures, export, check in game',
    'Red = the reference has gun the model lacks.  Cyan = the model sticks out past the reference.']), 9.0)
prof = load(os.path.join(ROOT, 'renders', 'trace', 'rifle_profiles.jpg'))
for gi, g in enumerate(ORDER):
    s = SC.get(g, [None] * 4); fmt = lambda v: '-' if v is None else '%.2f' % v
    ref = load(os.path.join(ROOT, 'refs', REFS[g])); bef = load(os.path.join(V, g + '_before.jpg')); aft = load(os.path.join(V, g + '_after.jpg')); game = load(os.path.join(V, 'game_' + g + '.jpg'))
    hdr = '%d/10  %s' % (gi + 1, NAMES[g])
    c0 = card(hdr, 'Reference image', ref); emit(c0, 1.8)
    if g == 'rifle' and prof is not None:
        c1 = card(hdr, 'Part outlines traced off the unwrapped reference (stock, grip, receiver, handguard, mag, optic, muzzle)', prof); xfade(c0, c1, 0.5); emit(c1, 2.5); c0 = c1
    if bef is not None:
        cb = card(hdr, 'BEFORE: old model under the reference (top) and difference (bottom)', bef, tag='side %s' % fmt(s[0])); xfade(c0, cb, 0.5); emit(cb, 2.2); c0 = cb
    if aft is not None:
        ca = card(hdr, 'AFTER: rebuilt / conformed model against the same frozen reference', aft, tag='side %s' % fmt(s[1])); xfade(c0, ca, 0.8); emit(ca, 2.5); c0 = ca
    if game is not None:
        cg = card(hdr, 'In game (Machino range, first person, 2048 px textures)', game, tag='3/4 view %s -> %s' % (fmt(s[2]), fmt(s[3]))); xfade(c0, cg, 0.5); emit(cg, 2.2)
allg = load(os.path.join(V, 'game_all.jpg'))
if allg is not None: emit(card('All guns in game', 'Rampager sniper unchanged, the other ten rebuilt', allg), 4.0)
rows = ['#Silhouette match (1.00 = perfect)          side view      3/4 photo view']
for g in ORDER:
    s = SC.get(g)
    if s: rows.append('%-28s  %.2f -> %.2f      %.2f -> %.2f' % (NAMES[g][:28], s[0] or 0, s[1] or 0, s[2] or 0, s[3] or 0))
rows.append('Not a 1:1 match: the photos are angled, so a true side view can only be estimated.')
emit(card('Results', None, body=rows), 6.0)
print('frames', n[0], 'seconds', n[0] / FPS)
