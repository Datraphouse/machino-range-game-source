import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# PORTABLE BLACK LAUNCHER (game id pbl, build id pbq). VP from the cage tubes, focal + depth from the strap hoop and bell lip coming out as circles on the bore axis
_V, _F = (2550., 78.), 1850.
CAM = Cam('../refs/myth/pbq_ref.jpg', _V, _F, (_V[0] - 682.5) * (384 - _V[1]) / ((384 - _V[1]) ** 2 + _F ** 2), (682.5, 384), (181., 447.), 2.5, 0.)
if __name__ == '__main__': CAM.save('refcam/pbq_cam.json', 1365, 768)
