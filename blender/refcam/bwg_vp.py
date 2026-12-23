import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Bulldawg (game id bdg, build id bwg) = Rare Grade/Bulldawg.jpg. Rotation + focal from 14 long edges, 4 verticals, 4 cross edges, two canister rings and the sight screw.
CAM = Cam.__new__(Cam); _R = np.array([[-0.916795, 0.39903, -0.016215], [0.112443, 0.218958, -0.969234], [-0.383202, -0.890412, -0.245608]]); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = 1500., (682.5, 384), '../refs/myth/bwg_ref.jpg'
_z = 850.0; CAM.T = np.array([(21.5 - 682.5) / CAM.f * _z, (420.6 - 384) / CAM.f * _z, _z])      # x 0 = muzzle face
if __name__ == '__main__': CAM.save('refcam/bwg_cam.json', 1365, 768)
