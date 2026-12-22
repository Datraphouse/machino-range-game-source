import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# Time Imperfect (game id tim) = Uncommon Grade/Time Imperfect.jpg (1365x768)
CAM = Cam('../refs/myth/tmi_ref.jpg', (5470.0, 0.0), 2600, .235, (683, 384), (58.5, 260), 2.7, 0)
if __name__ == '__main__': CAM.save('refcam/tmi_cam.json', 1365, 768)
