import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# MARCHING TO DAETH (game id mtd, build id mdq). Single photo: 13 sub-pixel edges -> VP (3080, -6); magazine uprights + torch rims -> f 1600, level camera
_f, _vu, _vv = 1600, 3080, -6.1; _a, _b = _vu - 682, _vv - 384; _k = -_b / _f; _L = _k * _a / _f / (1 - _k * _b / _f)
CAM = Cam('../refs/myth/mdq_ref.jpg', (_vu, _vv), _f, _L, (682, 384), (147, 256), 2.55, 0)
if __name__ == '__main__': CAM.save('refcam/mdq_cam.json', 1365, 768)
