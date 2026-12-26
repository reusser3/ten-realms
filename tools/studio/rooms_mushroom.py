"""The insides of the Mushroom forest buildings"""
from rooms import *
from build_mushroom import N as N0,shroom,glows,vine,snail
from ships_volcano import gear as GEAR
N={**N0,'Shell2':'#f7d071','Wall':'#efdfc0','Floor':'#a8794e','Floor2':'#9a6c44','Gap':'#5a3a28','Water':'#3fa8b8'}
wv=lambda a:.030*S(a*5+.6)+.020*S(a*9)
def base(b,l,cap='Cap',xs=(-.75,.75)):
    top=room(b,.80,6,wv,edge=cap);[b.ball(q+V(0,.040,.02 if q[2]<-1 else 0)+(V(0,0,.032) if q[2]<-1 else V(-np.sign(q[0])*.032,0,0)),(.046,.030,.046),'Spots',V(0,.75,1) if q[2]<-1 else V(-np.sign(q[0]),.75,0),m=14) for q in top[5::14]]
    beams(b,.74,'Bark');[bigpane(b,x,.46,.115) for x in xs];[lamp(b,(s*1.36,.52,z),1.0,.06) for s in(-1,1) for z in(-.62,.10)]
    for s in(-1,1):vine(b,[(s*1.42,.74,-1.04),(s*1.40,.50,-1.05),(s*1.44,.28,-1.03)],7)
    for x,z,c in((-1.38,.95,'Teal'),(1.38,.95,'Violet')):shroom(b,x,z,.075,.09,'Cap3' if x<0 else 'Cap4');glows(b,[(x*.93,z+.08,.9,c)])
def stool(b,x,z,cap='Cap',s=1):turn(b,'Stem',(x,0,z),[(0,.040*s),(.04*s,.030*s),(.075*s,.032*s)],.0062);mcap(b,(x,.078*s,z),.072*s,.040*s,cap,'Spots','Gills',5,3,.17)
def hall(l):
    b=Bag();base(b,l,'Cap');rug(b,0,.22,.42+.09*l,.30+.05*l)
    for i in range(l):turn(b,'Trim' if i%2 else 'Wood',(0,.036*i,-.80),[(0,.44-.07*i),(.036,.43-.07*i)],.0082)
    y=.036*l;turn(b,'Stem',(0,y,-.80),[(0,.135),(.05,.115),(.13,.125)],.0074);turn(b,'Cloth',(0,y+.125,-.80),[(0,.122),(.022,.128),(.040,.100)],.0066)   # a throne in a big mushroom
    b.add(lambda p:np.maximum(np.maximum(abs(np.hypot(p[...,0],p[...,2]+.80)-.135)-.020,np.maximum(p[...,1]-y-.36-.05*C(p[...,0]*9),y-p[...,1])),(p[...,2]+.80)-.030-(y+.24>p[...,1])*.055),(-.18,y-.01,-.98),(.18,y+.44,-.66),'Stem',.0076,None,.28);mcap(b,(0,y+.385,-.84),.225,.150,'Cap2','Spots','Gills',8,4,.16,(0,1,.22));b.ball((0,y+.560,-.80),(.030,)*3,'Gold',m=14)
    for s in(-1,1):banner2(b,(s*.52,.70,-1.095),.17,.36,'Cloth',lambda u,v:np.minimum(np.hypot(u,v*1.3-.016)-.042,np.maximum(abs(u)-.014,abs(v+.026)-.030)))
    # the closet: a hollow mushroom with clothes
    x,z=-1.17,-1.00;b.add(lambda p:np.maximum(np.maximum(abs(np.sqrt(((p[...,0]-x)/1.25)**2+(p[...,2]-z)**2)-.165)-.018,np.maximum(p[...,1]-.46,-p[...,1])),(p[...,2]-z)-.085),(x-.26,-.01,z-.20),(x+.26,.48,z+.12),'Stem',.0078,None,.28);mcap(b,(x,.47,z+.02),.300,.175,'Cap3','Spots','Gills',10,6,.15,(0,1,.12));rod(b,'Gold',[V(x-.17,.40,z+.01),V(x+.17,.40,z+.01)],.008,.0054)
    for i,sl in enumerate(('Cloth','White','Red','Leaf','Gold')):c=V(x-.13+.065*i,.385,z+.01);b.add(lambda p:sm(.012,cone(p,c,c-V(0,.045,0),.012,.032),cone(p,c-V(0,.045,0),c-V(0,.20+.02*(i%2),0),.030,.040)),c-V(.05,.28,.05),c+V(.05,.02,.05),sl,.0060,None,.3)
    [b.ball((x-.12+.08*i,.022,z+.045),(.022,.020,.036),'Bark',m=10) for i in range(4)]
    tabl(b,-.875,.15,.115,.27);[stool(b,-.68,zz,('Cap','Cap4')[i],.95) for i,zz in enumerate((.0,.30))];turn(b,'Stone',(-.875,.150,.05),[(0,.030),(.03,.050),(.034,.050)],.0060);[b.ball((-.875+.024*C(a),.195,.05+.024*S(a)),(.022,)*3,('Red','Fruit','Leaf')[i],m=9) for i,a in enumerate((0,2.1,4.2))];turn(b,'Gold',(-.86,.150,.28),[(0,.018),(.008,.007),(.03,.007),(.036,.020),(.07,.024)],.0052)
    lampstand(b,-.42,-.98 if l<3 else -1.0);lampstand(b,.42,-.98 if l<3 else -1.0);keg(b,(1.28,.062,-.98),.055,.062);crate2(b,(1.08,.0,-1.0),.060,('Red','Fruit','Leaf'),.2)
    if l>1:tabl(b,.875,.15,.115,.27);[stool(b,.68,zz,('Cap2','Cap3')[i],.95) for i,zz in enumerate((.0,.30))];turn(b,'Wood',(.875,.150,.18),[(0,.055),(.008,.060)],.0056);b.add(lambda p:cut(np.hypot(np.hypot(p[...,0]-.875,p[...,2]-.18),(p[...,1]-.158)*1.25)-.050,.158-p[...,1],.003),(.81,.15,.12),(.94,.21,.24),'Fruit',.0060,None,.3);bigpane(b,0,.64,.085)
    if l>2:
        chest2(b,.72,-.96,1.15)
        for s in(-1,1):turn(b,'Stem',(s*.475,0,-.375),[(0,.070),(.04,.055),(.40,.042),(.46,.052)],.0070);mcap(b,(s*.475,.465,-.375),.125,.085,'Cap' if s>0 else 'Cap4','Spots','Gills',7,4+s,.17);[b.ball((s*.475+C(a)*.092,.425,-.375+S(a)*.092),(.016,.019,.016),'Glow',m=8) for a in np.arange(5)*1.257]
        gem(b,'Teal',(1.36,-.01,-.50),(1.33,.22,-.47),.045);gem(b,'Violet',(1.40,-.01,-.40),(1.33,.14,-.36),.034)
    return b
