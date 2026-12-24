import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Shot It (game id shi, build id shx): straight side-on photo (mirrored to muzzle left), long lens. .75 mm per px = 910 mm overall. Origin = bore centre on the muzzle face (60, 311).
CAM = Cam.__new__(Cam); CAM.X, CAM.Y, CAM.Z = np.array([-1., 0, 0]), np.array([0., 0, -1.]), np.array([0., -1., 0]); CAM.f, CAM.pp, CAM.ref = 12000., (682.5, 384.), '../refs/myth/shx_ref.jpg'
_D = 9000.; CAM.T = np.array([(60. - 682.5) / 12000, (311. - 384) / 12000, 1.]) * _D
if __name__ == '__main__': CAM.save('refcam/shx_cam.json', 1365, 768)
