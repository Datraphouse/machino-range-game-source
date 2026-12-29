# wear shaders: reuses NT + worn() from build_gun.py (positions in mm) with leather/suede/knit patterns
from math import radians
BAKE = {}
_src = open(os.path.join(ROOT, 'blender', 'build_gun.py'), encoding='utf8').read().split('\n')
_a = next(i for i, l in enumerate(_src) if l.startswith('def lin(')); _b = next(i for i, l in enumerate(_src) if l.startswith('def frame_custom')); exec('\n'.join(_src[_a:_b]).replace("geo.outputs['True Normal']", "geo.outputs['Normal']"))
def _vor(nt, v, scale, feat='DISTANCE_TO_EDGE'):
    n = nt.node('ShaderNodeTexVoronoi'); n.feature = feat; nt.t.links.new(v, n.inputs['Vector']); n.inputs['Scale'].default_value = scale; return n.outputs['Distance']
def _off(nt, P, o): return nt.vmath('ADD', P, o).outputs[0]
def leatherc(c1, c2, c3, grain=.5, crease=.5, big=.5):
    """pebbled grain, long crackle creases, rubbed light patches (c3) and dark soaked areas (c2)"""
    def f(nt, c):
        P = c['Ps']; g = nt.mr(_vor(nt, P, .62), 0, .16)
        wv = nt.comb(nt.mul(nt.sub(nt.noise(P, .05), .5), 26.), nt.mul(nt.sub(nt.noise(_off(nt, P, (50, 9, 3)), .05), .5), 26.), nt.mul(nt.sub(nt.noise(_off(nt, P, (7, 90, 31)), .05), .5), 26.))
        w = nt.vmath('ADD', P, wv).outputs[0]
        cr = nt.sub(1., nt.mr(_vor(nt, w, .055), 0, .022)); cr = nt.mul(cr, nt.mr(nt.noise(P, .022, 3), .46, .62)); rub = nt.mul(nt.mr(nt.noise(P, .016, 6, .68), .47, .72), big); dk = nt.mr(nt.noise(P, .009, 4), .42, .68)
        b = nt.mixc(nt.mul(dk, .75), lin(c1), lin(c2)); b = nt.mixc(rub, b, lin(c3)); b = nt.mixc(nt.mul(cr, .55 * crease), b, lin(c2)); b = nt.mixc(nt.mul(nt.sub(1., g), .28 * grain), b, lin(c2))
        return dict(base=b, bump=nt.sub(nt.mul(g, .075 * grain), nt.mul(cr, .22 * crease)))
    return f
def suedec(c1, c2, c3):
    def f(nt, c):
        P = c['Ps']; n = nt.noise(P, 1.5, 4, .75); b = nt.mixc(nt.mr(nt.noise(P, .03, 6, .7), .35, .68), lin(c1), lin(c2)); b = nt.mixc(nt.mul(nt.mr(n, .5, .75), .35), b, lin(c3)); return dict(base=b, bump=nt.mul(n, .12))
    return f
def wovenc(c1, c2, f1=1.3):
    """fine twill"""
    def f(nt, c):
        x, y, z = c['x'], c['y'], c['z']; a = nt.math('SINE', nt.mul(nt.add(nt.add(x, y), z), f1 * 2)); b = nt.math('SINE', nt.mul(nt.sub(nt.add(x, y), z), f1 * 2)); w = nt.mr(nt.mul(a, b), -.6, .6)
        return dict(base=nt.mixc(w, lin(c2), lin(c1)), bump=nt.mul(w, .10))
    return f
def knurlc(c1, c2):
    def f(nt, c):
        a = nt.math('SINE', nt.mul(nt.add(nt.mul(c['y'], .45), c['z']), 5.2)); a = nt.mul(a, nt.mr(nt.math('SINE', nt.mul(nt.add(c['x'], nt.mul(c['y'], .5)), 2.2)), -1.6, .4)); w = nt.mr(a, -.5, .7); return dict(base=nt.mixc(w, lin(c2), lin(c1)), bump=nt.mul(w, .28), wearmul=nt.mr(a, 0, .6))
    return f
W = worn

