import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# JERUSULEM (game id jsm, build id jsq). 8 long, 7 upright, 4 cross edges + muzzle ellipse; scale set from the grip.
_p = [1923.5, -0.547573, 0.23427, 0.0018486]; _pp = np.array([569., 464.]); _cu, _cv = float(os.environ.get('CU', 24)), float(os.environ.get('CV', 339.6))
def _axes(p):
    f, yaw, pit, rol = p; c, s = np.cos, np.sin
    R = np.array([[c(rol), -s(rol), 0], [s(rol), c(rol), 0], [0, 0, 1]]) @ np.array([[1, 0, 0], [0, c(pit), -s(pit)], [0, s(pit), c(pit)]]) @ np.array([[c(yaw), 0, s(yaw)], [0, 1, 0], [-s(yaw), 0, c(yaw)]]); return R[:, 0], R[:, 1], R[:, 2]
_l, _v, _w = _axes(_p); _f = _p[0]
CAM = Cam.__new__(Cam); CAM.X, CAM.Z = -_l, -_v; CAM.Y = np.cross(CAM.Z, CAM.X); CAM.f, CAM.pp, CAM.ref = _f, (569., 464.), '../refs/myth/jsq_ref.jpg'
CAM.T = np.array([(_cu - _pp[0]) / _f, (_cv - _pp[1]) / _f, 1.]) * float(os.environ.get('RBD', 880))
if __name__ == '__main__': CAM.save('refcam/jsq_cam.json', 1138, 928)
