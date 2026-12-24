import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# A.S.R (game id asr, build id asx). 16 long edges, 3 verticals, 2 cross edges, 3 rings, f 1800, turned ~34 deg (muzzle nearest); origin = bore centre at the suppressor's black front ring.
CAM = Cam.__new__(Cam); _R = np.array([[-0.825762, 0.564018, -0.00106], [0.091482, 0.132082, -0.987008], [-0.55655, -0.815131, -0.160666]]); _R /= np.linalg.norm(_R, axis=0)
_D = float(os.environ.get('RBD', 1000)); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = 1800., (682.5, 384.), '../refs/myth/asx_ref.jpg'
CAM.T = np.array([(41. - 682.5) / 1800., (442. - 384) / 1800., 1.]) * _D
if __name__ == '__main__': CAM.save('refcam/asx_cam.json', 1365, 768)
