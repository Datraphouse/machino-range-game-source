python clothtex.py || exit 1
(bash sheet.sh hd htalc x pose=1 A/q:0,0,1.30,-32,6,1.3 A/a:0.34,0,1.28,38,4,0.62 | grep -i error) & (bash sheet.sh lg tlc x pose=1 A/f:0,0,.6,0,0,1.25 A/s:0,0,.6,90,0,1.25 A/b:0,0,.6,150,5,1.25 | grep -i error) & wait
python -c "
from PIL import Image
a=[Image.open('out/%s.png'%k).convert('RGB') for k in ('hd_q','hd_a','lg_f','lg_s','lg_b')]; im=Image.new('RGB',(4000,1000))
for x,i in enumerate(a): im.paste(i,(x*800,0))
im.resize((2000,500)).save('out/x.jpg'); q=Image.new('RGB',(2400,2000)); [q.paste(a[k],((k%3)*800,(k//3)*1000)) for k in range(5)]; q.resize((1800,1500)).save('out/rc2.jpg',quality=90)"
