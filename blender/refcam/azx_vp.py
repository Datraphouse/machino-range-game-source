import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# AZAZEL (game id azz, build id azx). Pose solved from sheet-to-photo matches (1.5 mm per sheet px, body widths x0.75); origin = bore centre at the muzzle face.
CAM = Cam.__new__(Cam); _R = np.array([[-0.8062214536078104, 0.5914161221951509, 0.015295036781818556], [0.07651175388026588, 0.12986745624432317, -0.9885749315690703], [-0.5866454800479347, -0.7958400682400171, -0.14995221413186402]]); _R /= np.linalg.norm(_R, axis=0)
_D = float(os.environ.get('RBD', 2090.153028643185)); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = 3244.390549994522, (682.5, 384.), '../refs/myth/azx_ref.jpg'
CAM.T = np.array([(39.5753539870617 - 682.5) / CAM.f, (382.9918408856617 - 384) / CAM.f, 1.]) * _D
if __name__ == '__main__': CAM.save('refcam/azx_cam.json', 1365, 768)
