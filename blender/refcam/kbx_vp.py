import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Kablew (game id kbl, build id kbx). 15 long edges, 6 verticals and five rings; x0 = muzzle face, z0 = bore.
CAM = Cam.__new__(Cam); _R = np.array([[-0.774325, 0.632639, -0.013738], [0.088478, 0.086744, -0.992294], [-0.626572, -0.769573, -0.123143]])
_D = float(os.environ.get('KBD', 800)); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = 1850., (682.5, 384.), '../refs/myth/kbx_ref.jpg'
CAM.T = np.array([(107.3 - 682.5) / 1850., (348.8 - 384) / 1850., 1.]) * _D
if __name__ == '__main__': CAM.save('refcam/kbx_cam.json', 1365, 768)
