# python -I sheet_ours.py <id>  -> renders/<id>/all_angles.jpg (every view that exists, 3 columns, labelled)
import sys, os
from PIL import Image, ImageDraw
g = sys.argv[1]; D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'renders', g)
order = ['hero', 'q_front_hi', 'q_rear_hi', 'q_front_low', 'q_rear_right', 'side', 'front', 'rear', 'top', 'under']
ims = [(v, Image.open(os.path.join(D, v + '.png')).convert('RGB')) for v in order if os.path.exists(os.path.join(D, v + '.png'))]
W, H = 600, 400
S = Image.new('RGB', (3 * W, ((len(ims) + 2) // 3) * H), (25, 25, 25))
for i, (v, im) in enumerate(ims):
    im.thumbnail((W, H)); x = (i % 3) * W + (W - im.size[0]) // 2; y = (i // 3) * H + (H - im.size[1]) // 2
    S.paste(im, (x, y)); ImageDraw.Draw(S).text(((i % 3) * W + 8, (i // 3) * H + 6), v, fill=(255, 255, 120))
S.save(os.path.join(D, 'all_angles.jpg'), quality=88); print('ok', len(ims))
