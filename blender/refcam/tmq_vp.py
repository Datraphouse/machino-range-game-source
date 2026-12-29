import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# TIMES UP (game id tmu, build id tmq). Joint solve of the photo and the spec-sheet side view (qa_keep/kits/tmfit2.py), ~1.2 px over 37 points
CAM = Cam('../refs/myth/tmq_ref.jpg', (5033.66, 16.08), 2238.32, 0.40672, (597.5, 448), (71.887, 141.596), 3.19415, 0.)
if __name__ == '__main__': CAM.save('refcam/tmq_cam.json', 1195, 896)
