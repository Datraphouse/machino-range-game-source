# add_weave(material, cell_mm, light_hex): diamond carbon/fabric weave mixed into the base colour (bakes into the atlas)
def add_weave(mt, cell=3.0, light='#9a9ac0', strength=0.55, bump=0.0):
    nt = mt.node_tree; N = nt.nodes; L = nt.links
    bsdf = next(n for n in N if n.type == 'BSDF_PRINCIPLED')
    inp = bsdf.inputs['Base Color']
    src = inp.links[0].from_socket if inp.links else None
    tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping')
    mp.inputs['Rotation'].default_value = (0.0, math.radians(45), math.radians(45))
    mp.inputs['Scale'].default_value = (1000.0 / cell, 1000.0 / cell, 1000.0 / cell)
    L.new(tc.outputs['Object'], mp.inputs['Vector'])
    ck = N.new('ShaderNodeTexChecker'); ck.inputs['Scale'].default_value = 1.0
    ck.inputs['Color1'].default_value = (1, 1, 1, 1); ck.inputs['Color2'].default_value = (0, 0, 0, 1)
    L.new(mp.outputs['Vector'], ck.inputs['Vector'])
    wv = N.new('ShaderNodeTexWave'); wv.inputs['Scale'].default_value = 1.0; wv.wave_type = 'BANDS'
    L.new(mp.outputs['Vector'], wv.inputs['Vector'])
    mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MIX'
    mx.inputs['Factor'].default_value = strength
    h = light.lstrip('#'); c = tuple((int(h[i:i + 2], 16) / 255.0) ** 2.2 for i in (0, 2, 4)) + (1.0,)
    f = N.new('ShaderNodeMath'); f.operation = 'MULTIPLY'; f.inputs[1].default_value = strength
    L.new(ck.outputs['Fac'], f.inputs[0]); L.new(f.outputs[0], mx.inputs['Factor'])
    if src: L.new(src, mx.inputs[6])
    else: mx.inputs[6].default_value = inp.default_value
    mx.inputs[7].default_value = c
    L.new(mx.outputs[2], inp)
    if bump:
        nin = bsdf.inputs['Normal']; prev = nin.links[0].from_socket if nin.links else None
        bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = 0.0004
        L.new(ck.outputs['Fac'], bp.inputs['Height'])
        if prev: L.new(prev, bp.inputs['Normal'])
        L.new(bp.outputs['Normal'], nin)
    return mt
