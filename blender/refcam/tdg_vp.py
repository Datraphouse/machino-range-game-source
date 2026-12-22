import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# 1000 Degrees (game id tkd) = Uncommon Grade/1000 Degress.jpg (1365x768). Widths from the turnaround (1000 Degrees.jpg): barrel 56 mm = 64 px in the top view
CAM = Cam('../refs/myth/tdg_ref.jpg', (2400.0, 83.0), 2000, .07, (683, 384), (164, 317.5), 3.55, 0)
if __name__ == '__main__': CAM.save('refcam/tdg_cam.json', 1365, 768)
