import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# The Balboa (game id bal) = Uncommon Grade/The Balboa.jpg (1365x768). VP from 13 snapped long edges; same photo rig as the Hamburger (f, lat reused, checked on the muzzle + cylinder ellipses)
CAM = Cam('../refs/myth/blb_ref.jpg', (4546.0, -64.0), 2100, .34, (682.5, 384), (25.5, 248.5), 5.2, 0)
if __name__ == '__main__': CAM.save('refcam/blb_cam.json', 1365, 768)
