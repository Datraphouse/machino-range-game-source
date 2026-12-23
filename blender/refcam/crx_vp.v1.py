import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Crime Stopper (game id crs, build id crx) = Legendary Grade/Crime Stopper.jpg. Camera solved on 23 points shared by the photo and the turnaround sheet (1.3 mm per sheet px, muzzle = sheet x 35, bore = sheet y 132.5)
CAM = Cam.__new__(Cam); _R = np.array([[-0.859201, 0.511554, 0.009286], [0.118208, 0.216135, -0.969181], [-0.497796, -0.831624, -0.246174]]); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.T = np.array([-297.6091, 31.576, 880.8585]); CAM.f, CAM.pp, CAM.ref = 1971.48, (682.5, 384), '../refs/myth/crx_ref.jpg'
if __name__ == '__main__': CAM.save('refcam/crx_cam.json', 1365, 768)
