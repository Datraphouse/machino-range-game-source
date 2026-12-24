import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# FACE BLASTER (game id fcb, build id fcz). 12 long, 4 vertical edges and the muzzle ellipse (0.30 px rms).
_p = [2570.0573868525144, -0.49657572320282456, 0.16753531252610535, 0.000541078391045611]; _pp = np.array([682.5, 384.]); _cu, _cv = float(os.environ.get('CU', 8.0)), float(os.environ.get('CV', 383.3))
def _axes(p):
    f, yaw, pit, rol = p; c, s = np.cos, np.sin
    R = np.array([[c(rol), -s(rol), 0], [s(rol), c(rol), 0], [0, 0, 1]]) @ np.array([[1, 0, 0], [0, c(pit), -s(pit)], [0, s(pit), c(pit)]]) @ np.array([[c(yaw), 0, s(yaw)], [0, 1, 0], [-s(yaw), 0, c(yaw)]]); return R[:, 0], R[:, 1], R[:, 2]
_l, _v, _w = _axes(_p); _f = _p[0]
CAM = Cam.__new__(Cam); CAM.X, CAM.Z = -_l, -_v; CAM.Y = np.cross(CAM.Z, CAM.X); CAM.f, CAM.pp, CAM.ref = _f, (682.5, 384.), '../refs/myth/fcz_ref.jpg'
CAM.T = np.array([(_cu - _pp[0]) / _f, (_cv - _pp[1]) / _f, 1.]) * float(os.environ.get('RBD', 1375))
if __name__ == '__main__': CAM.save('refcam/fcz_cam.json', 1365, 768)
