exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fkit.py'), encoding='utf8').read())
build_slide = wrap(build_slide, 'Slide', lambda s: [
    mplate([(100, 4), (170, 4), (170, 20), (106, 20)], s, 15.6, 1.4, M['dark'], ch=3, rim=1.6),
    mpin((110, 12), s, 16.0, 1.3, M['steel']), mpin((164, 12), s, 16.0, 1.3, M['steel'])])
build_frame = wrap(build_frame, 'Frame', lambda s: [
    mplate([(90, -24), (160, -24), (160, -12), (96, -12)], s, 15.6, 1.4, M['dark'], ch=2),
    mpin((60, -20), s, 16.0, 1.6, M['steel']), mpin((20, -16), s, 16.0, 1.6, M['steel'])])
