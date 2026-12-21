# Reference trace pass for guns (the Machino "x-ray overlay" method, adapted to perspective product shots).
# 1. camera match: search yaw / pitch / roll / lens so the model's silhouette best covers the reference silhouette (IoU)
# 2. render the model from that camera, lay the reference over it at 50% (overlay.jpg) and a silhouette difference
#    (diff.jpg: red = reference has material the model lacks, cyan = model sticks out where the reference has none)
# Run: blender -b <gun>.blend --python gun_trace.py -- <gid> [refit]      -> renders/trace/<gid>_*.jpg / .json
import bpy, os, sys, json, math, numpy as np
from mathutils import Vector, Euler, Matrix
ARGS = sys.argv[sys.argv.index('--') + 1:]
GID = ARGS[0]; REFIT = 'refit' in ARGS
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, 'renders', 'trace'); os.makedirs(OUT, exist_ok=True)
REFS = {'pistol': 'weapons1/pistol.jpeg', 'shotgun': 'weapons1/shotgun.jpeg', 'revolver': 'weapons1/revolver.jpeg', 'rifle': 'weapons1/rifle.jpeg',
        'sniper': 'weapons1/sniper.jpeg', 'charge': 'weapons1/charge.jpeg', 'reissue': 'weapons2/first_reissue.jpg', 'defender': 'weapons2/home_defender.jpg',
        'trusted': 'weapons2/all_trusted.jpg', 'peb': 'weapons2/peb.jpg', 'response': 'weapons2/first_response.jpg'}
HIDE = ('Case', 'Shell', 'Round', 'Grenade', 'Cell', 'rr', 'rs')
sc = bpy.context.scene

def load_png(path):
    im = bpy.data.images.load(path, check_existing=False); w, h = im.size
    a = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(a); bpy.data.images.remove(im)
    return a.reshape(h, w, 4)[::-1]                                     # top row first

# reference mask (white gun on black), downsampled for fitting
rm = load_png(os.path.join(ROOT, 'refs', 'masks', GID + '.png'))[..., 0] > 0.5
RH, RW = rm.shape; FS = 260 / RH                                         # fitting resolution: 260 px tall
fy = (np.arange(int(RH * FS)) / FS).astype(int); fx = (np.arange(int(RW * FS)) / FS).astype(int)
RF = rm[np.ix_(fy, fx)]; FH, FW = RF.shape
ry, rx = np.nonzero(RF); R_C = np.array([rx.mean(), ry.mean()]); R_S = math.sqrt(RF.sum())

# scene: visible gun meshes only
meshes = []
for o in sc.objects:
    if o.type != 'MESH': continue
    hide = any(o.name.startswith(h) for h in HIDE) or max(o.dimensions) > 2.0
    o.hide_render = hide
    if not hide: meshes.append(o)
for o in sc.objects:
    if o.type == 'LIGHT': o.hide_render = True
bpy.context.view_layer.update()
pts = [o.matrix_world @ Vector(c) for o in meshes for c in o.bound_box]
lo = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts))); hi = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
CEN = (lo + hi) / 2; SIZE = (hi - lo).length
cam_d = bpy.data.cameras.new('trace'); cam = bpy.data.objects.new('trace', cam_d); sc.collection.objects.link(cam); sc.camera = cam
cam_d.sensor_width = 36
sc.render.engine = 'BLENDER_WORKBENCH'
sh = sc.display.shading; sh.light = 'FLAT'; sh.color_type = 'SINGLE'; sh.single_color = (1, 1, 1)
sh.show_object_outline = False; sh.show_cavity = False; sh.show_shadows = False
try: sc.display.render_aa = 'OFF'
except Exception: pass
if not sc.world: sc.world = bpy.data.worlds.new('trace')
sc.world.use_nodes = False; sc.world.color = (0, 0, 0)
sh.background_type = 'WORLD' if hasattr(sh, 'background_type') else None
sc.render.film_transparent = False; sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'
sc.view_settings.view_transform = 'Standard'
TMP = os.path.join(OUT, '_tmp_%s.png' % GID)

