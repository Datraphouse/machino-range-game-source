# tileable engraving + carbon weave masks (own art), 64 mm tile at 16 px/mm. white = raised metal, black = cut ground
import math, random, sys
from PIL import Image, ImageDraw, ImageFilter
N, SS = 1024, 2; W = N * SS
def tile(seed, rmax, rmin, lw):
    rnd = random.Random(seed); im = Image.new('L', (W, W), 18); d = ImageDraw.Draw(im); C = []; k = W / 64
    td = lambda a, b: min(abs(a - b), 64 - abs(a - b))
    for r0 in [rmax * (rmin / rmax) ** (i / 7) for i in range(8)]:
        for _ in range(900):
            u, v = rnd.uniform(0, 64), rnd.uniform(0, 64)
            if all(math.hypot(td(u, a), td(v, b)) > r0 + q - .15 for a, b, q in C): C.append((u, v, r0))
    def stroke(P, w0, w1, c):
        for i, (x, y) in enumerate(P):
            w = (w0 + (w1 - w0) * i / len(P)) * k / 2
            for ox in (-64, 0, 64):
                for oy in (-64, 0, 64):
                    X, Y = (x + ox) * k, (y + oy) * k
                    if -20 < X < W + 20 and -20 < Y < W + 20: d.ellipse((X - w, Y - w, X + w, Y + w), fill=c)
    for j, (u, v, r) in enumerate(C):
        s = 1 if j % 2 else -1; a0 = rnd.uniform(0, 6.28); T = 1.9 if r > rmin * 1.6 else 1.2
        sp = lambda t, g=1: (u + r * g * (1 - .86 * t) * math.cos(a0 + s * 6.283 * T * t), v + r * g * (1 - .86 * t) * math.sin(a0 + s * 6.283 * T * t)); n = int(60 + r * 60)
        stroke([sp(i / n) for i in range(n)], lw * min(1.5, .6 + r / 4), lw * .5, 225)
        stroke([sp(i / n, .985) for i in range(n)], lw * .16, lw * .1, 120)
        near = sorted(C, key=lambda c: math.hypot(td(u, c[0]), td(v, c[1])) - c[2])[1:3]
        for a, b, q in near:                                               # vine joining the touching scrolls
            du = (a - u + 32) % 64 - 32; dv = (b - v + 32) % 64 - 32; L = math.hypot(du, dv); nx, ny = -dv / L, du / L; e = min(r, q) * .55 * s
            stroke([(u + du * t + nx * e * math.sin(6.283 * t), v + dv * t + ny * e * math.sin(6.283 * t)) for t in [.25 + .5 * i / 40 for i in range(41)]], lw * .7, lw * .5, 190)
    return im.filter(ImageFilter.GaussianBlur(1.2)).resize((N, N), Image.LANCZOS)
tile(7, 5.2, 1.0, .62).save('../refs/myth/tile_scroll.png'); tile(11, 2.6, .7, .42).save('../refs/myth/tile_fine.png')
c = Image.new('L', (N, N)); p = c.load(); t = 32                              # 2x2 twill, 2 mm tows
for y in range(N):
    for x in range(N):
        a, b = x // t, y // t; warp = (a + b) % 4 < 2; f = ((x if warp else y) % t) / t; g = math.sin(math.pi * f) ** .6; p[x, y] = int((70 if warp else 30) + (110 if warp else 55) * g * (.8 + .2 * math.sin((y if warp else x) * .9)))
c.save('../refs/myth/tile_carbon.png')
