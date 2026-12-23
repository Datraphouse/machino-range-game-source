import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Black Hunter (game id bhn, build id bhx) = Mythic Grade/Black Hunter.jpg. Camera fitted to 30 points shared by the photo and the turnaround sheet (0.885 mm per sheet px, bore = sheet y 150.5, muzzle = sheet x 233)
CAM = Cam.__new__(Cam); _R = np.array([[-0.910504, 0.413494, -0.001839], [0.076007, 0.162992, -0.983695], [-0.406452, -0.895799, -0.179833]]); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.T = np.array([-339.6015, 12.3381, 925.7735]); CAM.f, CAM.pp, CAM.ref = 1816.05, (682.5, 384), '../refs/myth/bhx_refm.jpg'
if __name__ == '__main__': CAM.save('refcam/bhx_cam.json', 1365, 768)
