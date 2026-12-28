import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# GODSLAYER GX (game id gsx, build id gsq). Solved from the round bore and 19 long edges (gsfit.py)
CAM = Cam('../refs/myth/gsq_ref.jpg', (3158.4, 43.7), 1698.4, 0.2728, (682.5, 384), (44.11, 417.58), 2.1000, 0)
if __name__ == '__main__': CAM.save('refcam/gsq_cam.json', 1365, 768)
