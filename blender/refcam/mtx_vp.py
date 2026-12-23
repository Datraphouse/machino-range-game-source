import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Mama's Toys (game id mam, build id mtx). 23 long edges, 2 verticals and 5 depth edges; x0 = muzzle face, z0 = bore.
CAM = Cam.__new__(Cam); _R = np.array([[-0.830372, -0.557077, -0.01216], [0.083453, -0.145911, 0.985772], [-0.550925, 0.817542, 0.16765]])
_D = float(os.environ.get('MTD', 1000)); CAM.X, CAM.Y, CAM.Z = _R[:, 0], -_R[:, 1], -_R[:, 2]; CAM.f, CAM.pp, CAM.ref = 1850., (682.5, 384.), '../refs/myth/mtx_ref.jpg'
CAM.T = np.array([(157.0 - 682.5) / 1850., (318.0 - 384) / 1850., 1.]) * _D
if __name__ == '__main__': CAM.save('refcam/mtx_cam.json', 1365, 768)
