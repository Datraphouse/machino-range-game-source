import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# LITESHOW (game id lsw, build id lwq). Solved from the round core and 9 long edges (lsfit.py)
CAM = Cam('../refs/myth/lwq_ref.jpg', (3668.6, 80.6), 1777.6, 0.2230, (682.5, 384), (57.30, 261.20), 2.6000, 0)
if __name__ == '__main__': CAM.save('refcam/lwq_cam.json', 1365, 768)
