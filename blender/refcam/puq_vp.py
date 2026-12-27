import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# PROPER USE (game id pru, build id puq). Rail, strut frame and rail edges -> VP (3635, 142); muzzle ring (100 mm) ellipse -> f 2100; verticals -> lateral .17
CAM = Cam('../refs/myth/puq_ref.jpg', (3635, 142), 2100, .17, (682.5, 384), (36, 330), 1.5, 0, 0, 0)
if __name__ == '__main__': CAM.save('refcam/puq_cam.json', 1365, 768)
