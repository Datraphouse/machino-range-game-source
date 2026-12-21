python -c "
from PIL import Image
a=Image.open('C:/Users/USER/Downloads/Armor Wars Royale/Mythic Grade/Malware 34.jpg').convert('RGB'); b=Image.open('renders/mlw/hero.png').convert('RGB')
b=b.resize((int(b.width*a.height/b.height),a.height)); s=Image.new('RGB',(a.width,a.height+b.height),'white'); s.paste(a,(0,0)); s.paste(b,(0,a.height)); s.resize((s.width*2//3,s.height*2//3)).save('renders/mlw/hero_cmp.jpg',quality=88)"
