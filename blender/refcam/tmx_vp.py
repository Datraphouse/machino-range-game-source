import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Teamaker (game id tmk, build id tmx). 13 long edges, 5 verticals, 1 depth edge, three tube rings, f 1900; origin = bore centre at the flash hider's tip.
CAM = Cam.__new__(Cam); _R = np.array([[-0.861405, 0.507808, 0.010609], [0.112475, 0.211079, -0.970976], [-0.495309, -0.835211, -0.23894]]); _R /= np.linalg.norm(_R, axis=0)
_D = float(os.environ.get('RBD', 950)); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = 1900., (682.5, 384.), '../refs/myth/tmx_ref.jpg'
CAM.T = np.array([(131. - 682.5) / 1900., (336.5 - 384) / 1900., 1.]) * _D
if __name__ == '__main__': CAM.save('refcam/tmx_cam.json', 1365, 768)
