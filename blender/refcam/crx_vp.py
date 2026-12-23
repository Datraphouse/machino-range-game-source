import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Crime Stopper (game id crs, build id crx) = Legendary Grade/Crime Stopper.jpg. Camera solved on 23 points shared by the photo and the turnaround sheet (1.3 mm per sheet px, muzzle = sheet x 35, bore = sheet y 132.5)
CAM = Cam.__new__(Cam); _R = np.array([[-0.871467, 0.490212, 0.015407], [0.116476, 0.237374, -0.96441], [-0.476422, -0.838657, -0.263962]]); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.T = np.array([-297.78, 31.40, 818.21]); CAM.f, CAM.pp, CAM.ref = 1836.982, (682.5, 384), '../refs/myth/crx_ref.jpg'
if __name__ == '__main__': CAM.save('refcam/crx_cam.json', 1365, 768)
