import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# BIG BANG (game id hxr, build id bgb). VP from the barrel top / rail edges -> far right; edges near parallel + 23 px muzzle face -> long lens f 20000, ~19 deg yaw; ~3 px per mm at the muzzle
CAM = Cam('../refs/myth/bgb_ref.jpg', (59700, -880), 20000, .15, (682.5, 384), (50, 232), 3.0, 0)
if __name__ == '__main__': CAM.save('refcam/bgb_cam.json', 1365, 768)
