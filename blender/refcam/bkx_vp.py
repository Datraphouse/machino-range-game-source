import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# BLACK CLANKER (game id bkc, build id bkx). 13 long edges, 3 verticals, regular octagon muzzle; focal solved from the photo alone (0.6 px lines, 1.3 px octagon).
_f, _vx, _vy, _ro, _cu, _cv = 3504.4721, 5129.6000, -9.1363, 0.1268, 63.7753, 285.9305; _pp = np.array([796.5, 336.])
_x = np.array([_vx - _pp[0], _vy - _pp[1], _f]); _x /= np.linalg.norm(_x); _z = np.array([_ro, -1., 0]); _z -= _x * (_z @ _x); _z /= np.linalg.norm(_z)
CAM = Cam.__new__(Cam); CAM.X, CAM.Y, CAM.Z = -_x, np.cross(_z, -_x), _z; CAM.f, CAM.pp, CAM.ref = _f, (796.5, 336.), '../refs/myth/bkx_ref.jpg'
CAM.T = np.array([(_cu - _pp[0]) / _f, (_cv - _pp[1]) / _f, 1.]) * float(os.environ.get('RBD', 1317))
if __name__ == '__main__': CAM.save('refcam/bkx_cam.json', 1593, 672)