def patina(c1, c2, c3, k=.6):
    """polished metal whose colour drifts amber -> copper -> burnt orange, with speckled wear like the sheets"""
    def f(nt, c):
        P = c['Ps']; a = nt.mr(nt.noise(P, .011, 4, .6), .40, .66); s = nt.mul(nt.mr(nt.noise(P, .10, 8, .8), .50, .62), nt.mr(nt.noise(_off(nt, P, (40, 7, 12)), .012, 3), .45, .62))
        b = nt.mixc(nt.mul(a, k), lin(c1), lin(c2)); return dict(base=nt.mixc(nt.mul(s, .30 * k), b, lin(c3)), bump=nt.mul(s, -.02))
    return f
def gemc(c1, c2, c3):
    def f(nt, c):
        P = c['Ps']; v = nt.mr(_vor(nt, P, .22), 0, .35); n = nt.mr(nt.noise(P, .16, 5, .7), .38, .66); b = nt.mixc(n, lin(c1), lin(c2)); return dict(base=nt.mixc(nt.mul(nt.sub(1., v), .55), b, lin(c3)), bump=nt.mul(v, .05))
    return f
def suitc(c1, c2):
    """rubberised technical fabric: fine twill with soft rubbed lights"""
    def f(nt, c):
        P = c['Ps']; x, y, z = c['x'], c['y'], c['z']; a = nt.math('SINE', nt.mul(nt.add(nt.add(x, y), z), 3.1)); b = nt.math('SINE', nt.mul(nt.sub(nt.add(x, y), z), 3.1)); w = nt.mr(nt.mul(a, b), -.6, .6)
        m = nt.mixc(nt.mr(nt.noise(P, .02, 5, .65), .38, .7), lin(c1), lin(c2)); return dict(base=m, bump=nt.mul(w, .05))
    return f
