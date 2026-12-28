import sys, os, json; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# TARGETMASTER (game id tgm, build id tgq). Solved by work_pn/tgcam.py from long edges, cross edges and barrel rings; scaled .64 so the bullpup is about 780 mm long
CAM = Cam('../refs/myth/tgq_ref.jpg', (4043.4541, 13.2540), 2064.8168, 0.2577, (682.5, 384), (68.7579, 379.0043), 1.5, 0, 0, 0); CAM.T = CAM.T * .64 + CAM.X * 6
if __name__ == '__main__': CAM.save('refcam/tgq_cam.json', 1365, 768)
