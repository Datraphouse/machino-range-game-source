import sys, os; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# ONE OF THE BEST (game id otb, build id obq). Single photo: 11 sub-pixel edges -> VP (4588, 35); magazine cap ring + uprights -> f 1850; lateral slope .21
CAM = Cam('../refs/myth/obq_ref.jpg', (4588.3, 35.1), 1850, .21, (682, 384), (23, 353), 2.45, 0)
if __name__ == '__main__': CAM.save('refcam/obq_cam.json', 1365, 768)
