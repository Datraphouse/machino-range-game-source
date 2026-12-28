import sys, json; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# TOTALLY TUBULAR ROCKET (game id ttr, build id ttq). Flat sheet, orthographic; traces stay in sheet px, 1.05 mm per px; the compare image is the side view x2
CAM = Cam('../refs/myth/ttq_ref.jpg', (1e9, 193), 60000, 0., (683, 193), (297, 193), 1 / 1.05, 0)
if __name__ == '__main__':
    from PIL import Image, ImageDraw
    I = Image.open('../refs/myth/ttq_sheet.jpg').convert('RGB').crop((285, 60, 1370, 405)); m = I.copy()
    for q in ((1, 1), (1080, 1), (1, 340), (1080, 340), (445, 250), (535, 91), (998, 240)): ImageDraw.floodfill(m, q, (255, 0, 255), thresh=20)
    k = m.load(); M_ = Image.new('L', m.size, 255); w = M_.load()
    for y in range(m.height):
        for x in range(m.width):
            if k[x, y] == (255, 0, 255): w[x, y] = 0
    I.resize((2170, 690), 3).save('../refs/myth/ttq_ref.jpg', quality=95); M_.resize((2170, 690), 3).save('refcam/ttq_mask.png')
    CAM.save('refcam/ttq_cam.json', 1387, 768); K = json.load(open('refcam/ttq_cam.json')); K.update(f=K['f'] * 2, cx=(683 - 285) * 2, cy=(193 - 60) * 2, W=2170, H=690); json.dump(K, open('refcam/ttq_cam.json', 'w'))
