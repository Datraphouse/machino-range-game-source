import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Veist Serpent (game id vsp, build id vsx). Photo mirrored so the muzzle is left. 18 long edges, 5 verticals, five scope rings, f 2600, turned 22 deg; origin = bore centre at the muzzle nut's face.
CAM = Cam.__new__(Cam); _R = np.array([[-0.927541, -0.373721, 0.000465], [-0.014516, 0.034783, -0.999289], [0.373439, -0.926889, -0.037688]]); _R /= np.linalg.norm(_R, axis=0); _R[:, 1] *= 1
_D = float(os.environ.get('RBD', 1900)); CAM.X, CAM.Y, CAM.Z = _R[:, 0], _R[:, 1], _R[:, 2]; CAM.f, CAM.pp, CAM.ref = 2600., (796.5, 336.), '../refs/myth/vsx_ref.jpg'
CAM.T = np.array([(31. - 796.5) / 2600., (305. - 336) / 2600., 1.]) * _D
if __name__ == '__main__': CAM.save('refcam/vsx_cam.json', 1593, 672)
