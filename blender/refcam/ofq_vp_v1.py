import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# OFFICER'S BELOVED (game id ofb, build id ofq). Solved by work_pn/ofcam.py; sheet px (a,b) -> x=-(a-38)*1.4, z=(132-b)*1.4*1.0655
CAM = Cam('../refs/myth/ofq_ref.jpg', (4144.4, 45.90), 974.2, 0.4750, (682.5, 384), (13.19, 361.11), 1.8810, 0, 0, 0)
if __name__ == '__main__': CAM.save('refcam/ofq_cam.json', 1365, 768)
