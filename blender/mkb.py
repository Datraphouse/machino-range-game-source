# make build_<id>.py from the build_smx.py skeleton.  from mkb import mk
import re
BASE = {'pin': ('#7d8286', '#6b7074', .9, .32, '#c4c9cd', .5, .3, .3, 0), 'edg': ('#8f979f', '#7d858d', .8, .38, '#c2c9cf', .3, .2, .1, 0), 'dk': ('#1e2022', '#191b1d', .4, .55, '#565a5e', .4, .2, .4, .05), 'blk': ('#0e0f10', '#0b0c0d', .3, .6, '#303234', .3, .1, .2, 0), 'gun2': ('#292929', '#222222', .9, .36, '#7b7a75', .6, .4, .4, .05), 'stl': ('#4d5257', '#42474c', .9, .34, '#a6acb2', .5, .3, .4, .03), 'wh': ('#d3d7d4', '#c6cac7', 0.0, .5, '#8d958f', .3, .4, .25, .1),
        'gy': ('#3b3f43', '#34383c', .6, .44, '#858b90', .45, .3, .35, .04), 'gy2': ('#292c2f', '#232629', .5, .5, '#6d7277', .4, .25, .35, .04), 'gy3': ('#5a6066', '#4d5358', .75, .38, '#a9afb5', .5, .3, .35, .03), 'cop': ('#6b4a36', '#593c2b', .9, .36, '#b98a68', .5, .3, .35, .04), 'rub': ('#2b2d2f', '#25272a', 0.0, .72, '#55595c', .4, .2, .4, .03)}
def mk(gid, head, px, c0, scale, shots, groups, R, glow, seed):
    s = open('build_smx.py', encoding='utf8').read(); s = s[s.index('import os, math'):]
    s = '# ' + head + ' Parts in %s_parts.py. Old version: build_%s_v1.py.\n' % (gid, gid) + s
    s = s.replace("'smx', 'assets_uc_smx', 'smx.glb'", "'%s', 'assets_uc_%s', '%s.glb'" % (gid, gid, gid)).replace('smx_parts', gid + '_parts').replace("run(build_all, 'smx')", "run(build_all, '%s')" % gid).replace('206, 397, 0.47', '%s, %s, %s' % px).replace('9981', str(9000 + seed))
    s = re.sub(r"C0 = .*", "C0 = %r" % (c0,), s, count=1)
    for a in 'xyz': s = s.replace('d%s * 1.28' % a, 'd%s * %s' % (a, scale))
    s = re.sub(r"'zmid': .*?\}", ', '.join("'%s': %r" % kv for kv in shots.items()) + '}', s, count=1)
    s = re.sub(r"GROUPS = \{.*\}", "GROUPS = %r" % groups, s)
    i = s.index("    M['gn'] = wornH('smx_gn'"); e = s.index('\n', s.index("    energy('lens'", i)); R = dict(BASE, **R)
    t = '\n'.join("    M['%s'] = wornH('%s_%s', '%s', '%s', metal=%s, rough=%s, wear='%s', edge=%s, scratch=%s, dirt=%s, patch=%s, seed=%d)" % ((k, gid, k) + v + (seed * 100 + n,)) for n, (k, v) in enumerate(R.items()))
    t += "\n    M['gd2'] = M['gy2']\n    " + '; '.join("energy('%s', '%s', %s)" % ((k,) + v) for k, v in dict({'lens': ('#34423c', .12), 'vg': ('#ff4a30', 1.8), 'cy': ('#7fd8d8', 1.0), 'tp': ('#ff5a40', 2.4)}, **glow).items())
    open('build_%s.py' % gid, 'w', encoding='utf8').write(s[:i] + t + s[e:])
