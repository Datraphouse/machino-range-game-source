import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Whack Em (game id wke, build id wkx). 17 long edges, 4 verticals, 3 cross edges, 2 rings, f 1800, turned ~30 deg (muzzle nearest); origin = bore centre at the brake's front.
CAM = Cam.__new__(Cam); _R = np.array([[-0.862811, 0.50546, -0.008198], [0.07699, 0.115359, -0.990336], [-0.49963, -0.855104, -0.138448]]); _R /= np.linalg.norm(_R, axis=0)
_D = float(os.environ.get('RBD', 890)); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = 1800., (682.5, 384.), '../refs/myth/wkx_ref.jpg'
CAM.T = np.array([(43. - 682.5) / 1800., (347.6 - 384) / 1800., 1.]) * _D
if __name__ == '__main__': CAM.save('refcam/wkx_cam.json', 1365, 768)
