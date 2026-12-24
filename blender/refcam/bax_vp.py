import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# BIG AZZ BUSTA! (game id bab, build id bax). 13 long edges, 5 verticals, regular octagon muzzle; focal solved from the photo alone (0.6 px).
_f, _vx, _vy, _ro, _cu, _cv = 2016.1077, 3354.2214, -10.3939, 0.2411, 46.9909, 363.9925; _pp = np.array([682.5, 384.])
_x = np.array([_vx - _pp[0], _vy - _pp[1], _f]); _x /= np.linalg.norm(_x); _z = np.array([_ro, -1., 0]); _z -= _x * (_z @ _x); _z /= np.linalg.norm(_z)
CAM = Cam.__new__(Cam); CAM.X, CAM.Y, CAM.Z = -_x, np.cross(_z, -_x), _z; CAM.f, CAM.pp, CAM.ref = _f, (682.5, 384.), '../refs/myth/bax_ref.jpg'
CAM.T = np.array([(_cu - _pp[0]) / _f, (_cv - _pp[1]) / _f, 1.]) * float(os.environ.get('RBD', 1048))
if __name__ == '__main__': CAM.save('refcam/bax_cam.json', 1365, 768)
