import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Falcon-56 (game id fal, build id fcx) = Rare Grade/Falcon-56.jpg. 21 long edges, 6 verticals and the bore ring; x0 = muzzle face centre, z0 = bore.
CAM = Cam.__new__(Cam); _R = np.array([[-0.755024, 0.655659, -0.007055], [0.057942, 0.055998, -0.996748], [-0.653132, -0.752978, -0.08027]])
_D = float(os.environ.get('FCD', 1900)); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = 3300., (796.5, 336.), '../refs/myth/fcx_ref.jpg'
CAM.T = np.array([(49.1 - 796.5) / 3300., (355.2 - 336) / 3300., 1.]) * _D
if __name__ == '__main__': CAM.save('refcam/fcx_cam.json', 1593, 672)
