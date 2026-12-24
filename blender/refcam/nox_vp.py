import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# NIGHT OPS BLASTER RIFLE (game id nob, build id nox). 13 long, 3 vertical edges and the bore ellipse (0.39 px rms).
_p = [2004.8314743935061, -0.5792918498544692, 0.1904282660004534, 0.01422815842784354]; _pp = np.array([682.5, 384.]); _cu, _cv = float(os.environ.get('CU', 67.0)), float(os.environ.get('CV', 347.0))
def _axes(p):
    f, yaw, pit, rol = p; c, s = np.cos, np.sin
    R = np.array([[c(rol), -s(rol), 0], [s(rol), c(rol), 0], [0, 0, 1]]) @ np.array([[1, 0, 0], [0, c(pit), -s(pit)], [0, s(pit), c(pit)]]) @ np.array([[c(yaw), 0, s(yaw)], [0, 1, 0], [-s(yaw), 0, c(yaw)]]); return R[:, 0], R[:, 1], R[:, 2]
_l, _v, _w = _axes(_p); _f = _p[0]
CAM = Cam.__new__(Cam); CAM.X, CAM.Z = -_l, -_v; CAM.Y = np.cross(CAM.Z, CAM.X); CAM.f, CAM.pp, CAM.ref = _f, (682.5, 384.), '../refs/myth/nox_ref.jpg'
CAM.T = np.array([(_cu - _pp[0]) / _f, (_cv - _pp[1]) / _f, 1.]) * float(os.environ.get('RBD', 1050))
if __name__ == '__main__': CAM.save('refcam/nox_cam.json', 1365, 768)
