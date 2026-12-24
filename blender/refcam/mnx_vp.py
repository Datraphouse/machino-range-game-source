import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Mista Nasty (game id mna, build id mnx). 25 long edges, 8 verticals, 5 depth edges, f 2500; x0 = muzzle face, z0 = barrel axis.
CAM = Cam.__new__(Cam); _R = np.array([[-0.802903, 0.596108, 0.000955], [0.082986, 0.11336, -0.990082], [-0.590305, -0.794861, -0.140485]])
_D = float(os.environ.get('MND', 600)); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = 2500., (682.5, 384.), '../refs/myth/mnx_ref.jpg'
CAM.T = np.array([(32.0 - 682.5) / 2500., (402.5 - 384) / 2500., 1.]) * _D
if __name__ == '__main__': CAM.save('refcam/mnx_cam.json', 1365, 768)
