import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# VICTORY OF VICTORIES (game id vov, build id voq). Flat turnaround sheet, left profile, x3; far camera reads as orthographic
CAM = Cam('../refs/myth/voq_ref.jpg', (1e9, 600), 20000, 0., (1074, 600), (25, 367), 1 / .19, 0)
if __name__ == '__main__': CAM.save('refcam/voq_cam.json', 2148, 1200)
