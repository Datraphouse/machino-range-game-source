import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Portable Atomizer (game id pat, build id ptx) = Rare Grade/Portable Atomizer.jpg. Rotation + focal from 14 long edges, 2 cross edges, 3 uprights, bore + lens ellipses.
CAM = Cam.__new__(Cam); _R = np.array([[-0.80596, 0.59197, -0.00123], [0.08641, 0.1156, -0.98953], [-0.58563, -0.79763, -0.14432]]); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = 2104.7, (682.5, 384), '../refs/myth/ptx_ref.jpg'
_z = 1230.0; CAM.T = np.array([(478 - 682.5) / CAM.f * _z, (338 - 384) / CAM.f * _z, _z])     # bore centre at the muzzle face
if __name__ == '__main__': CAM.save('refcam/ptx_cam.json', 1365, 768)
