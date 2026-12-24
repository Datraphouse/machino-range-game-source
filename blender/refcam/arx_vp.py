import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# ARTHUR'S BLADE (game id art, build id arx). Pose solved from 24 sheet-to-photo matches (0.5 mm per sheet px); origin = bore centre at the muzzle face.
CAM = Cam.__new__(Cam); _R = np.array([[-0.8645693844093854, 0.5023514391825455, 0.01275974502874766], [0.03504634276359887, 0.08560746033909235, -0.9957123663956304], [-0.5012898696371887, -0.8604152452656288, -0.09161917001159899]]); _R /= np.linalg.norm(_R, axis=0)
_D = float(os.environ.get('RBD', 481.51109709926766)); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = 1638.0964322316443, (682.5, 384.), '../refs/myth/arx_ref.jpg'
CAM.T = np.array([(295.49753566918434 - 682.5) / CAM.f, (350.98435436139766 - 384) / CAM.f, 1.]) * _D
if __name__ == '__main__': CAM.save('refcam/arx_cam.json', 1365, 768)
