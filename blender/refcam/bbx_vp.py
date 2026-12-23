import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Baby Bouncer (game id bby, build id bbx) = Rare Grade/Baby Bouncer.jpg. Rotation + focal from 11 long edges, 3 verticals, 2 cross edges, the muzzle rim and the side dial; bore through px (256.7, 372.4).
CAM = Cam.__new__(Cam); _R = np.array([[-0.738796, 0.673533, -0.023082], [0.152591, 0.13382, -0.979187], [-0.656426, -0.726942, -0.201641]]); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = 1660., (682.5, 384), '../refs/myth/bbx_ref.jpg'
_z = 1100.0; CAM.T = np.array([(256.7 - 682.5) / CAM.f * _z, (372.4 - 384) / CAM.f * _z, _z])      # x 0 = muzzle face
if __name__ == '__main__': CAM.save('refcam/bbx_cam.json', 1365, 768)
