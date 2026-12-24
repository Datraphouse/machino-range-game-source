import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# ASMODEUS (game id asm, build id amx). Pose solved from 46 sheet-to-photo matches (1 mm per sheet px); origin = bore centre at the hood tip.
CAM = Cam.__new__(Cam); _R = np.array([[-0.889589931827851, 0.456672528059118, -0.008941773121425457], [0.08879511577332692, 0.15370197165185961, -0.9841194700467644], [-0.4480459581396298, -0.8762567580488967, -0.17728201648309547]]); _R /= np.linalg.norm(_R, axis=0)
_D = float(os.environ.get('RBD', 1291.5368911568548)); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = 1872.8116701212994, (682.5, 384.), '../refs/myth/amx_ref.jpg'
CAM.T = np.array([(20.527968005275284 - 682.5) / CAM.f, (424.3428670028293 - 384) / CAM.f, 1.]) * _D
if __name__ == '__main__': CAM.save('refcam/amx_cam.json', 1365, 768)
