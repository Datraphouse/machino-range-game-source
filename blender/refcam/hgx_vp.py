import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# He Gon' Let It Clank (game id hgl, build id hgx). 11 long edges, 7 verticals and the muzzle ring; x0 = muzzle ring centre, z0 = bore.
CAM = Cam.__new__(Cam); _R = np.array([[-0.876454, 0.481304, -0.013197], [0.078381, 0.11558, -0.990201], [-0.475062, -0.8689, -0.139025]])
_D = float(os.environ.get('HGD', 660)); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = 2250., (682.5, 384.), '../refs/myth/hgx_ref.jpg'
CAM.T = np.array([(138.7 - 682.5) / 2250., (283.4 - 384) / 2250., 1.]) * _D
if __name__ == '__main__': CAM.save('refcam/hgx_cam.json', 1365, 768)
