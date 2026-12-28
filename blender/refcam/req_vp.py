import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# READ EM N WEEP (game id rew, build id req). Vanishing point from the long edges, focal checked on the chamber ellipses
CAM = Cam('../refs/myth/req_ref.jpg', (4700, 0), 2200, .268, (682.5, 384), (55.5, 237), 3.85, 0)
if __name__ == '__main__': CAM.save('refcam/req_cam.json', 1365, 768)
