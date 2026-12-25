import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# KNIGHTMARE (game id knm, build id knq). 7 long, 4 upright, 6 cross edges + muzzle ellipse; scale set from the grip.
_p = [2373.75, -0.746895, 0.197685, -0.0048968]; _pp = np.array([682., 384.]); _cu, _cv = float(os.environ.get('CU', 292.47)), float(os.environ.get('CV', 348.85))
def _axes(p):
    f, yaw, pit, rol = p; c, s = np.cos, np.sin
    R = np.array([[c(rol), -s(rol), 0], [s(rol), c(rol), 0], [0, 0, 1]]) @ np.array([[1, 0, 0], [0, c(pit), -s(pit)], [0, s(pit), c(pit)]]) @ np.array([[c(yaw), 0, s(yaw)], [0, 1, 0], [-s(yaw), 0, c(yaw)]]); return R[:, 0], R[:, 1], R[:, 2]
_l, _v, _w = _axes(_p); _f = _p[0]
CAM = Cam.__new__(Cam); CAM.X, CAM.Z = -_l, -_v; CAM.Y = np.cross(CAM.Z, CAM.X); CAM.f, CAM.pp, CAM.ref = _f, (682., 384.), '../refs/myth/knq_ref.jpg'
CAM.T = np.array([(_cu - _pp[0]) / _f, (_cv - _pp[1]) / _f, 1.]) * float(os.environ.get('RBD', 1320))
if __name__ == '__main__': CAM.save('refcam/knq_cam.json', 1364, 768)
