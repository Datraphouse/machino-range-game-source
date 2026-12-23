import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Fine N Gory (game id fng, build id fgx) = Rare Grade/Fine N Gory.jpg. 25 long edges, 4 verticals and four barrel rings; x0 = muzzle face centre, z0 = bore.
CAM = Cam.__new__(Cam); _R = np.array([[-0.847193, 0.53127, 0.004081], [0.114811, 0.190574, -0.974936], [-0.518732, -0.82549, -0.222449]])
_D = float(os.environ.get('FGD', 1130)); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = 1900., (682.5, 384.), '../refs/myth/fgx_ref.jpg'
CAM.T = np.array([(14.1 - 682.5) / 1900., (410.7 - 384) / 1900., 1.]) * _D
if __name__ == '__main__': CAM.save('refcam/fgx_cam.json', 1365, 768)
