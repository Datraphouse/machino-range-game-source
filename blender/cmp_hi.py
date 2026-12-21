# Ref-vs-render crop pair from side_hi.png. python cmp_hi.py <ref> <side_hi.png> <out> PX0 PY0 MMPX lox loz hix hiz U0 V0 U1 V1
import sys
from PIL import Image
ref, sh, out = sys.argv[1:4]; PX0, PY0, MM, lox, loz, hix, hiz, U0, V0, U1, V1 = map(float, sys.argv[4:15])
R = Image.open(ref).convert('RGB'); S = Image.open(sh).convert('RGB'); W, H = S.size
def px(U, V):
    X = (PX0 - U) * MM / 1000; Z = (PY0 - V) * MM / 1000
    return (hix - X) / (hix - lox) * W, (hiz - Z) / (hiz - loz) * (H - 2)
rr = R.crop((int(U0), int(V0), int(U1), int(V1))); a = px(U0, V0); b = px(U1, V1)
g = S.crop((int(a[0]), int(a[1]), int(b[0]), int(b[1]))).resize(rr.size)
s = Image.new('RGB', (rr.width, rr.height * 2 + 6), 'white'); s.paste(rr, (0, 0)); s.paste(g, (0, rr.height + 6))
k = 1100 / s.width if s.width > 1100 else 1.6; s = s.resize((int(s.width * k), int(s.height * k))); s.save(out, quality=90)