def place(p):                     # p = [yaw, pitch, roll, lens]; yaw 0 = looking at the gun's left side (+Y), barrel to the left
    yaw, pitch, roll, lens = p
    cam_d.lens = lens; fov = 2 * math.atan(18 / lens)
    d = SIZE * 0.62 / math.tan(fov / 2)
    v = Vector((math.sin(math.radians(yaw)) * math.cos(math.radians(pitch)), math.cos(math.radians(yaw)) * math.cos(math.radians(pitch)), math.sin(math.radians(pitch))))
    cam.location = CEN + v * d
    q = (-v).to_track_quat('-Z', 'Y'); cam.rotation_euler = q.to_euler()
    cam.rotation_euler.rotate_axis('Z', math.radians(roll))
    cam_d.clip_start = d * 0.05; cam_d.clip_end = d * 4

def render_mask(p, w=400):
    place(p); sc.render.resolution_x = w; sc.render.resolution_y = int(w * RH / RW); sc.render.resolution_percentage = 100
    sc.render.filepath = TMP; bpy.ops.render.render(write_still=True)
    return load_png(TMP)[..., 0] > 0.5

def fit2d(M):
    """best similarity (scale, dx, dy) mapping model mask M onto the fitting-size ref mask; returns iou, (s, c_model, c_ref)"""
    my, mx = np.nonzero(M)
    if len(mx) < 50: return 0, None
    Mc = np.array([mx.mean(), my.mean()]); s0 = R_S / math.sqrt(M.sum())
    gy, gx = np.mgrid[0:FH, 0:FW]; best = (0, None)
    for ds in (0.94, 0.97, 1.0, 1.03, 1.06):
        s = s0 * ds
        for ox in (-4, -2, 0, 2, 4):
            for oy in (-4, -2, 0, 2, 4):
                c = R_C + (ox, oy)
                u = ((gx - c[0]) / s + Mc[0]).astype(int); v = ((gy - c[1]) / s + Mc[1]).astype(int)
                ok = (u >= 0) & (u < M.shape[1]) & (v >= 0) & (v < M.shape[0])
                W = np.zeros_like(RF); W[ok] = M[v[ok], u[ok]]
                iou = (W & RF).sum() / max(1, (W | RF).sum())
                if iou > best[0]: best = (iou, (s, Mc, c))
    return best

cache = {}
def score(p):
    k = tuple(round(x, 2) for x in p)
    if k not in cache: cache[k] = fit2d(render_mask(p, 360))
    return cache[k]

pfile = os.path.join(OUT, GID + '_cam.json')
FIT2D = None
if os.path.exists(pfile) and not REFIT:
    _pj = json.load(open(pfile)); P = _pj['cam']; FIT2D = _pj.get('fit2d')
    if FIT2D and 'cen' in FIT2D: CEN = Vector(FIT2D['cen']); SIZE = FIT2D['size']; cache.clear()
else:
    best = (-1, None)
    for yaw in range(-60, 61, 12):
        for pitch in (-6, 4, 14, 24, 34):
            for flip in (0, 180):
                p = [yaw + flip, pitch, 0, 50]; s = score(p)[0]
                if s > best[0]: best = (s, p)
    P = best[1]; steps = [6, 5, 4, 15]
    for it in range(7):                      # coordinate descent, halving steps
        moved = False
        for i in range(4):
            for sgn in (1, -1):
                q = list(P); q[i] += sgn * steps[i]
                if i == 3: q[3] = min(max(q[3], 18), 200)
                if score(q)[0] > score(P)[0] + 1e-4: P = q; moved = True
        if not moved: steps = [s / 2 for s in steps]
    print('FIT', GID, P, round(score(P)[0], 4))

