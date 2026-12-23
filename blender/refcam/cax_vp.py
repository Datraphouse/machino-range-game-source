import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Cobalt Arms (game id cob, build id cax) = Rare Grade/Cobalt Arms.jpg. Rotation + focal from 14 long edges, 4 uprights, 3 cross edges of the sight and the muzzle ring.
CAM = Cam.__new__(Cam); _R = np.array([[-0.896318, 0.443227, -0.012772], [0.08162, 0.136608, -0.987257], [-0.435835, -0.885939, -0.158621]]); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = 2000., (682.5, 384), '../refs/myth/cax_ref.jpg'
_z = 1080.0; CAM.T = np.array([(22.4 - 682.5) / CAM.f * _z, (367.8 - 384) / CAM.f * _z, _z])      # x 0 = barrel face
if __name__ == '__main__': CAM.save('refcam/cax_cam.json', 1365, 768)
