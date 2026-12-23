import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Domestic Assaulter (game id dom, build id dmx) = Rare Grade/Domestic Assaulter.jpg. 19 long edges, 3 verticals and 2 muzzle rings; x0 = muzzle face centre, z0 = bore.
CAM = Cam.__new__(Cam); _R = np.array([[-0.802721, 0.596069, -0.018442], [0.075902, 0.071446, -0.994552], [-0.591504, -0.799748, -0.102594]])
CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = 2000., (682.5, 384.), '../refs/myth/dmx_ref.jpg'
CAM.T = np.array([(35.9 - 682.5) / 2000., (329.5 - 384) / 2000., 1.]) * 1000.
if __name__ == '__main__': CAM.save('refcam/dmx_cam.json', 1365, 768)
