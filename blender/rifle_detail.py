exec(open(os.path.join(_dir, 'fkit.py'), encoding='utf8').read())
build_receiver = wrap(build_receiver, 'Receiver', lambda s: [
    mplate([(-50, -10), (40, -10), (40, 30), (-40, 30)], s, 22.6, 2.0, M['gun'], ch=4, rim=2.2),
    mpin((-44, -4), s, 23.8, 1.6, M['dark']), mpin((34, 24), s, 23.8, 1.6, M['dark']), mslot((210, -40), 30, 7, s, 22.8, 1.2, M['dark'])])
build_handguard = wrap(build_handguard, 'Handguard', lambda s: [
    mplate([(300, 22), (540, 22), (540, 34), (300, 34)], s, 22.4, 1.6, M['dark'], ch=3),
    mpin((292, 0), s, 22.8, 1.8, M['gun']), mpin((544, 0), s, 22.8, 1.8, M['gun'])])
build_stock = wrap(build_stock, 'Stock', lambda s: [
    mplate([(-300, 2), (-90, 2), (-90, 18), (-296, 18)], s, 17.4, 2.0, M['olive'], ch=4, rim=2.0),
    mpin((-290, 10), s, 18.8, 1.6, M['dark']), mpin((-98, 10), s, 18.8, 1.6, M['dark'])])
