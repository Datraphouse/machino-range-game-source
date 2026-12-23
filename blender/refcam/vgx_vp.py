import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Vanguard (game id vgd, build id vgx) = Rare Grade/Vanguard.jpg. No turnaround: rotation + focal from 14 long edges, 4 cross edges, 5 uprights and the chamber-mouth ellipses; scale from a 100 mm grip.
CAM = Cam.__new__(Cam); _R = np.array([[-0.90774, 0.41947, -0.00792], [0.06916, 0.13099, -0.98897], [-0.4138, -0.89827, -0.14791]]); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = 2492.7, (682.5, 384), '../refs/myth/vgx_ref.jpg'
_z = 840.0; CAM.T = np.array([(24 - 682.5) / CAM.f * _z, (248 - 384) / CAM.f * _z, _z])     # bore centre at the muzzle face
if __name__ == '__main__': CAM.save('refcam/vgx_cam.json', 1365, 768)
