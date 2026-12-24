import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# BELIAL (game id bel, build id blx). 12 long edges, 5 verticals, front-cap mirror pairs; focal set by the sheet's muzzle view (cap flat/width .48).
_f, _vx, _vy, _ro, _cu, _cv = 1850., 3102.13, 95.18, .17, 81.57, 368.; _pp = np.array([682.5, 384.])
_x = np.array([_vx - _pp[0], _vy - _pp[1], _f]); _x /= np.linalg.norm(_x); _z = np.array([_ro, -1., 0]); _z -= _x * (_z @ _x); _z /= np.linalg.norm(_z)
CAM = Cam.__new__(Cam); CAM.X, CAM.Y, CAM.Z = -_x, np.cross(_z, -_x), _z; CAM.f, CAM.pp, CAM.ref = _f, (682.5, 384.), '../refs/myth/blx_ref.jpg'
CAM.T = np.array([(_cu - _pp[0]) / _f, (_cv - _pp[1]) / _f, 1.]) * float(os.environ.get('RBD', 827))
if __name__ == '__main__': CAM.save('refcam/blx_cam.json', 1365, 768)