W = worn
W('amber', '#e39a1a', metal=1., rough=.17, wear='#f0c98a', wear_rough=.18, edge=.8, scratch=.25, dirt=.25, grain=.006, custom=patina('#f2ae2c', '#dd931e', '#b86a20', .55), seed=1)
W('mirror', '#eda21c', metal=1., rough=.09, wear='#f5cf90', wear_rough=.14, edge=.6, scratch=.12, dirt=.10, grain=.003, custom=patina('#f6b22a', '#e89f1e', '#c97d1e', .35), seed=2)
W('copper', '#b8621f', metal=1., rough=.21, wear='#e0b48c', wear_rough=.2, edge=.9, scratch=.35, dirt=.45, grain=.008, custom=patina('#bd7a3a', '#8f5228', '#6e361a', .85), seed=3)
W('copper_lt', '#d9a06c', metal=1., rough=.24, wear='#ecd0ae', wear_rough=.2, edge=.8, scratch=.3, dirt=.4, grain=.008, custom=patina('#ecc8a0', '#d6a878', '#b57c4c', .6), seed=4)
W('halo', '#c39a68', metal=.95, rough=.38, wear='#e4c698', wear_rough=.28, edge=1.1, scratch=.4, dirt=1.1, grain=.02, pits=.3, seed=5)
W('silver', '#cdbdab', metal=1., rough=.25, wear='#efe6da', wear_rough=.18, edge=1., scratch=.3, dirt=.5, seed=6)
W('cordg', '#b7a883', '#9a8b66', metal=.85, rough=.36, wear='#ded2b0', wear_rough=.28, edge=1., scratch=.2, dirt=1.1, grain=.01, seed=7)
W('beltg', '#c9b172', '#a68e54', metal=1., rough=.27, wear='#f0e2b0', wear_rough=.2, edge=1.1, patch=.1, scratch=.5, dirt=1.1, pits=.4, seed=8)
W('bronze', '#7d5a3c', '#614229', metal=.9, rough=.38, wear='#b8936c', wear_rough=.28, edge=1.1, scratch=.5, dirt=.9, seed=9)
W('gem', '#5b35a0', metal=.25, rough=.10, wear='#b79af0', wear_metal=0, edge=.3, scratch=0, dirt=.2, custom=gemc('#5a2a92', '#a077d8', '#1f0d3c'), seed=10)
W('suit', '#1e1f21', rough=.62, wear='#4a4b4e', wear_metal=0, wear_rough=.5, edge=.5, scratch=.1, dirt=.4, grain=.02, custom=suitc('#0f1011', '#191a1c'), seed=11)
W('suit2', '#26272a', rough=.50, wear='#55565a', wear_metal=0, wear_rough=.42, edge=.6, scratch=.2, dirt=.5, grain=.02, custom=suitc('#151618', '#212225'), seed=12)
W('greyband', '#57524d', rough=.6, wear='#7d766f', wear_metal=0, wear_rough=.5, edge=.6, scratch=.2, dirt=.6, grain=.02, custom=suitc('#514c47', '#625c55'), seed=13)
W('darkplate', '#2a2725', metal=.55, rough=.34, wear='#7a5a40', wear_metal=.9, wear_rough=.3, edge=.9, scratch=.5, dirt=.5, grain=.01, custom=patina('#2f3132', '#3a322c', '#5a3c26', .9), seed=14)
W('kneeplate', '#3a3a3a', metal=.45, rough=.36, wear='#a0704a', wear_metal=.9, wear_rough=.28, edge=1.2, scratch=.6, dirt=.4, grain=.012, custom=patina('#3b3d3e', '#4a3a30', '#7a4a2a', 1.), seed=23)
W('suitL', '#2a2b2e', rough=.60, wear='#55565a', wear_metal=0, wear_rough=.5, edge=.5, scratch=.1, dirt=.35, grain=.02, custom=suitc('#1a1b1d', '#27292c'), seed=24)
W('suit2L', '#34363a', rough=.48, wear='#66676c', wear_metal=0, wear_rough=.4, edge=.7, scratch=.2, dirt=.45, grain=.02, custom=suitc('#25272a', '#34363a'), seed=25)
W('gap', '#34363a', metal=.4, rough=.33, wear='#75777c', wear_metal=.6, edge=.6, scratch=.3, dirt=.3, seed=15)
W('cavity', '#0a0a0b', rough=.8, wear='#1a1a1a', wear_metal=0, edge=.2, scratch=0, dirt=.2, seed=16)
W('glove', '#2c2d2f', rough=.58, wear='#5c5d60', wear_metal=0, wear_rough=.5, edge=.5, scratch=.15, dirt=.5, grain=.02, custom=leatherc('#232426', '#151618', '#38393c', .5, .5, .45), seed=17)
W('glove2', '#333437', rough=.52, wear='#606165', wear_metal=0, wear_rough=.45, edge=.6, scratch=.2, dirt=.5, grain=.02, custom=leatherc('#28292c', '#191a1c', '#3c3d41', .5, .5, .45), seed=18)
W('boot', '#1c1b1a', rough=.52, wear='#4c4741', wear_metal=0, wear_rough=.42, edge=.7, scratch=.5, dirt=.7, grain=.02, custom=leatherc('#1f1e1d', '#121111', '#35322f', .55, .8, .5), seed=19)
W('sole', '#151413', rough=.72, wear='#3a3733', wear_metal=0, wear_rough=.65, edge=.8, scratch=.4, dirt=.9, seed=20)
W('purple', '#3b2060', rough=.82, wear='#6d4f96', wear_metal=0, wear_rough=.8, edge=.4, scratch=0, dirt=.5, grain=.03, custom=wovenc('#43225c', '#2e1641', 1.6), seed=21)
W('thread', '#3d3e42', rough=.8, wear='#5c5d60', wear_metal=0, wear_rough=.8, edge=.3, scratch=0, dirt=.3, seed=22)
W('eye', '#c818c8', rough=.2, wear='#e63cf5', wear_metal=0, edge=0, scratch=0, dirt=0, seed=31)
_n = next(n for n in bpy.data.materials['eye'].node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); _n.inputs['Emission Color'].default_value = (.95, .03, .75, 1); _n.inputs['Emission Strength'].default_value = .55
for a_, b_ in (('leather_dk', 'suit2'), ('steel_f', 'glove2'), ('steel_dk', 'glove2'), ('steel', 'glove2'), ('leather_boot', 'boot')): pass
