import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# PACKIN PISTUL (game id pkp, build id ppq). Single photo: 11 sub-pixel edges -> VP (3656.7, 23.4); 5 uprights at both ends -> f 1776, lateral slope .42
CAM = Cam('../refs/myth/ppq_ref.jpg', (3656.7, 23.4), 1776, .42, (569, 464), (37, 418), 5.0, 0, 0, -.9)
if __name__ == '__main__': CAM.save('refcam/ppq_cam.json', 1138, 928)
