from ms2 import *
print('axes',CAM.X,CAM.Y,CAM.Z); print('len',CAM.at_y(1290,290,40),'grip',CAM.at_y(930,520,15),'trig',CAM.at_y(860,440,5),'fgrip',CAM.at_y(570,600,15),'bot',CAM.at_y(570,686,10))
O=[(158,252),(187,315),(188,393),(162,450),(125,442),(98.5,382),(95.6,307),(119,251)]
for x in (0,): print('front oct',[tuple(np.round(on_x(u,v,x)[1:],1)) for u,v in O])
print('inner',[tuple(np.round(on_x(u,v,0)[1:],1)) for u,v in [(155,263),(181,318),(183,390),(159,438.5),(126,431),(103,380),(100.5,308),(120,262)]])
pair('fT',(158,252),(119,251)); pair('fM',(187,315),(95.6,307)); pair('fL',(188,393),(98.5,382)); pair('fB',(162,450),(125,442))
pair('holoT',(742,73),(663,79)); pair('holoM',(751,117),(655.5,121)); pair('tailT',(1258,213),(1150,213)) if 0 else None
pair('fgn',(400,470),(372,463)); pair('fgb',(398,540),(367,535)); pair('ears',(742,160),(651,159)); 
