import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# CELEBRATION OF WAR (game id cel, build id clq). Solved by work_pn/clcam.py; sheet px (a,b) -> x=-(a-558)*1.2, z=(262-b)*1.2*1.0333
CAM = Cam('../refs/myth/clq_ref.jpg', (4802.2, 30.67), 2387.3, 0.2015, (682.5, 384), (51.65, 416.26), 2.1141, 0, 0, 0)
if __name__ == '__main__': CAM.save('refcam/clq_cam.json', 1365, 768)
