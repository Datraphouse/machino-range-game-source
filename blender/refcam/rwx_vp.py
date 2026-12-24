import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Refined Warbeast (game id rwb, build id rwx). 23 long edges, 6 verticals, 4 depth edges, octagon muzzle ring, f 3000; origin = muzzle face centre on the bore.
CAM = Cam.__new__(Cam); _R = np.array([[-0.789931, 0.613141, -0.008138], [0.05487, 0.057461, -0.996839], [-0.610735, -0.787881, -0.079033]]); _R /= np.linalg.norm(_R, axis=0)
_D = float(os.environ.get('RWD', 1090)); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = 3000., (796.5, 336.), '../refs/myth/rwx_ref.jpg'
CAM.T = np.array([(54.1 - 796.5) / 3000., (320.8 - 336) / 3000., 1.]) * _D
if __name__ == '__main__': CAM.save('refcam/rwx_cam.json', 1593, 672)
