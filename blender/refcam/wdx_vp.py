import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Widowmaker (game id wdm, build id wdx). 15 long edges, 2 verticals, 2 cross edges, 3 rings, f 2600, turned ~26 deg (muzzle nearest); origin = bore centre at the brake's front.
CAM = Cam.__new__(Cam); _R = np.array([[-0.898218, 0.439494, -0.007107], [0.087572, 0.163085, -0.982718], [-0.430739, -0.883317, -0.184973]]); _R /= np.linalg.norm(_R, axis=0)
_D = float(os.environ.get('RBD', 1500)); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = 2600., (682.5, 384.), '../refs/myth/wdx_ref.jpg'
CAM.T = np.array([(38. - 682.5) / 2600., (438. - 384) / 2600., 1.]) * _D
if __name__ == '__main__': CAM.save('refcam/wdx_cam.json', 1365, 768)
