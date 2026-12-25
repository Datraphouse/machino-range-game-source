import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# GENEROUS DONATOR (game id gdn, build id gdx). 16 long, 9 upright, 5 cross edges and the bore ellipse (~0.5 px).
_p = [1726.459715336307, -0.43958898300462845, 0.18372208138023363, -0.003953363054930363]; _pp = np.array([682.5, 384.]); _cu, _cv = float(os.environ.get('CU', 22.0)), float(os.environ.get('CV', 248.5))
def _axes(p):
    f, yaw, pit, rol = p; c, s = np.cos, np.sin
    R = np.array([[c(rol), -s(rol), 0], [s(rol), c(rol), 0], [0, 0, 1]]) @ np.array([[1, 0, 0], [0, c(pit), -s(pit)], [0, s(pit), c(pit)]]) @ np.array([[c(yaw), 0, s(yaw)], [0, 1, 0], [-s(yaw), 0, c(yaw)]]); return R[:, 0], R[:, 1], R[:, 2]
_l, _v, _w = _axes(_p); _f = _p[0]
CAM = Cam.__new__(Cam); CAM.X, CAM.Z = -_l, -_v; CAM.Y = np.cross(CAM.Z, CAM.X); CAM.f, CAM.pp, CAM.ref = _f, (682.5, 384.), '../refs/myth/gdx_ref.jpg'
CAM.T = np.array([(_cu - _pp[0]) / _f, (_cv - _pp[1]) / _f, 1.]) * float(os.environ.get('RBD', 386))
if __name__ == '__main__': CAM.save('refcam/gdx_cam.json', 1365, 768)
