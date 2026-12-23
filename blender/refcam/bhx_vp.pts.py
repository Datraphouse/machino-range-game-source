import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Black Hunter (game id bhn, build id bhx) = Mythic Grade/Black Hunter.jpg. Camera fitted to 30 points shared by the photo and the turnaround sheet (0.885 mm per sheet px, bore = sheet y 150.5, muzzle = sheet x 233)
CAM = Cam.__new__(Cam); _R = np.array([[-0.873368, 0.486826, 0.015132], [0.07822, 0.170856, -0.982186], [-0.480739, -0.856626, -0.1873]]); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.T = np.array([-327.7932, 12.6762, 1077.9794]); CAM.f, CAM.pp, CAM.ref = 2204.47, (682.5, 384), '../refs/myth/bhx_refm.jpg'
if __name__ == '__main__': CAM.save('refcam/bhx_cam.json', 1365, 768)