def work(l):
    b=Bag();base(b,l,'Cap3',(-.38+.0,) if 0 else (.05,));rug(b,0,.25,.42,.30,2.2,('Cloth','Cloth2','Cloth'))
    x,z=-.95,-.90;b.add(lambda p:np.maximum(boxy(p,(x,.16,z),(.215,.175,.160),6)+.005*S(p[...,0]*46+2)*S(p[...,1]*60)*S(p[...,2]*46),-boxy(p,(x,.150,z+.10),(.130,.100,.14),4)),(x-.24,-.02,z-.18),(x+.24,.36,z+.18),'Stone',.0088,None,.28);b.ball((x,.075,z+.04),(.115,.050,.080),'Fire',m=16);[fire(b,('Fire','Core','Fire')[i],(x+(i-1)*.055,.075,z+.07),(x+(i-1)*.065,.235-.04*abs(i-1),z+.08),.036,(.01,0,0)) for i in range(3)];turn(b,'Stone2',(x,.33,z-.02),[(0,.115),(.10,.080),(.44,.070),(.442,.092),(.49,.092)],.0080,.004);puffs(b,'Steam',[(x,.90,z,.055),(x-.05,.99,z,.070),(x-.12,1.09,z+.01,.080)],.03,.0100)
    turn(b,'Bark',(-.375,0,-.375),[(0,.085),(.03,.075),(.110,.070)],.0066,.003);turn(b,'Cut',(-.375,.108,-.375),[(0,.066),(.007,.064)],.0060);anvil2(b,(-.39,.114,-.375),1.05);hammer2(b,(-.26,.02,-.30),(-.325,.24,-.345),1.15)
    tabl(b,.60,-.875,.33,.12,.150);[(hammer2(b,(.36+.0*i,.175,-.86),(.46,.178,-.84),.9) if i==0 else block(b,(.40+.10*i,.175,-.87+.04*(i%2)),(.030,.012,.022),('Gold','Iron','Teal','Gold')[i%4],6)) for i in range(2+l*2 if l<3 else 6)]
    block(b,(.60,.47,-1.105),(.31,.135,.014),'Wood',10)
    for i in range(5):q=.36+.12*i;(rod(b,'Bark',[V(q,.57,-1.08),V(q,.42,-1.08)],.009,.0054),b.ball((q,.41,-1.075),(.028,.018,.012),'Iron',m=10)) if i%2 else (fin(b,'Iron',(q,.56,-1.08),(q,.37,-1.08),.026,.006,(0,0,1),.4),rod(b,'Bark',[V(q,.575,-1.08),V(q,.53,-1.08)],.011,.0054))
    logs(b,(1.25,0,-.55),3,.13,.040,(.25,0,1));keg(b,(-1.32,.062,-.45),.055,.062);crate2(b,(-1.28,0,-.25),.062,('Iron','Gold'),.2)
    if l>1:shelf2(b,1.16,-1.07,.17,3,('Iron','Gold','Teal','Red'),h=.56);GEAR(b,(-.16,.40,-1.095),.125,1,'Gold',11,.014);GEAR(b,(.055,.30 if l<9 else .3,-1.093),.080,1,'Iron',9,.014)
    if l>2:
        GEAR(b,(-.44,.545,-1.095),.090,1,'Trim',9,.014);chest2(b,-1.22,.62,1.05);gem(b,'Teal',(1.32,-.01,.42),(1.30,.26,.40),.050);gem(b,'Teal',(1.39,-.01,.52),(1.44,.17,.55),.036);gem(b,'Violet',(1.25,-.01,.53),(1.19,.14,.56),.032)
        A=V(.28,0,.0);A=V(1.33,0,.05);rod(b,'Wood',[A,A+V(0,.62,0)],[.030,.022],.0068);rod(b,'Wood',[A+V(.03,.59,0),A+V(-.40,.64,.02)],.019,.0062);rod(b,'Wood',[A+V(0,.38,0),A+V(-.20,.61,.01)],.014,.0058);rod(b,'Rope',[A+V(-.36,.63,.02),A+V(-.36,.42,.02)],.007,.0050);block(b,A+V(-.36,.375,.02),(.055,.042,.045),'Iron',5)
    return b
