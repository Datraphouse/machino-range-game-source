import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# I-Cannon (game id icn, build id icx) = Legendary Grade/I-Cannon.jpg MIRRORED (muzzle left). Rotation + focal from 17 long edges, the bar's front corners and the bore/chamber ellipses; scale from a 45 mm cylinder.
CAM = Cam.__new__(Cam); _R = np.array([[-0.90699, 0.42116, 0.00203], [-0.00833, -0.01313, -0.99988], [-0.42108, -0.90689, 0.01541]]); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = 1900.0, (682.5, 384), '../refs/myth/icx_ref.jpg'
_z = 520.0; CAM.T = np.array([(159 - 682.5) / CAM.f * _z, (299 - 384) / CAM.f * _z, _z])     # bore centre at the muzzle face
if __name__ == '__main__': CAM.save('refcam/icx_cam.json', 1365, 768)
