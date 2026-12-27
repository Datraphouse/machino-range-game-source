import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# PREMUIM HAMMER (game id phm, build id phq). 11 long edges -> VP (4568.8, 27.3); regular 8-sided cylinder corners -> f 1551, lateral .328 (rms ~2 px). Bore axis = copper coil axis; scale from a 122 mm grip
CAM = Cam('../refs/myth/phq_ref.jpg', (4568.8, 27.3), 1551, .328, (682.5, 384), (45, 415), 3.15, 0, 0, 0)
if __name__ == '__main__': CAM.save('refcam/phq_cam.json', 1365, 768)
