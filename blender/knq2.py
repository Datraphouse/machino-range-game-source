from knq import *
def curve(n,near,far,tol=2.5):
    print(n,end=' ')
    near=[(near[i][0]+(near[i+1][0]-near[i][0])*t/20,near[i][1]+(near[i+1][1]-near[i][1])*t/20) for i in range(len(near)-1) for t in range(21)]
    for fpt in far:
        b=None
        for y in np.arange(1,140,.5):
            a=np.array(CAM.at_y(*fpt,-y)); 
            for p in near[::2]:
                d=np.hypot(*(np.array(CAM.at_y(*p,y))-a))
                if b is None or d<b[0]: b=(d,y,a)
        print('far(%d,%d) Y%.1f x%.0f z%.0f e%.1f'%(*fpt,b[1],*b[2],b[0]),end=' | ')
    print()
def circ(n,x,pts):   # ring radius/centre at station x from silhouette points
    best=min((sum(min(np.hypot(*(CAM.proj(x,r*np.cos(a),zc+r*np.sin(a))-np.array(p))) for a in np.linspace(0,6.283,90))**2 for p in pts),zc,r) for zc in np.arange(-14,15,2.) for r in np.arange(20,110,2.)); print('CIRC',n,x,best)
sym('mag',(600,444),(556,452)); sym('mag bot',(640,543),(585,527)); sym('foregrip',(357,446),(338,444)); sym('fg low',(380,540),(352,533)); sym('grip fr',(755,475),(730,469)); sym('grip toe',(768,572),(748,563)); sym('stock V',(918,433),(884,428)); sym('handle rear top',(812,77),(750,76)); sym('sight fr',(757,200),(733,200))
sym('box front',(1007,250),(960,187)); sym('thumb',(1140,222),(1096,172)); sym('cap',(1212,218),(1168,160)) 
curve('handle top',[(195,164),(300,154.5),(750,86)],[(131,163),(230,149),(280,147)]); curve('lower rail',[(200,266),(420,240)],[(280,229),(420,213)])
for y in (0,20,30,45): q('tube bits',y,(256,340),(262,390),(325,340),(445,330),(452,300),(600,290),(735,280))
circ('ring',0,[(256,350),(258,330),(270,380),(290,412)]); circ('neck',-560,[(925,206),(940,298)]); circ('neck2',-520,[(905,204),(905,303)])
for x in (-600,-700,-800,-900,-980): print(x,np.round(CAM.proj(x,0,0),0),np.round(CAM.proj(x,0,60),0),np.round(CAM.proj(x,60,0),0),np.round(CAM.proj(x,-60,0),0))
for y in (-60,0,60): q('turb',y,(1147,127),(1238,130),(1268,140),(1286,190),(1280,220),(1260,268),(1225,299),(1130,285),(1132,150))
q('box',45,(1007,250),(1212,218),(1200,205)); q('box',0,(960,187),(1185,160)); q('stock',0,(780,410),(960,325),(1015,333),(1020,368),(890,510),(870,518),(815,535))
