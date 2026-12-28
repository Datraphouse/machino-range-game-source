import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# CANT STOP WINNING (game id csw, build id cwq). Solved from the technical sheet's side view + the bore ellipse + the long edges
CAM = Cam('../refs/myth/cwq_ref.jpg', (4548.1, 7.9), 2140.2, .2663, (682.5, 384), (89.43, 376.5), 4.7167, 0)
if __name__ == '__main__': CAM.save('refcam/cwq_cam.json', 1365, 768)
