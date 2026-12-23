import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Hylex-676 (game id hyl, build id hyx). 14 long edges, 5 verticals and three collar arcs; x0 = front face of the muzzle brake, z0 = bore.
CAM = Cam.__new__(Cam); _R = np.array([[-0.788104, 0.615528, 0.004192], [0.016951, 0.02851, -0.99945], [-0.615309, -0.787599, -0.032903]])
_D = float(os.environ.get('HYD', 1230)); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = 2900., (682.5, 384.), '../refs/myth/hyx_ref.jpg'
CAM.T = np.array([(74.0 - 682.5) / 2900., (305.0 - 384) / 2900., 1.]) * _D
if __name__ == '__main__': CAM.save('refcam/hyx_cam.json', 1365, 768)
