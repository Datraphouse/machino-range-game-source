import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# MARKSMAN'S MOST VALUABLE (game id mmv, build id mvq). Single photo: 11 sub-pixel edges -> VP (4310, 129); suppressor flange ring -> f 2400, level camera
_f, _vu, _vv = 2400, 4309.8, 129.4; _a, _b = _vu - 682, _vv - 384; _k = -_b / _f; _L = _k * _a / _f / (1 - _k * _b / _f)
CAM = Cam('../refs/myth/mvq_ref.jpg', (_vu, _vv), _f, _L, (682, 384), (37, 374.4), 1.62, 0)
if __name__ == '__main__': CAM.save('refcam/mvq_cam.json', 1365, 768)
