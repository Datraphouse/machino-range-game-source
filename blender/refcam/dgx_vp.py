import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Doggyshot (game id dog, build id dgx) = Rare Grade/Doggyshot.jpg, mirrored so the muzzle points left. Square side view; lens length from the parallax of the vent and stock openings. Rail pitch 20 px = 10 mm.
CAM = Cam.__new__(Cam); CAM.X, CAM.Y, CAM.Z = np.array([-1., 0, 0]), np.array([0., 0, -1.]), np.array([0., -1., 0]); CAM.f, CAM.pp, CAM.ref = 4880., (704, 384), '../refs/myth/dgx_ref.jpg'
CAM.T = np.array([(42 - 704) / 2., (312 - 384) / 2., 2440.])
if __name__ == '__main__': CAM.save('refcam/dgx_cam.json', 1408, 768)
