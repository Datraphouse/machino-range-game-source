import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# PORTABLE DEFENSE WEAPON (game id pdw, build id pdq). Single photo: 9 sub-pixel edges -> VP (5120.7, -21.4); 7 uprights + muzzle ellipse w/h .19 -> f 2150, lateral slope .37
CAM = Cam('../refs/myth/pdq_ref.jpg', (5120.7, -21.4), 2150, .37, (682.5, 384), (70.5, 199), 3.8, 0, 0, 0)
if __name__ == '__main__': CAM.save('refcam/pdq_cam.json', 1365, 768)
