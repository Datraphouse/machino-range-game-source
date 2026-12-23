import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Hard N Stiff (game id hns, build id hnx) = Rare Grade/Hard N Stiff.jpg. 20 long edges, 5 verticals and four rings; x0 = muzzle face centre, z0 = bore.
CAM = Cam.__new__(Cam); _R = np.array([[-0.785393, 0.618985, 0.003966], [0.079974, 0.107823, -0.990948], [-0.61381, -0.777967, -0.134186]])
_D = float(os.environ.get('HND', 1500)); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = 3000., (796.5, 336.), '../refs/myth/hnx_ref.jpg'
CAM.T = np.array([(62.0 - 796.5) / 3000., (332.2 - 336) / 3000., 1.]) * _D
if __name__ == '__main__': CAM.save('refcam/hnx_cam.json', 1593, 672)
