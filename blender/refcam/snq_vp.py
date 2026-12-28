import sys; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# SN1PR-EXE (game id snp, build id snq). Flat turnaround sheet, mirrored so the muzzle is on the left, x2; far camera reads as orthographic, 2 px per mm
CAM = Cam('../refs/myth/snq_ref.jpg', (1e9, 245), 20000, 0., (1315, 245), (27, 236), 2.0, 0)
if __name__ == '__main__': CAM.save('refcam/snq_cam.json', 2630, 490)
