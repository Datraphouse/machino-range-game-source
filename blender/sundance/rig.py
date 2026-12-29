# weights on the game's own skeleton. Torso pieces: spine/neck only. Armour: 1.0 to one bone. Cloth: smooth blends at the joints.
B_ = 'mixamorig:'
_ss = lambda x, a, b: max(0., min(1., (x - a) / (b - a)))**2 * (3 - 2 * max(0., min(1., (x - a) / (b - a))))
def wfun(spec):
    if not spec.startswith(('auto:', 'finger_')): return lambda p: {spec: 1.}
    if spec == 'auto:torso':
        def f(p):
            a, b, c = _ss(p.z, 1.03, 1.11), _ss(p.z, 1.13, 1.25), _ss(p.z, 1.27, 1.39); return {B_ + 'Hips': 1 - a, B_ + 'Spine': a - b, B_ + 'Spine1': b - c, B_ + 'Spine2': c}
        return f
    if spec == 'auto:neck':
        def f(p): a, b = _ss(p.z, 1.53, 1.585), _ss(p.z, 1.62, 1.668); return {B_ + 'Spine2': 1 - a, B_ + 'Neck': a - b, B_ + 'Head': b}
        return f
    if spec == 'auto:pants':
        def f(p):
            s = _ss(p.x, -.022, .022); t = 1 - _ss(p.z, .815, .935); k = 1 - _ss(p.z, .575, .655); return {B_ + 'Hips': 1 - t, B_ + 'LeftUpLeg': t * s * (1 - k), B_ + 'RightUpLeg': t * (1 - s) * (1 - k), B_ + 'LeftLeg': t * s * k, B_ + 'RightLeg': t * (1 - s) * k}
        return f
    S = 'Left' if spec.split(':')[0 if spec.startswith('finger') else 1].endswith('_L') else 'Right'; sg = 1 if S == 'Left' else -1; b = B_ + S
    if 'delt_' in spec:      # leather shoulder under the pads: stays in the armhole ring, turns with the arm further out
        def f(p): k = _ss(p.x * sg, .118, .214); return {B_ + 'Spine2': 1 - k, b + 'Arm': k}
        return f
    if 'leg_' in spec:
        def f(p): k = 1 - _ss(p.z, .505, .615); return {b + 'UpLeg': 1 - k, b + 'Leg': k}
        return f
    if 'foot_' in spec:
        def f(p): k = 1 - _ss(p.z, .10, .175); t = 1 - _ss(p.y, -.135, -.085); return {b + 'Leg': 1 - k, b + 'Foot': k * (1 - t), b + 'ToeBase': k * t}
        return f
    if 'arm_' in spec:
        def f(p): k = _ss(p.x * sg, .400, .490); return {b + 'Arm': 1 - k, b + 'ForeArm': k}
        return f
    if 'hand_' in spec:
        def f(p):
            x = p.x * sg; k = _ss(x, .648, .676); q = V((x, p.y, p.z)); a, c = V((.690, -.036, 1.430)), V((.7245, -.0733, 1.413)); t = (q - a).dot(c - a) / (c - a).length_squared; r = (q - a - (c - a) * t).length; th = _ss(t, .15, .85) * (1 - _ss(r, .018, .030)) * k; return {b + 'ForeArm': 1 - k, b + 'Hand': k - th, b + 'HandThumb1': th}
        return f
    F_ = spec.split(':')[1]; Jn = [V(q) for q in J[F_]]
    def f(p):
        q = V((p.x * sg, p.y, p.z)); t = 0.
        for k in range(3):
            a, c = Jn[k], Jn[k + 1]; u = (q - a).dot(c - a) / (c - a).length_squared
            if u > 0 or k == 0: t = k + min(u, .999 if k < 2 else 9)
        w = [0.] * 4; r = .16; a0 = _ss(t, -r, r); a1 = _ss(t, 1 - r, 1 + r); a2 = _ss(t, 2 - r, 2 + r); return {b + 'Hand': 1 - a0, b + f'Hand{F_}1': a0 - a1, b + f'Hand{F_}2': a1 - a2, b + f'Hand{F_}3': a2}
    return f
def skin(ob, spec, arm):
    f = wfun(spec); G_ = {}
    for v in ob.data.vertices:
        for n, w in f(v.co).items():
            if w > .003: G_.setdefault(n, []).append((v.index, w))
    for n, L in G_.items():
        g = ob.vertex_groups.new(name=n)
        for i, w in L: g.add([i], w, 'REPLACE')
    m = ob.modifiers.new('Armature', 'ARMATURE'); m.object = arm; ob.parent = arm
def load_rig():
    bpy.ops.import_scene.gltf(filepath=os.path.join(ROOT, 'game', 'dist', 'anim', 'machino_lite_old.glb' if os.path.exists(os.path.join(ROOT, 'game', 'dist', 'anim', 'machino_lite_old.glb')) else 'machino_lite.glb')); arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); keep = {p['ob'] for p in PARTS}
    for o in list(bpy.data.objects):
        if o.type == 'MESH' and o not in keep: bpy.data.objects.remove(o)
    return arm
POSES = {'A': {'LeftArm': ('Y', 64), 'RightArm': ('Y', -64), 'LeftForeArm': ('Y', 8), 'RightForeArm': ('Y', -8)},
         'aim': {'LeftArm': ('Z', -75), 'RightArm': ('Z', 60), 'RightForeArm': ('Z', 80), 'LeftForeArm': ('Z', -25), 'Spine1': ('Z', -15), 'Head': ('Z', 12)},
         'run': {'LeftUpLeg': ('X', -70), 'LeftLeg': ('X', 85), 'RightUpLeg': ('X', 30), 'RightLeg': ('X', 50), 'RightFoot': ('X', 25), 'LeftArm': ('Y', 66), 'RightArm': ('Y', -66), 'Spine': ('X', 12), 'LeftForeArm': ('X', -80), 'RightForeArm': ('X', -70)},
         'fist': {**{f'{s}Hand{f}{k}': ('Y', 65 if s == 'Left' else -65) for s in ('Left', 'Right') for f in ('Index', 'Middle', 'Ring', 'Pinky') for k in (1, 2, 3)}}, 'rest': {}}
def pose(arm, name):
    if arm.animation_data: arm.animation_data.action = None; [setattr(t, 'mute', True) for t in arm.animation_data.nla_tracks]
    for pb in arm.pose.bones: pb.matrix_basis = Matrix()
    bpy.context.view_layer.update()
    for b, (ax, d) in POSES[name].items():
        pb = arm.pose.bones[B_ + b]; M = pb.matrix.copy(); h = M.translation.copy(); pb.matrix = Matrix.Translation(h) @ Matrix.Rotation(rad(d), 4, ax) @ Matrix.Translation(-h) @ M; bpy.context.view_layer.update()
