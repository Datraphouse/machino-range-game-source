import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# DELTA (game id dlt, build id dlq). Fitted to 30 points between the flat data sheet (1.15 mm/px, bore py 217, muzzle px 44), the top view widths and the 3/4 photo (dlfit.py)
CAM = Cam('../refs/myth/dlq_ref.jpg', (5812.0, -42.3), 2927.6, 0.2337, (682.5, 384), (21.94, 442.95), 1.9426, 0)
if __name__ == '__main__': CAM.save('refcam/dlq_cam.json', 1365, 768)
