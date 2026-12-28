import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# LIL BESSIE (game id lbs, build id lsq). Solved by matching 26 photo points to the turnaround sheet; 1 sheet px = 1.35 mm.
_R = np.array([[0.6514884, -0.7585981, 0.0095811], [-0.2006718, -0.1844898, -0.9621301], [0.7316377, 0.6248939, -0.2724222]]); _f = 1696.7378
CAM = Cam.__new__(Cam); CAM.X, CAM.Y, CAM.Z = -_R[:, 0], -_R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = _f, (682.5, 384.), '../refs/myth/lsq_ref.jpg'
CAM.T = np.array([-181.3488, 26.2645, 516.8866]) * 1.35 + np.array([-1.4, -0.5, 0.])
if __name__ == '__main__': CAM.save('refcam/lsq_cam.json', 1365, 768)
