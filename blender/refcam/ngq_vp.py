import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# NO MANS GUN (game id nmg, build id ngq). Single photo: 12 sub-pixel edges -> VP (4373, 24); shroud rings -> f 2300; seam + engraving uprights -> lateral slope .13
CAM = Cam('../refs/myth/ngq_ref.jpg', (4373, 24.1), 2300, .13, (682, 384), (72, 254.3), 2.4, 0)
if __name__ == '__main__': CAM.save('refcam/ngq_cam.json', 1365, 768)
