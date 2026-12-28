import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# SMALL AND MIGHTY (game id sam, build id saq). Yawed 52 deg off the muzzle axis, looking slightly down, nearly flat perspective
CAM = Cam('../refs/myth/saq_ref.jpg', (682.5 + 5000 * 1.289, 384 - 5000 * .264), 5000, .16, (682.5, 384), (354, 342), 3.1, 0)
if __name__ == '__main__': CAM.save('refcam/saq_cam.json', 1365, 768)
