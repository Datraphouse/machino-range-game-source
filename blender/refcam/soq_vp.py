import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# SHINING ONE (game id sho, build id soq). Vanishing point from the long edges, focal from the mag well / shroud widths
CAM = Cam('../refs/myth/soq_ref.jpg', (4900, 10), 2018, .358, (682.5, 384), (17, 356), 2.15, 0)
if __name__ == '__main__': CAM.save('refcam/soq_cam.json', 1365, 768)
