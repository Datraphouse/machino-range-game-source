import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# FINE TOOLED (game id ftl, build id ftx). 16 long, 9 upright, 5 cross edges and the bore ellipse (~0.5 px).
_p = [1695.6536309797325, -0.5677074451950894, 0.16476293798654895, 0.0008012637509499081]; _pp = np.array([569., 464.]); _cu, _cv = float(os.environ.get('CU', 18.5)), float(os.environ.get('CV', 349.0))
def _axes(p):
    f, yaw, pit, rol = p; c, s = np.cos, np.sin
    R = np.array([[c(rol), -s(rol), 0], [s(rol), c(rol), 0], [0, 0, 1]]) @ np.array([[1, 0, 0], [0, c(pit), -s(pit)], [0, s(pit), c(pit)]]) @ np.array([[c(yaw), 0, s(yaw)], [0, 1, 0], [-s(yaw), 0, c(yaw)]]); return R[:, 0], R[:, 1], R[:, 2]
_l, _v, _w = _axes(_p); _f = _p[0]
CAM = Cam.__new__(Cam); CAM.X, CAM.Z = -_l, -_v; CAM.Y = np.cross(CAM.Z, CAM.X); CAM.f, CAM.pp, CAM.ref = _f, (569., 464.), '../refs/myth/ftx_ref.jpg'
CAM.T = np.array([(_cu - _pp[0]) / _f, (_cv - _pp[1]) / _f, 1.]) * float(os.environ.get('RBD', 770))
if __name__ == '__main__': CAM.save('refcam/ftx_cam.json', 1138, 928)
