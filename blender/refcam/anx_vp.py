import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# ANACONDREAD (game id ana, build id anx). Pose solved from 11 bore-parallel edges + the round reticle on the sight screen, f 2400, turned ~28 deg; origin = bore centre at the muzzle face.
CAM = Cam.__new__(Cam); _R = np.array([[-0.900777, 0.43294, -0.034108], [0.082043, 0.092523, -0.992325], [-0.426462, -0.896662, -0.118862]]); _R /= np.linalg.norm(_R, axis=0)
_D = float(os.environ.get('RBD', 1330.)); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = 2400., (682.5, 384.), '../refs/myth/anx_ref.jpg'
CAM.T = np.array([(27. - 682.5) / CAM.f, (363. - 384) / CAM.f, 1.]) * _D
if __name__ == '__main__': CAM.save('refcam/anx_cam.json', 1365, 768)
