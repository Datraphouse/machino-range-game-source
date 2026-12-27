import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# PACKIN HEAT (game id pkh, build id pkq). Solved from 30 photo/turnaround matches + 5 long edges (work_pn/pkcam.py); sheet px (a,b) -> x=-(a-30)*.6, z=(441-b)*.6
CAM = Cam('../refs/myth/pkq_ref.jpg', (7062.4, -131.85), 2937.2, .2827, (682.5, 384), (41.61, 199.23), 3.8818, 0, 0, 0)
if __name__ == '__main__': CAM.save('refcam/pkq_cam.json', 1365, 768)
