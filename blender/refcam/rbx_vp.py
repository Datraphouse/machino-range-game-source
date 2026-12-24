import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Rick Blaschez (game id rbz, build id rbx). 26 long edges, 7 verticals, 4 depth edges, bore ring + tube cap ring, f 1900; origin = bore centre on the muzzle face.
CAM = Cam.__new__(Cam); _R = np.array([[-0.859575, 0.510998, -0.003425], [0.079493, 0.127092, -0.9887], [-0.504789, -0.850134, -0.149866]]); _R /= np.linalg.norm(_R, axis=0)
_D = float(os.environ.get('RBD', 900)); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = 1900., (682.5, 384.), '../refs/myth/rbx_ref.jpg'
CAM.T = np.array([(26. - 682.5) / 1900., (350.4 - 384) / 1900., 1.]) * _D
if __name__ == '__main__': CAM.save('refcam/rbx_cam.json', 1365, 768)
