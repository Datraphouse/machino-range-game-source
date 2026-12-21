exec(open(os.path.join(_dir, 'fkit.py'), encoding='utf8').read())
build_receiver = wrap(build_receiver, 'Receiver', lambda s: [
    mplate([(140, 2), (300, 2), (300, 18), (140, 18)], s, 18.0, 1.8, M['dark'], ch=3),
    mslot((350, 10), 40, 8, s, 18.4, 1.2, M['blue']),
    mplate([(-4, -30), (52, -30), (52, 14), (4, 14)], s, 21.6, 2.0, M['blue'], ch=4, rim=2.2),
    mpin((2, -24), s, 22.4, 1.6, M['dark']), mpin((46, 8), s, 22.4, 1.6, M['dark']), mpin((150, 10), s, 18.6, 1.4, M['dark']), mpin((292, 10), s, 18.6, 1.4, M['dark'])])
build_stock = wrap(build_stock, 'Stock', lambda s: [
    mplate([(-112, -4), (-48, -4), (-44, 12), (-108, 14)], s, 14.6, 1.8, M['blue'], ch=3, rim=2.0),
    mplate([(-300, 2), (-236, 2), (-236, 10), (-300, 10)], s, 14.6, 1.4, M['dark'], ch=2),
    mpin((-104, 8), s, 15.8, 1.6, M['dark']), mpin((-52, 2), s, 15.8, 1.6, M['dark']), mpin((-310, -80), s, 14.8, 1.8, M['dark'])])
