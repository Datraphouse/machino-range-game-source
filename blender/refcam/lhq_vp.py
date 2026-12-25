import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# LIL HUSTLA (game id lhu, build id lhq). Solved by matching 30 photo points to the turnaround sheet; 1 sheet px = 0.42 mm.
_R = np.array([[0.8304035, -0.556851, -0.0186299], [-0.0983126, -0.1135322, -0.9886582], [0.5484202, 0.8228167, -0.1490231]]); _f = 2032.9071
CAM = Cam.__new__(Cam); CAM.X, CAM.Y, CAM.Z = -_R[:, 0], -_R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = _f, (569., 464.), '../refs/myth/lhq_ref.jpg'
CAM.T = np.array([-175.7171, -79.8215, 698.5743]) * 0.42
if __name__ == '__main__': CAM.save('refcam/lhq_cam.json', 1138, 928)