def market(l):
    b=Bag();base(b,l,'Cap2',(-.55,.55));rug(b,0,.30,.50,.32);counter(b);[stand2(b,x,z) for x,z in STANDS]
    shelf2(b,-.86,-1.07,.20,3,None,h=.50,seed=3);keg(b,(-1.32,.075,-.72),.065,.075);crate2(b,(-1.10,0,-.80),.060,('Fruit','Red'),.3)
    for i in range(7):q=(i/6-.5)*2.1;b.ball((q,.735-.075*(1-(q/1.05)**2)*0-.05*(i%2),-1.06),(.024,.028,.024),('Glow','Teal','Violet')[i%3],m=10)
    rod(b,'Rope',[V((i/6-.5)*2.1,.765-.05*(i%2),-1.065) for i in range(7)],.0055,.0050)
    if l>1:shelf2(b,.86,-1.07,.20,3,None,h=.50,seed=5);keg(b,(1.33,.075,-.70),.065,.075);crate2(b,(1.12,0,-.80),.060,('Leaf','Gold'),-.2);b.ball((0,.52,-1.09),(.115,.115,.018),'Gold',(0,0,1),m=26);b.ball((0,.52,-1.073),(.075,.075,.012),'Brass',(0,0,1),m=20)
    if l>2:
        chest2(b,0,-.94,1.05);[stool(b,s*.36,.86,('Cap','Cap4')[s>0],.8) for s in(-1,1)];tabl(b,0,.86 if 0 else .30,.13,.13,.120);turn(b,'Gold',(0,.134,.30),[(0,.020),(.01,.008),(.045,.008)],.0052);[b.ball((C(a)*.045,.185,.30+S(a)*.045),(.020,)*3,('Teal','Violet','Glow')[i%3],m=9) for i,a in enumerate(np.arange(6)*1.047)]
        for s in(-1,1):turn(b,'Stem',(s*1.33,0,.15),[(0,.055),(.03,.045),(.36,.034),(.42,.042)],.0068);mcap(b,(s*1.33,.425,.15),.105,.070,'Cap','Spots','Gills',6,4+s,.17)
    return b
