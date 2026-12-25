import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# KRAKATOA (game id krk, build id krq). Solved from 14 point matches to the dimensioned side sheet (real mm).
_p = [3059.302, -0.6173877, 0.0782601, -0.0341071]; _pp = np.array([682.5, 384.]); _cu, _cv = float(os.environ.get('CU', 110.726)), float(os.environ.get('CV', 347.415))
def _axes(p):
    f, yaw, pit, rol = p; c, s = np.cos, np.sin
    R = np.array([[c(rol), -s(rol), 0], [s(rol), c(rol), 0], [0, 0, 1]]) @ np.array([[1, 0, 0], [0, c(pit), -s(pit)], [0, s(pit), c(pit)]]) @ np.array([[c(yaw), 0, s(yaw)], [0, 1, 0], [-s(yaw), 0, c(yaw)]]); return R[:, 0], R[:, 1], R[:, 2]
_l, _v, _w = _axes(_p); _f = _p[0]
CAM = Cam.__new__(Cam); CAM.X, CAM.Z = -_l, -_v; CAM.Y = np.cross(CAM.Z, CAM.X); CAM.f, CAM.pp, CAM.ref = _f, (682.5, 384.), '../refs/myth/krq_ref.jpg'
CAM.T = np.array([(_cu - _pp[0]) / _f, (_cv - _pp[1]) / _f, 1.]) * float(os.environ.get('RBD', 2119.09))
if __name__ == '__main__': CAM.save('refcam/krq_cam.json', 1365, 768)
