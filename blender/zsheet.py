import sys
from PIL import Image
g=sys.argv[1]; d='../renders/%s/'%g; fs=['zfront','zmid','zrear','zscope','zdrum','side']; S=Image.new('RGB',(1920,1620))
for k,f in enumerate(fs): S.paste(Image.open(d+f+'.png').convert('RGB').resize((960,540)),((k%2)*960,(k//2)*540))
S.save(d+'z.jpg',quality=88)
