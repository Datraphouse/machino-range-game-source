# Speedster-style finishing helpers for the fen/mk-based guns: slotted screws with a dark ring, rivet rows, trim loops.
def sscrew(u, v, r, s, y, m=None, slot=True):
    m = m or M['gun']; o = [yc(u, v, r * 1.25, s, y - 2, y + .25, M['blk'], 18), yc(u, v, r, s, y - 2, y + .9, m, 18)]
    if slot: a = (u * 7 + v * 3) % 180 * math.pi / 180; o.append(plt(stroke([(u - r * .8 * math.cos(a), v - r * .8 * math.sin(a)), (u + r * .8 * math.cos(a), v + r * .8 * math.sin(a))], max(.8, r * .32)), s, y + .95, M['blk'], .1))
    return o
def srow(u0, u1, v, n, r, y, m=None):
    o = []
    for s in (1, -1):
        for k in range(n): o += sscrew(u0 + (u1 - u0) * k / max(1, n - 1), v, r, s, y, m, slot=False)
    return o
