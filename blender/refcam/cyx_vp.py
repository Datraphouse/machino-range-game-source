import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Cyclone (game id cyc, build id cyx) = Rare Grade/Cyclone.jpg. Rotation + focal from 20 long edges, 4 uprights, 2 cross edges of the sight, the cylinder rim and a tube band. Cylinder radius taken as 23.5 mm.
CAM = Cam.__new__(Cam); _R = np.array([[-0.895321, 0.445255, -0.012195], [0.102808, 0.179933, -0.978292], [-0.433395, -0.877139, -0.206873]]); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = 1500., (531, 504), '../refs/myth/cyx_ref.jpg'
_C = np.array([(815.8 - 531) / 1500., (416.5 - 504) / 1500., 1.]) * 642.08      # rear rim of the cylinder
CAM.T = _C + CAM.Z * 15.0 + CAM.X * 317.0      # x 0 = shroud face, z 0 = bore, y 0 = mid plane
if __name__ == '__main__': CAM.save('refcam/cyx_cam.json', 1062, 1008)