# final images at reference resolution
iou, (s, Mc, c) = score(P)
if FIT2D: s, Mc, c = FIT2D['s'], np.array(FIT2D['Mc']), np.array(FIT2D['c'])     # frozen: the reference stays put in mm while the model changes
FIT2D = {'s': float(s), 'Mc': [float(v) for v in Mc], 'c': [float(v) for v in c], 'cen': list(CEN), 'size': SIZE}
FR = 1100
M = render_mask(P, FR); MS = FR / 360.0
# shaded beauty-ish workbench render, same camera
sh.light = 'STUDIO'; sh.color_type = 'SINGLE'; sh.single_color = (0.25, 0.5, 1.0); sh.show_cavity = True; sh.cavity_type = 'BOTH'; sh.show_object_outline = True
sc.world.color = (0.9, 0.9, 0.9)
sc.render.resolution_x = FR; sc.render.resolution_y = int(FR * RH / RW); sc.render.filepath = TMP; place(P); bpy.ops.render.render(write_still=True)
SHD = load_png(TMP)[..., :3]
json.dump({'cam': P, 'iou': round(float(iou), 4), 'fit2d': FIT2D}, open(pfile, 'w'))
# warp model images onto the full-res reference canvas
S = s / FS
gy, gx = np.mgrid[0:RH, 0:RW]
u = (((gx - c[0] / FS) / S + Mc[0]) * MS).astype(int); v = (((gy - c[1] / FS) / S + Mc[1]) * MS).astype(int)
ok = (u >= 0) & (u < M.shape[1]) & (v >= 0) & (v < M.shape[0])
MW = np.zeros((RH, RW), bool); MW[ok] = M[v[ok], u[ok]]
SW = np.ones((RH, RW, 3), np.float32) * 0.9; SW[ok] = SHD[v[ok], u[ok]]
refimg = bpy.data.images.load(os.path.join(ROOT, 'refs', REFS[GID])); ra = np.empty(RW * RH * 4, np.float32); refimg.pixels.foreach_get(ra)
REF = ra.reshape(RH, RW, 4)[::-1, :, :3]
def save(arr, name):
    im = bpy.data.images.new(name, RW, RH); a = np.ones((RH, RW, 4), np.float32); a[..., :3] = np.clip(arr, 0, 1)
    im.pixels.foreach_set(a[::-1].ravel()); im.filepath_raw = os.path.join(OUT, name); im.file_format = 'JPEG'; im.save()
save(SW * 0.45 + REF * 0.55, GID + '_overlay.jpg')
D = np.ones((RH, RW, 3), np.float32) * 0.12
D[MW & rm] = (0.55, 0.55, 0.55); D[rm & ~MW] = (1.0, 0.15, 0.15); D[MW & ~rm] = (0.1, 0.9, 1.0)
D = D * 0.75 + REF * 0.25
save(D, GID + '_diff.jpg')
miss = (rm & ~MW).sum() / rm.sum(); extra = (MW & ~rm).sum() / rm.sum()
print('TRACE', GID, 'iou', round(float((MW & rm).sum() / (MW | rm).sum()), 4), 'missing', round(float(miss), 3), 'extra', round(float(extra), 3), 'cam', [round(x, 1) for x in P])

