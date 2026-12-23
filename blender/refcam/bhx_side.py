import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Black Hunter turnaround sheet, left side profile, as a near-orthographic camera: every px outline in bhx_parts.py is a sheet px. 0.885 mm per px, muzzle x 233, bore y 150.5
CAM = Cam.__new__(Cam); CAM.X, CAM.Y, CAM.Z = np.array([-1., 0, 0]), np.array([0, 0, -1.]), np.array([0, -1., 0]); CAM.f = 2e5; CAM.T = np.array([0, 0, .885 * 2e5]); CAM.pp, CAM.ref = (233., 150.5), '../refs/myth/bhx_sheet.jpg'
