sys.path.insert(0, HERE); import importlib, cloth; importlib.reload(cloth)
m = bpy.data.materials.new('clothtex'); m.use_nodes = True; _p = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); _p.inputs['Roughness'].default_value = .85; _p.inputs['Base Color'].default_value = (.048, .014, .092, 1); _tx = os.path.join(HERE, 'out', 'cloth_color.png')
if os.path.exists(_tx): _t = m.node_tree.nodes.new('ShaderNodeTexImage'); _t.image = bpy.data.images.load(_tx); m.node_tree.links.new(_t.outputs[0], _p.inputs['Base Color'])
CLOTH = []
for nm, G in cloth.panels().items():
    U = cloth.up(G, 4); nv, nu = U.shape[:2]; me = bpy.data.meshes.new('CL_' + nm); me.from_pydata([tuple(p) for p in U.reshape(-1, 3)], [], grid(nu, nv, False)); ob = bpy.data.objects.new('CL_' + nm, me); bpy.context.scene.collection.objects.link(ob); ob.data.materials.append(m); x, y, w_, h_ = cloth.RECT[nm]; uv = me.uv_layers.new(name='UVMap')
    for l in me.loops: j, i = divmod(l.vertex_index, nu); uv.data[l.index].uv = ((x + w_ * i / (nu - 1)) / 2048, 1 - (y + h_ * j / (nv - 1)) / 2048)
    for p in me.polygons: p.use_smooth = True
    CLOTH.append(ob)
