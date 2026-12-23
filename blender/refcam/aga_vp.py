import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Atomic Age (game id atm, build id aga) = Rare Grade/Atomic Age.jpg. Rotation + focal from 11 long edges, 3 verticals, 2 muzzle bores and 2 round windows; bore through px (45.2, 361.5) = upper muzzle centre.
CAM = Cam.__new__(Cam); _R = np.array([[-0.845811, 0.533366, -0.011166], [0.091286, 0.124075, -0.988065], [-0.525614, -0.836736, -0.153633]]); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = 1900., (682.5, 384), '../refs/myth/aga_ref.jpg'
_z = 1100.0; CAM.T = np.array([(45.2 - 682.5) / CAM.f * _z, (361.5 - 384) / CAM.f * _z, _z])      # x 0 = muzzle face
if __name__ == '__main__': CAM.save('refcam/aga_cam.json', 1365, 768)
