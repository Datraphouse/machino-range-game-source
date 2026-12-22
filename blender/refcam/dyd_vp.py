import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# Dirty Dan (game id ddn) = Uncommon Grade/Dirty Dan.jpg (1365x768). True widths from the turnaround (Dirty Dan red.jpg): front view 3.7 px/mm, muzzle spacing 36 mm
CAM = Cam('../refs/myth/dyd_ref.jpg', (3656.0, -45.0), 2050, .28, (683, 384), (157, 291), 4.65, 0)
if __name__ == '__main__': CAM.save('refcam/dyd_cam.json', 1365, 768)
