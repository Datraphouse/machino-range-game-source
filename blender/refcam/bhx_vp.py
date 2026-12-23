import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Black Hunter (game id bhn, build id bhx) = Mythic Grade/Black Hunter.jpg. Camera fitted to 30 points shared by the photo and the turnaround sheet (0.885 mm per sheet px, bore = sheet y 150.5, muzzle = sheet x 233)
CAM = Cam.__new__(Cam); _R = np.array([[-0.880703, 0.473501, -0.012646], [0.079082, 0.120663, -0.989539], [-0.467021, -0.872489, -0.143713]]); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.T = np.array([-329.218, 13.6304, 951.1885]); CAM.f, CAM.pp, CAM.ref = 1940.76, (682.5, 384), '../refs/myth/bhx_ref.jpg'
if __name__ == '__main__': CAM.save('refcam/bhx_cam.json', 1365, 768)
