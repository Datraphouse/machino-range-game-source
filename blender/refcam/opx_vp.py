import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Opp Stoppa (game id ops, build id opx). 20 long edges, 7 verticals, 5 depth edges, 2 lens rings, f 1900; z0 = tube axis, x0 = px u 60 on the axis.
CAM = Cam.__new__(Cam); _R = np.array([[-0.806706, 0.590883, -0.00909], [0.105117, 0.128341, -0.986143], [-0.581529, -0.796483, -0.165645]])
_k = .0064; _R = np.stack([_R[:, 0] - _k * _R[:, 2], _R[:, 1], _R[:, 2] + _k * _R[:, 0]], 1); _R /= np.linalg.norm(_R, axis=0)  # tube silhouettes put the axis .37 deg off the edge solve
_D = float(os.environ.get('OPD', 1000)); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = 1900., (682.5, 384.), '../refs/myth/opx_ref.jpg'
CAM.T = np.array([(60.0 - 682.5) / 1900., (321.3 - 384) / 1900., 1.]) * _D - 1.3 * CAM.Z
if __name__ == '__main__': CAM.save('refcam/opx_cam.json', 1365, 768)
