import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# DA BLASTOO (game id bls, build id bsx). 9 long, 7 vertical, 6 lateral edges meet in three points at the photo's own centre (1.2 px).
_p = [1908.7311249067611, -0.9772804143020437, 0.23419889193048174, 0.007521492399735501]; _pp = np.array([682.5, 384.]); _cu, _cv = float(os.environ.get('CU', 254.00)), float(os.environ.get('CV', 317.30))
def _axes(p):
    f, yaw, pit, rol = p; c, s = np.cos, np.sin
    R = np.array([[c(rol), -s(rol), 0], [s(rol), c(rol), 0], [0, 0, 1]]) @ np.array([[1, 0, 0], [0, c(pit), -s(pit)], [0, s(pit), c(pit)]]) @ np.array([[c(yaw), 0, s(yaw)], [0, 1, 0], [-s(yaw), 0, c(yaw)]]); return R[:, 0], R[:, 1], R[:, 2]
_l, _v, _w = _axes(_p); _f = _p[0]
CAM = Cam.__new__(Cam); CAM.X, CAM.Z = -_l, -_v; CAM.Y = np.cross(CAM.Z, CAM.X); CAM.f, CAM.pp, CAM.ref = _f, (682.5, 384.), '../refs/myth/bsx_ref.jpg'
CAM.T = np.array([(_cu - _pp[0]) / _f, (_cv - _pp[1]) / _f, 1.]) * float(os.environ.get('RBD', 700))
if __name__ == '__main__': CAM.save('refcam/bsx_cam.json', 1365, 768)
