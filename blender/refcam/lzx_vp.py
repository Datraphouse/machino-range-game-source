import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
import numpy as np
from refcam_vp import Cam
# Lazzer Blazzer (game id lzb, build id lzx). 22 long edges, 7 verticals and 6 depth edges; x0 = muzzle face, z0 = bore.
CAM = Cam.__new__(Cam); _R = np.array([[-0.912502, -0.409065, 0.002545], [0.077605, -0.166999, 0.982898], [-0.401644, 0.897094, 0.184132]])
_D = float(os.environ.get('LZD', 800)); CAM.X, CAM.Y, CAM.Z = _R[:, 0], -_R[:, 1], -_R[:, 2]; CAM.f, CAM.pp, CAM.ref = 1560., (569., 464.), '../refs/myth/lzx_ref.jpg'
CAM.T = np.array([(13.0 - 569) / 1560., (362.4 - 464) / 1560., 1.]) * _D
if __name__ == '__main__': CAM.save('refcam/lzx_cam.json', 1138, 928)