# ---------------------------------------------------------------- rectified side trace (mm grid, gun mid-plane y = 0)
# every point (x, 0, z) of the side plane is projected through the matched camera into the reference -> the reference
# "unwrapped" onto the side view at true mm scale; the model's ortho side render sits under it.
PX = 0.5                                                     # mm per pixel
X0, X1 = lo.x * 1000 - 25, hi.x * 1000 + 25; Z0, Z1 = lo.z * 1000 - 25, hi.z * 1000 + 25
SWD, SHT = int((X1 - X0) / PX), int((Z1 - Z0) / PX)
xs = X0 + (np.arange(SWD) + 0.5) * PX; zs = Z1 - (np.arange(SHT) + 0.5) * PX
GX, GZ = np.meshgrid(xs / 1000, zs / 1000)
place(P); bpy.context.view_layer.update()
W0, H0 = 360, int(360 * RH / RW)
dg = bpy.context.evaluated_depsgraph_get()
PM = np.array(cam.calc_matrix_camera(dg, x=W0, y=H0)) @ np.array(cam.matrix_world.inverted())
pts = np.stack([GX.ravel(), np.zeros(GX.size), GZ.ravel(), np.ones(GX.size)])
cp = PM @ pts; nx = cp[0] / cp[3]; ny = cp[1] / cp[3]
u0 = (nx * 0.5 + 0.5) * W0; v0 = (1 - (ny * 0.5 + 0.5)) * H0             # pixel in the 360-wide fit render
rx = ((u0 - Mc[0]) * s + c[0]) / FS; ry = ((v0 - Mc[1]) * s + c[1]) / FS    # pixel in the full reference
ok = (rx >= 0) & (rx < RW - 1) & (ry >= 0) & (ry < RH - 1)
ri = np.clip(ry.astype(int), 0, RH - 1); rj = np.clip(rx.astype(int), 0, RW - 1)
SIDE_REF = np.ones((GX.size, 3), np.float32); SIDE_REF[ok] = REF[ri[ok], rj[ok]]
SIDE_RM = np.zeros(GX.size, bool); SIDE_RM[ok] = rm[ri[ok], rj[ok]]
SIDE_REF = SIDE_REF.reshape(SHT, SWD, 3); SIDE_RM = SIDE_RM.reshape(SHT, SWD)
# model ortho side views (camera on +Y looking -Y: +X to the LEFT, so flip to put the muzzle on the right like the mm grid)
cam_d.type = 'ORTHO'; cam_d.ortho_scale = (X1 - X0) / 1000
cam.location = Vector(((X0 + X1) / 2000, 2.0, (Z0 + Z1) / 2000)); cam.rotation_euler = Euler((math.pi / 2, 0, math.pi))
cam_d.clip_start = 0.01; cam_d.clip_end = 5
sc.render.resolution_x = SWD; sc.render.resolution_y = SHT
sh.light = 'FLAT'; sh.color_type = 'SINGLE'; sh.single_color = (1, 1, 1); sh.show_cavity = False; sh.show_object_outline = False; sc.world.color = (0, 0, 0)
sc.render.filepath = TMP; bpy.ops.render.render(write_still=True); SIDE_MM = load_png(TMP)[..., 0] > 0.5
sh.light = 'STUDIO'; sh.color_type = 'SINGLE'; sh.single_color = (0.25, 0.5, 1.0); sh.show_cavity = True; sh.show_object_outline = True; sc.world.color = (0.92, 0.92, 0.92)
bpy.ops.render.render(write_still=True); SIDE_SH = load_png(TMP)[..., :3]
cam_x_left = True
def savearr(arr, name):
    h, w = arr.shape[:2]; im = bpy.data.images.new(name, w, h); a = np.ones((h, w, 4), np.float32); a[..., :3] = np.clip(arr, 0, 1)
    im.pixels.foreach_set(a[::-1].ravel()); im.filepath_raw = os.path.join(OUT, name); im.file_format = 'PNG'; im.save()
savearr(SIDE_REF, GID + '_side_ref.png'); savearr(SIDE_SH, GID + '_side_model.png')
savearr(np.repeat(SIDE_RM[..., None], 3, 2).astype(np.float32), GID + '_side_refmask.png'); savearr(np.repeat(SIDE_MM[..., None], 3, 2).astype(np.float32), GID + '_side_modelmask.png')
json.dump({'cam': P, 'iou': round(float(iou), 4), 'fit2d': FIT2D, 'side': {'x0': X0, 'z1': Z1, 'px': PX, 'w': SWD, 'h': SHT, 'model_x_flipped': True}}, open(pfile, 'w'))
si = (SIDE_RM & SIDE_MM).sum() / max(1, (SIDE_RM | SIDE_MM).sum())
print('SIDE', GID, 'iou', round(float(si), 4), 'size_mm', round(X1 - X0), round(Z1 - Z0))
