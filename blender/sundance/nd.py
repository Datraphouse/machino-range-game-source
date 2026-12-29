import numpy as np
def gaussian_filter(a, s):
    r = int(3 * s + 1); k = np.exp(-.5 * (np.arange(-r, r + 1) / s)**2); k /= k.sum()
    for ax in (0, 1):
        p = np.pad(a, [(r, r) if i == ax else (0, 0) for i in range(2)], mode='edge'); out = 0
        for i, w in enumerate(k): out = out + w * np.take(p, np.arange(i, i + a.shape[ax]), axis=ax)
        a = out
    return a
def map_coordinates(im, c, order=1):
    y, x = c; y0 = np.clip(np.floor(y).astype(int), 0, im.shape[0] - 2); x0 = np.clip(np.floor(x).astype(int), 0, im.shape[1] - 2); fy, fx = y - y0, x - x0
    return (im[y0, x0] * (1 - fx) + im[y0, x0 + 1] * fx) * (1 - fy) + (im[y0 + 1, x0] * (1 - fx) + im[y0 + 1, x0 + 1] * fx) * fy
def zoom(a, f, order=1, **k):
    f = f if isinstance(f, tuple) else (f, f); H, W = round(a.shape[0] * f[0]), round(a.shape[1] * f[1]); y, x = np.meshgrid(np.linspace(0, a.shape[0] - 1, H), np.linspace(0, a.shape[1] - 1, W), indexing='ij'); return map_coordinates(a, (y, x))
