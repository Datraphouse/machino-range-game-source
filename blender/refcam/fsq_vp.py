import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# FLYING SKIES (game id fsk, build id fsq). Fitted to 17 points between the flat data sheet (1.4 mm/px, bore py 222.5, muzzle px 55) and the 3/4 photo (fsfit.py)
CAM = Cam('../refs/myth/fsq_ref.jpg', (3538.8, 158.7), 1359.8, .51, (97.98, 720.21), (91.131, 299.096), 1.4575, 0)
if __name__ == '__main__': CAM.save('refcam/fsq_cam.json', 1365, 768)
