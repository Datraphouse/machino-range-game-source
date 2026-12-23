import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Bloody Massacre (game id bmx) = Mythic Grade/Bloody Massacre.jpg. Camera fitted to 20 matching points between the photo and the turnaround sheet; turn held by the muzzle ring ellipse
CAM = Cam.__new__(Cam); _R = np.array([[-0.900602, 0.434181, -0.020083], [0.091037, 0.14325, -0.985491], [-0.425005, -0.889363, -0.168538]]); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.T = np.array([-111.7444, -15.7529, 397.6028]); CAM.f, CAM.pp, CAM.ref = 1444.57, (682.5, 384), '../refs/myth/bmy_ref.jpg'
if __name__ == '__main__': CAM.save('refcam/bmy_cam.json', 1365, 768)
