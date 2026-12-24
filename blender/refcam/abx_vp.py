import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# ABBADON (game id abd, build id abx). Pose solved from 19 sheet-to-photo matches (1.12 mm per sheet px), f 2437, turned ~35 deg; origin = bore centre at the muzzle face.
CAM = Cam.__new__(Cam); _R = np.array([[-0.8222931453090822, 0.5688390894766393, -0.016002295492976853], [0.0798647382754808, 0.08751621510937363, -0.9929564621236501], [-0.5634319894697541, -0.8177793115359886, -0.11739416878975145]]); _R /= np.linalg.norm(_R, axis=0)
_D = float(os.environ.get('RBD', 1463.3)); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = 2437.5, (682.5, 384.), '../refs/myth/abx_ref.jpg'
CAM.T = np.array([(37.41 - 682.5) / CAM.f, (395.47 - 384) / CAM.f, 1.]) * _D
if __name__ == '__main__': CAM.save('refcam/abx_cam.json', 1365, 768)
