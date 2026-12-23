import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Anarchist (game id anr, build id anx) = Rare Grade/Anarchist.jpg. Rotation + focal from 12 long edges, 3 verticals, muzzle and suppressor rings; bore through px (23.4, 375.8) = muzzle centre.
CAM = Cam.__new__(Cam); _R = np.array([[-0.865086, 0.501619, -0.002024], [0.08347, 0.13997, -0.986631], [-0.49463, -0.85369, -0.162956]]); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = 1900., (682.5, 384), '../refs/myth/anx_ref.jpg'
_z = 1100.0; CAM.T = np.array([(23.4 - 682.5) / CAM.f * _z, (375.8 - 384) / CAM.f * _z, _z])      # x 0 = muzzle face
if __name__ == '__main__': CAM.save('refcam/anx_cam.json', 1365, 768)
