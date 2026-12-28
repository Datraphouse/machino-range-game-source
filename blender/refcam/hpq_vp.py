import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# HAPPY TIMES (game id hpt, build id hpq). Solved by work_pn/hpcam.py; sheet px (a,b) -> x=-(a-185)*1.08, z=(160-b)*1.08*1.0465
CAM = Cam('../refs/myth/hpq_ref.jpg', (3521.9, 113.89), 1728.8, 0.1619, (682.5, 384), (161.37, 261.31), 2.1349, 0, 0, 0)
if __name__ == '__main__': CAM.save('refcam/hpq_cam.json', 1365, 768)
