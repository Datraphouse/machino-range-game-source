import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Missle Eagle (game id mse, build id msx). 18 long edges, 11 verticals and 7 depth edges; x0 = muzzle face, z0 = bore.
CAM = Cam.__new__(Cam); _R = np.array([[-0.72301, 0.690837, 0.000918], [0.066964, 0.071406, -0.995197], [-0.687584, -0.719476, -0.097889]])
_D = float(os.environ.get('MSD', 1000)); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = 1810., (682.5, 384.), '../refs/myth/msx_ref.jpg'
CAM.T = np.array([(141.0 - 682.5) / 1810., (348.0 - 384) / 1810., 1.]) * _D
if __name__ == '__main__': CAM.save('refcam/msx_cam.json', 1365, 768)
