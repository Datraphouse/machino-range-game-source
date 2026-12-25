import sys; sys.path[:0]=['.','refcam']
import numpy as np
from imq_vp import CAM
P=dict(cylTop=(450,152),stripBot=(475,226),webTop=(400,220),webBot=(480,300),recBot=(560,352),frameTop=(400,97),frameFront=(343,170),blockTop=(660,67),rod1=(700,97),rod2=(700,125),recTop=(820,148),recTopR=(960,143),hexC1=(816,200),hexC2=(872,195),hexC3=(930,190),glassBot=(830,295),recLow=(740,335),stkTop=(1165,140),stkTop2=(1230,133),tubeBot=(1040,305),stkBot=(1200,430),buttR=(1300,150),buttW=(1289,290),buttL=(1310,415),gripF=(845,480),gripB=(952,480),magT=(890,600),trig=(812,340),emit=(815,137),panT=(818,22),panB=(818,95),disc=(717,40),discB=(717,64),podF=(349,405),podC=(372,440),podB=(480,735),fgB=(740,585),holoTxt=(890,40))
for k,(u,v) in P.items(): print('%-10s'%k,(u,v),*['y%d (%.1f,%.1f)'%(y,*CAM.at_y(u,v,y)) for y in (-8,0,8,16,24)])
