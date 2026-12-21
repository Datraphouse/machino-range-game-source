exec(open(os.path.join(_dir, 'fkit.py'), encoding='utf8').read())
build_stock = wrap(build_stock, 'Stock', lambda s: [
    mplate([(-290, -50), (-200, -50), (-200, 10), (-282, 14)], s, 14.6, 2.0, M['bronze'], ch=5, rim=2.2),
    mpin((-284, -44), s, 16.2, 1.6, M['dark']), mpin((-206, 6), s, 16.2, 1.6, M['dark']), mslot((-160, -20), 40, 8, s, 14.8, 1.2, M['dark'])])
