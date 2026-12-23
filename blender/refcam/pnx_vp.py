import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Here Comes The Pain (game id pain, build id pnx) = Legendary Grade/Here Comes The Pain.jpg. Rotation + focal from 15 long edges, 6 cross edges, 3 uprights and the bore ellipses; depth from the sheet's length.
CAM = Cam.__new__(Cam); _R = np.array([[-0.84618, 0.53249, -0.02065], [0.12605, 0.16236, -0.97865], [-0.51777, -0.83072, -0.20451]]); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = 2120.9, (682.5, 384), '../refs/myth/pnx_ref.jpg'
_z = 1000.0; CAM.T = np.array([(17 - 682.5) / CAM.f * _z, (434 - 384) / CAM.f * _z, _z])     # bore centre at the muzzle face
if __name__ == '__main__': CAM.save('refcam/pnx_cam.json', 1365, 768)
