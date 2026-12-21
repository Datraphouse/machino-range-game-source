import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# SIX-NINER (game id vpr). VP = robust fit of 17 long edges, lens from the muzzle hole ellipse (13 x 41 px); 2.8 photo px per mm at the muzzle
CAM = Cam('../refs/myth/sxn_ref.jpg', (3000, 84), 1800, .25, (682.5, 384), (50, 329), 2.8, 0)
if __name__ == '__main__': CAM.save('refcam/sxn_cam.json', 1365, 768)
