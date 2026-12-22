import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# Woodcocka (game id wdc) = Uncommon Grade/Woodcocka.jpg (1365x768). VP from 21 fitted edges, level camera (lat follows from the VP and f)
CAM = Cam('../refs/myth/wdk_ref.jpg', (6397.0, 67.0), 2200, .367, (683, 384), (21, 401.4), 1.7, 0)
if __name__ == '__main__': CAM.save('refcam/wdk_cam.json', 1365, 768)
