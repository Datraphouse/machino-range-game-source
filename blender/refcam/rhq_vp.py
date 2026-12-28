import sys, json; sys.path.insert(0, _d if '_d' in globals() else '.')
from refcam_vp import Cam
# RADICAL SHOTTY (game id rsh, build id rhq). Flat sheet, orthographic; traces stay in sheet px, .78 mm per px; the compare image is the side view x2
CAM = Cam('../refs/myth/rhq_ref.jpg', (1e9, 142), 60000, 0., (515, 142), (11, 142), 1 / .78, 0)
if __name__ == '__main__':
    from PIL import Image, ImageDraw
    I = Image.open('../refs/myth/rhq_sheet.jpg').convert('RGB').crop((0, 70, 1030, 335)); m = I.copy()
    for q in ((1, 1), (1028, 1), (1, 263), (1028, 263), (700, 155), (690, 157)): ImageDraw.floodfill(m, q, (255, 0, 255), thresh=22)
    k = m.load(); M_ = Image.new('L', m.size, 255); w = M_.load()
    for y in range(m.height):
        for x in range(m.width):
            if k[x, y] == (255, 0, 255): w[x, y] = 0
    I.resize((2060, 530), 3).save('../refs/myth/rhq_ref.jpg', quality=95); M_.resize((2060, 530), 3).save('refcam/rhq_mask.png')
    CAM.save('refcam/rhq_cam.json', 1376, 768); K = json.load(open('refcam/rhq_cam.json')); K.update(f=K['f'] * 2, cx=515 * 2, cy=(142 - 70) * 2, W=2060, H=530); json.dump(K, open('refcam/rhq_cam.json', 'w'))
