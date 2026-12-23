import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Black Hunter (game id bhn, build id bhx) = Mythic Grade/Black Hunter.jpg. Camera fitted to 30 points shared by the photo and the turnaround sheet (0.885 mm per sheet px, bore = sheet y 150.5, muzzle = sheet x 233)
CAM = Cam.__new__(Cam); _R = np.array([[-0.902782, 0.430097, -0.000745], [0.075365, 0.156487, -0.9848], [-0.423443, -0.889116, -0.173688]]); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.T = np.array([-331.8941, 11.9142, 962.4727]); CAM.f, CAM.pp, CAM.ref = 1897.96, (682.5, 384), '../refs/myth/bhx_refm.jpg'
if __name__ == '__main__': CAM.save('refcam/bhx_cam.json', 1365, 768)
