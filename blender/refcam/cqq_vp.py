import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# CLOSE QUARTERS (game id cqc, build id cqq). Traced on the flat side drawing (0.46 mm/px, bore row 167, muzzle column 88) through a near-parallel camera; the 3/4 photo's own camera is cqq_cam.json (ccfit.py)
CAM = Cam('../refs/myth/cqq_sheet.jpg', (1e9, 378.0), 2.0e5, 0.0, (672, 378), (88.0, 167.0), 1 / .46, 0)
if __name__ == '__main__': CAM.save('refcam/cqs_cam.json', 1344, 756)
