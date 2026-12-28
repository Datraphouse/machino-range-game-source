import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# SATANUS (game id stn, build id stq). Flat turnaround sheet, left profile, x3; far camera reads as orthographic
CAM = Cam('../refs/myth/stq_ref.jpg', (1e9, 565), 20000, 0., (1125, 565), (15, 220), 1 / .2, 0)
if __name__ == '__main__': CAM.save('refcam/stq_cam.json', 2250, 1130)
