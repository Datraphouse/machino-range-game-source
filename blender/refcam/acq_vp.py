import sys, json; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# ALL-AMERICAN COMPENSATOR (game id aac, build id acq). Flat turnaround sheet, right profile: a far camera reads as orthographic; traces stay in sheet px, 1.3 mm per px; compare image is the cropped side view x2
CAM = Cam('../refs/myth/acq_ref.jpg', (1e9, 107.5), 60000, 0., (1186, 107.5), (804, 107.5), 1 / 1.3, 0)
if __name__ == '__main__':
    from PIL import Image, ImageDraw
    I = Image.open('../refs/myth/acq_sheet.jpg').convert('RGB').crop((794, 45, 1580, 253)); m = I.copy()
    for q in ((1, 1), (784, 1), (1, 206), (784, 206), (540, 130), (420, 150), (532, 126)): ImageDraw.floodfill(m, q, (255, 0, 255), thresh=26)
    k = m.load(); M_ = Image.new('L', m.size, 255); w = M_.load()
    for y in range(m.height):
        for x in range(m.width):
            if k[x, y] == (255, 0, 255): w[x, y] = 0
    I.resize((1572, 416), 3).save('../refs/myth/acq_ref.jpg', quality=95); M_.resize((1572, 416), 3).save('refcam/acq_mask.png')
    CAM.save('refcam/acq_cam.json', 1376, 768); K = json.load(open('refcam/acq_cam.json')); K.update(f=K['f'] * 2, cx=(1186 - 794) * 2, cy=(107.5 - 45) * 2, W=1572, H=416); json.dump(K, open('refcam/acq_cam.json', 'w'))
