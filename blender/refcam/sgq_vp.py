import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# SPECIAL GIFT (game id sgf, build id sgq). Flat turnaround sheet, left profile, x3; far camera reads as orthographic
CAM = Cam('../refs/myth/sgq_ref.jpg', (1e9, 573), 20000, 0., (1080, 573), (12, 490), 1 / .22, 0)
if __name__ == '__main__': CAM.save('refcam/sgq_cam.json', 2160, 1146)
