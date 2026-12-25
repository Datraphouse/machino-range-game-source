import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# MAGNETIC JOY (game id mgj, build id mjq). Single photo: 11 sub-pixel edges + 9 round rims solved together with a level camera -> VP (3439, -312), f 2710
_f, _vu, _vv = 2710, 3439, -312.1; _a, _b = _vu - 704, _vv - 384; _k = -_b / _f; _L = _k * _a / _f / (1 - _k * _b / _f)
CAM = Cam('../refs/myth/mjq_ref.jpg', (_vu, _vv), _f, _L, (704, 384), (73.4, 443.2), 2.4, 0)
if __name__ == '__main__': CAM.save('refcam/mjq_cam.json', 1408, 768)
