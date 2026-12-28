import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# OFFICER'S BELOVED (game id ofb, build id ofq). Solved by work_pn/ofcam.py; sheet px (a,b) -> x=-(a-38)*1.4, z=(132-b)*1.4*0.9959
CAM = Cam('../refs/myth/ofq_ref.jpg', (4388.9, 19.00), 1895.8, 0.2855, (682.5, 384), (9.47, 360.66), 2.0193, 0, 0, 0)
if __name__ == '__main__': CAM.save('refcam/ofq_cam.json', 1365, 768)
