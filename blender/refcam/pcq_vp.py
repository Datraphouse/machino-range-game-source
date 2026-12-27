import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# PEACEMAKER (game id pcm, build id pcq). Solved from 22 photo/turnaround matches + 8 long edges + the muzzle barrel's ellipse (work_pn/pccam.py)
CAM = Cam('../refs/myth/pcq_ref.jpg', (4347, 31.6), 2237, .244, (682.5, 384), (35.9, 358.8), 1.96, 0, 0, 0)
if __name__ == '__main__': CAM.save('refcam/pcq_cam.json', 1365, 768)
