import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# BOOMDILE (game id bdl, build id bdi). 6 long, 5 lateral, 3 vertical edges meet in three points at the photo's own centre (1.1 px).
_p = [1757.2177582279924, -0.9067875775945441, 0.22077894071144408, 0.0003466114298350141]; _pp = np.array([682.5, 384.]); _cu, _cv = float(os.environ.get('CU', 133)), float(os.environ.get('CV', 433))
def _axes(p):
    f, yaw, pit, rol = p; c, s = np.cos, np.sin
    R = np.array([[c(rol), -s(rol), 0], [s(rol), c(rol), 0], [0, 0, 1]]) @ np.array([[1, 0, 0], [0, c(pit), -s(pit)], [0, s(pit), c(pit)]]) @ np.array([[c(yaw), 0, s(yaw)], [0, 1, 0], [-s(yaw), 0, c(yaw)]]); return R[:, 0], R[:, 1], R[:, 2]
_l, _v, _w = _axes(_p); _f = _p[0]
CAM = Cam.__new__(Cam); CAM.X, CAM.Z = -_l, -_v; CAM.Y = np.cross(CAM.Z, CAM.X); CAM.f, CAM.pp, CAM.ref = _f, (682.5, 384.), '../refs/myth/bdi_ref.jpg'
CAM.T = np.array([(_cu - _pp[0]) / _f, (_cv - _pp[1]) / _f, 1.]) * float(os.environ.get('RBD', 800))
if __name__ == '__main__': CAM.save('refcam/bdi_cam.json', 1365, 768)
