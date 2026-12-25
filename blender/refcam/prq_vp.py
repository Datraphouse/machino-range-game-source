import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# PRECISION DEFINED (game id prd, build id prq). 9 edges -> VP (3498, 4.6), .8 px; ring arcs at three stations -> f 1750; lateral slope .30 is a compromise between screen lines (.34) and uprights (.2)
CAM = Cam('../refs/myth/prq_ref.jpg', (3498, 4.6), 1750, .30, (682.5, 384), (18.5, 411.5), 1.8, 0, 0, 0)
if __name__ == '__main__': CAM.save('refcam/prq_cam.json', 1365, 768)
