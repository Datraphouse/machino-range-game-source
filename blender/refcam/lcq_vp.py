import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# LUCIFER (game id lcf, build id lcq). Solved by matching 46 photo points to the turnaround sheet; 1 sheet px = 1.7 mm.
_R = np.array([[0.8886607, -0.4584805, -0.0088174], [-0.0805492, -0.1371394, -0.9872713], [0.4514354, 0.8780595, -0.1588007]]); _f = 1525.7194
CAM = Cam.__new__(Cam); CAM.X, CAM.Y, CAM.Z = -_R[:, 0], -_R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = _f, (682.5, 384.), '../refs/myth/lcq_ref.jpg'
CAM.T = np.array([-192.3374, 2.4649, 462.4396]) * 1.7
if __name__ == '__main__': CAM.save('refcam/lcq_cam.json', 1365, 768)