def yard(l):
    b=Bag();base(b,l,'Cap',(-.05,));plate(b,'Sand',0,.05,.90,.62,2.6)
    ring=[V(np.sign(C(a))*abs(C(a))**.75*.92,.0,.05+np.sign(S(a))*abs(S(a))**.75*.63) for a in np.linspace(np.pi/2+.42,np.pi/2+2*np.pi-.42,29)]
    for q in ring[::4]:post(b,q,.15,.016,'Stem','Cap')
    rod(b,'Rope',[q+V(0,.105,0) for q in ring],.0085,.0056)
    X=-.80
    for q in(-1,1):post(b,(X+q*.20,0,-1.04),.34,.016)
    for y in(.12,.30):rod(b,'Wood',[V(X-.22,y,-1.04),V(X+.22,y,-1.04)],.013,.0058)
    for i in range(3+l):o=V(X-.16+.32*i/(2+l),0,-1.0);sword(b,o+V(0,.03,.01),o+V(0,.34,-.02),1.3) if i%2 else (rod(b,'Wood',[o,o+V(0,.44,-.03)],.009,.0052),fin(b,'Iron',o+V(0,.43,-.03),o+V(0,.53,-.035),.024,.008,(0,0,1),.6,g=.0054))
    dummy(b,(-.55,.0,-.25),1.25,.3);target(b,(.80,.21,-.95),.150,(0,0,1))
    for i,(sx,sy) in enumerate(((1.36,-.35),(1.36,.05))):b.ball((sx+.05,.42,sy),(.020,.105,.105),('Red','Cloth')[i],(-1,0,0),m=22);b.ball((sx+.028,.42,sy),(.020,.036,.036),'Gold',(-1,0,0),m=14)
    if l>1:dummy(b,(0,0,-.40),1.25,-.2);target(b,(.40,.21,-.95),.150,(0,0,1));banner2(b,(-.05,.72,-1.095),.20,.0+.30,'Red',lambda u,v:np.maximum(np.minimum(abs(u-v)-.012,abs(u+v)-.012),np.hypot(u,v)-.075)) if 0 else None
    if l>2:
        dummy(b,(.55,0,-.25),1.25,.1);turn(b,'Cap',(-1.20,0,.45),[(0,.100),(.07,.112),(.14,.112),(.20,.100)],.0076);b.ball((-1.20,.202,.45),(.095,.095,.010),'White',(0,1,0),m=22);[rod(b,'Gold',[V(-1.20+C(a)*.113,.02,.45+S(a)*.113),V(-1.20+C(a+.4)*.113,.185,.45+S(a+.4)*.113)],.006,.0050) for a in np.arange(8)*.785]
        turn(b,'Stone',(1.20,0,.45),[(0,.110),(.06,.095),(.14,.090),(.16,.105)],.0074,.003);turn(b,'Gold',(1.20,.16,.45),[(0,.045),(.012,.016),(.04,.016),(.055,.050),(.13,.062),(.14,.062)],.0056);[rod(b,'Gold',[V(1.20+s*.055,.275,.45),V(1.20+s*.100,.255,.45),V(1.20+s*.060,.215,.45)],.008,.0050) for s in(-1,1)]
    return b
def mon(l):
    b=Bag();base(b,l,'Cap4');rug(b,0,.50,.36,.24);y=0
    for i in range(l):turn(b,('Stone','Stone2')[i%2],(0,y,-.375),[(0,.500-.09*i),(.050,.490-.09*i)],.0086,.003);y+=.050;rod(b,'Gold' if i%2 else 'Moss',[V(C(a)*(.492-.09*i),y-.004,-.375+S(a)*(.492-.09*i)) for a in np.linspace(0,2*np.pi,37)],.009,.0062)
    if l==1:turn(b,'Stem',(0,y,-.375),[(-.01,.080),(.05,.066),(.20,.048),(.30,.058)],.0074);mcap(b,(0,y+.31,-.375),.205,.150,'Teal','White','Gills',8,4,.15);[shroom(b,x,-.375+z,.080,.08,c,y) for x,z,c in((.17,.10,'Violet'),(-.16,.13,'Teal'))]
    else:snail(b,(0,y,-.40),1.25 if l==2 else 1.4)
    for x in(-.95,.95):
        for z in((-.65,.10) if l>1 else (-.65,)):turn(b,'Stem',(x,0,z),[(0,.095),(.03,.080),(.20,.066),(.24,.085)],.0072,.003);gem(b,('Teal','Violet')[(x>0)^(z>0)],(x,.235,z),(x+.01,.43,z),.050)
    for s in(-1,1):banner2(b,(s*.38,.70,-1.095),.17,.34,'Cloth',lambda u,v:np.minimum(np.hypot(u,v*1.3-.016)-.042,np.maximum(abs(u)-.014,abs(v+.026)-.030)))
    candles(b,[(C(a)*.58,-.375+S(a)*.58,.05+.035*(i%2)) for i,a in enumerate(np.arange(8)*.785+.39)] if l>2 else [(-.44,.08,.06),(.44,.08,.08)]);return b
me=lambda x,z,t,f='starter':('mushroom',f,'Quiff','Happy','#f0b58c','#5a2f1a',x,0,z,t,.30)
ROOMS=[('hall','Elder Mushroom',hall,N,[me(.05,.45,.4,'wizard')]),('work','Workshop',work,N,[me(-.10,.10,-.5)]),('market','Market',market,N,sellers('mushroom',('redcap','knight','wizard','snail'))+[me(.0,.62,3.4)]),('yard','Training yard',yard,N,[me(.05,.25,-.9,'knight')]),('mon','Monument',mon,N,[me(.30,.48,2.6,'redcap')])]
if __name__=='__main__':publish_rooms(ROOMS,'mushroom')
