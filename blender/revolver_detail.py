exec(open(os.path.join(_dir, 'fkit.py'), encoding='utf8').read())
build_barrel = wrap(build_barrel, 'Barrel', lambda s: [
    mplate([(110, 6), (250, 6), (250, 24), (118, 24)], s, 18.6, 1.8, M['gun'], ch=4, rim=2.0),
    mpin((116, 12), s, 19.8, 1.5, M['dark']), mpin((244, 18), s, 19.8, 1.5, M['dark']), mslot((180, -18), 50, 8, s, 18.8, 1.2, M['dark'])])
build_module = wrap(build_module, 'Module', lambda s: [
    mplate([(200, -78), (258, -78), (258, -40), (206, -40)], s, 20.6, 1.6, M['dark'], ch=4),
    mpin((96, -40), s, 21.0, 1.6, M['gun'])])
build_frame = wrap(build_frame, 'Frame', lambda s: [
    mplate([(-50, -30), (-10, -30), (-10, 0), (-44, 4)], s, 13.6, 1.6, M['gun'], ch=3, rim=1.8),
    mpin((-44, -24), s, 15.0, 1.4, M['dark']), mpin((-16, -4), s, 15.0, 1.4, M['dark'])])
