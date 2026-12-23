import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# Wicked Buster (game id wkb) = Uncommon Grade/Wicked Buster.jpg. VP from 20 fitted edges; f 1870 from the rims of its three barrel mouths (five circles, sharp minimum); level camera
CAM = Cam('../refs/myth/wbx_ref.jpg', (3287.1, 183.7), 1870, .2135, (569, 464), (25.3, 349.2), 3.75, 0)
if __name__ == '__main__': CAM.save('refcam/wbx_cam.json', 1138, 928)
