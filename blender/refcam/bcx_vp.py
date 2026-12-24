import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# BEARCAT BLOWER (game id bcb, build id bcx). 5 long edges, 4 verticals, 2 muzzle rings, free focal; origin = bore centre on the front face of the gold muzzle ring.
CAM = Cam.__new__(Cam); _R = np.array([[-0.5392106628201615, 0.8421654499181326, -0.0030357972975007057], [0.17747696568733276, 0.11010737453367614, -0.977945955931982], [-0.8232580323030316, -0.5278576711931827, -0.20883603906186884]]); _R /= np.linalg.norm(_R, axis=0)
_D = float(os.environ.get('RBD', 620)); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = 1932.2595164614866, (583.5, 456.), '../refs/myth/bcx_ref.jpg'
CAM.T = np.array([(127.39670042487028 - 583.5) / CAM.f, (445.98234136822316 - 456) / CAM.f, 1.]) * _D
if __name__ == '__main__': CAM.save('refcam/bcx_cam.json', 1167, 912)
