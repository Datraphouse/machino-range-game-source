import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# PLATINUM LASER (game id ptl, build id plq). Single photo: 11 sub-pixel edges -> VP (3982.9, -38.1); 5 uprights at both ends -> f 1776, lateral slope .42
CAM = Cam('../refs/myth/plq_ref.jpg', (3982.9, -38.1), 1776, .42, (682.5, 384), (24, 315.9), 1.75, 0, 0, 0)
if __name__ == '__main__': CAM.save('refcam/plq_cam.json', 1365, 768)
