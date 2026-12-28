import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# RATGUN (game id rat, build id raq). Vanishing point from the long edges, focal from the collar ellipse
CAM = Cam('../refs/myth/raq_ref.jpg', (2950, 118), 1380, .24, (682.5, 384), (338, 270), 2.9, 0)
if __name__ == '__main__': CAM.save('refcam/raq_cam.json', 1365, 768)
