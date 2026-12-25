import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# POINT BLANK (game id ptb, build id ptq). Single photo: 14 sub-pixel edges -> VP (3369.8, -16.4); 5 uprights + muzzle ellipse -> f 1850, lateral slope .25
CAM = Cam('../refs/myth/ptq_ref.jpg', (3369.8, -16.4), 1850, .25, (682.5, 384), (40, 355.5), 2.5, 0, 0, 0)
if __name__ == '__main__': CAM.save('refcam/ptq_cam.json', 1365, 768)
