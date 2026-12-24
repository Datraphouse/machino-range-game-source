import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Thundercats (game id thc, build id thx). 12 long edges, 6 verticals, 3 depth edges, two muzzle rings, f 1600; origin = bore centre at the muzzle face.
CAM = Cam.__new__(Cam); _R = np.array([[-0.58051, 0.814252, 0.001114], [0.192723, 0.138728, -0.971397], [-0.791117, -0.563691, -0.237458]]); _R /= np.linalg.norm(_R, axis=0)
_D = float(os.environ.get('RBD', 520)); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = 1600., (583.5, 456.), '../refs/myth/thx_ref.jpg'
CAM.T = np.array([(120. - 583.5) / 1600., (447.4 - 456) / 1600., 1.]) * _D
if __name__ == '__main__': CAM.save('refcam/thx_cam.json', 1167, 912)
