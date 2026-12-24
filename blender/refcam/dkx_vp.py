import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# DUCK HUNTA (game id dkh, build id dkx). 16 long and 3 upright edges (0.41 px rms), 25 points of the turnaround sheet, 1.0914 mm per sheet px.
_p = [3516.06104322309, -0.5714174987187468, 0.17921506248898317, 0.01659545874836952]; _pp = np.array([796.5, 336.]); _cu, _cv = float(os.environ.get('CU', 41.3)), float(os.environ.get('CV', 405.3))
def _axes(p):
    f, yaw, pit, rol = p; c, s = np.cos, np.sin
    R = np.array([[c(rol), -s(rol), 0], [s(rol), c(rol), 0], [0, 0, 1]]) @ np.array([[1, 0, 0], [0, c(pit), -s(pit)], [0, s(pit), c(pit)]]) @ np.array([[c(yaw), 0, s(yaw)], [0, 1, 0], [-s(yaw), 0, c(yaw)]]); return R[:, 0], R[:, 1], R[:, 2]
_l, _v, _w = _axes(_p); _f = _p[0]
CAM = Cam.__new__(Cam); CAM.X, CAM.Z = -_l, -_v; CAM.Y = np.cross(CAM.Z, CAM.X); CAM.f, CAM.pp, CAM.ref = _f, (796.5, 336.), '../refs/myth/dkx_ref.jpg'
CAM.T = np.array([(_cu - _pp[0]) / _f, (_cv - _pp[1]) / _f, 1.]) * float(os.environ.get('RBD', 2300))
if __name__ == '__main__': CAM.save('refcam/dkx_cam.json', 1593, 672)
