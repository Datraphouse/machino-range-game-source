import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Little Man (game id ltm, build id ltx) = Rare Grade/Little Man.jpg. No turnaround: rotation + focal from 9 long edges, 5 cross edges and 4 collar rings (scratch ltsolve.py); bore through px (100, 353.9).
CAM = Cam.__new__(Cam); _R = np.array([[-0.73942, 0.67314, -0.01143], [0.16806, 0.16811, -0.97134], [-0.65192, -0.72015, -0.23744]]); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = 1742.6, (682.5, 384), '../refs/myth/ltx_ref.jpg'
_z = 600.0; CAM.T = np.array([(100 - 682.5) / CAM.f * _z, (353.94 - 384) / CAM.f * _z, _z]) + CAM.X * 11.4      # x 0 = muzzle tips
if __name__ == '__main__': CAM.save('refcam/ltx_cam.json', 1365, 768)
