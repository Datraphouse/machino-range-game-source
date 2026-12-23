import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Lot-73 (game id lot, build id lox) = Rare Grade/Lot-73.jpg. Rotation + focal from 11 long edges, 1 cross edge, 2 verticals and 4 barrel rings (scratch loxsolve.py); bore through px (60, 261.5) = muzzle centre.
CAM = Cam.__new__(Cam); _R = np.array([[-0.835775, 0.549071, -0.000652], [0.066801, 0.100504, -0.992692], [-0.544993, -0.829711, -0.120677]]); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = 2917.9, (682.5, 384), '../refs/myth/lox_ref.jpg'
_z = 1055.0; CAM.T = np.array([(60 - 682.5) / CAM.f * _z, (261.504 - 384) / CAM.f * _z, _z])      # x 0 = muzzle face
if __name__ == '__main__': CAM.save('refcam/lox_cam.json', 1365, 768)
