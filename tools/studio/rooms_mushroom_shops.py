"""The insides of the six new shops of the Mushroom forest, at three levels. The outline of a room stays the same; every level adds things to do and to look at.
The counter stands at the back with the shopkeeper behind it, and the middle of the floor stays open."""
from rooms_kit import *
import rooms_kit as RK, sys
from shop_goods import *
import rooms_mushroom as RM
from build_mushroom_shops import N as N1,shroom,glows,vine,minis,anchor,lifebuoy,coil,SEEDS,glowcap,redcap,fairyring,mosspuff,moonbell,flw,cap,awn
N={**N1,'Wall':'#efdfc0','Floor':'#a8794e','Floor2':'#9a6c44','Gap':'#5a3a28','Tile':'#d6e6ea','Tile2':'#a9c9d6','Tile3':'#e6d3c2','Tile4':'#cfae98','Grass2':'#86b85a','Map':'#ecd9a8'}
CAP=dict(fish='CapF',butcher='CapM',bakery='CapB',port='CapP',garden='CapG',decor='CapD')
wv=RM.wv
SHAPE=dict(fish=dict(kind='round',R=1.44,wave=wv),butcher=dict(kind='bays',R=1.24,r=.42,ph=.90,wave=wv),bakery=dict(kind='round',R=1.40,wave=wv),port=dict(kind='rect',w=1.38,d=1.10,wave=lambda a:.6*wv(a)),garden=dict(kind='round',R=1.48,wave=wv),decor=dict(kind='bays',R=1.28,r=.40,ph=.95,wave=wv))
FLOOR=dict(fish=tiles2(.22,('Tile','Tile2')),butcher=tiles2(.24,('Tile3','Tile4')),bakery=boards(.15),port=boards(.13,('Wood','Dock')),garden=tiles2(.26,('Stone','Stone2')),decor=boards(.15))
def begin(b,k):
    sh=dict(SHAPE[k]);kind=sh.pop('kind');r=Room(kind,**sh)
    if kind=='bays':t=[i for i,a in enumerate(r.turns) if a>.3 and i>=len(r.half)-1];r.bend=r.S[t[1]-len(r.half)+1];r.bay=(r.S[t[0]-len(r.half)+1]+r.bend)/2
    standard(b,r,dict(floor=FLOOR[k],wall='Wall',edge=(CAP[k],.064),base='Trim',post=RM.post));P=r.line(-TH/2,r.H)
    for i in range(4,len(P)-3,9):x,z=P[i][0],P[i][2];n=V(-x,0,-z);n/=np.linalg.norm(n);b.ball(P[i]+V(0,.044,0)+n*.030,(.044,.028,.044),'Spots',n*.8+V(0,.75,0),m=12)
    REC.clear();REC.update(outline=[[round(float(p[0]),3),round(float(p[1]),3)] for p in r.floor],cut=r.cut);return r
def on(b,r,q,f,off=0):put(b,drawn(f),O0,r.at(q,off))   # f draws at the wall, which is at z 0 and looks to +z
def both2(b,r,q,f,off=0):[on(b,r,g*q,f,off) for g in(-1,1)]
def walllamp(b):lamp(b,(0,.52,.10),1.0,.06)
def plantcorner(b):shroom(b,0,0,.075,.09,'Cap3');glows(b,[(.10,.06,.9,'Teal'),(-.09,.07,.7,'Violet')])
def desk(b,x,z,w,d=.115,h=.17,cl=None,top='Trim'):   # a counter with a front of boards
    slab(b,'Wood',(x-w,0,z-d),(x+w,h,z+d));slab(b,top,(x-w-.035,h,z-d-.030),(x+w+.035,h+.025,z+d+.030));[slab(b,'Trim',(x-w+.02+2*w*i/7-.006,.02,z+d*.99),(x-w+.02+2*w*i/7+.006,h-.01,z+d+.006)) for i in range(8)]
    if cl:[egg(b,cl if i%2 else 'Cloth2',(x-w*.93+w*1.86*i/10,h-.002,z+d+.032),(w*.098,0,0),(0,.034,0),(0,0,.006),10,6) for i in range(11)]
def till(b,c,r=0):q=Bag();block(q,(0,.035,0),(.050,.035,.042),'Brass',6);panel(q,'Wood',(-.040,.098,-.030),(-.040,.072,.030),(.080,0,0),.010);[egg(q,'White',(-.024+.024*i,.094-.007*j,-.010+.018*j),(.007,0,0),(0,.005,0),(0,0,.007),6,4) for i in range(3) for j in range(2)];cyl(q,'Gold',(0,.10,-.034),(0,.128,-.034),.024,10);move(b,q,c,r)
def stool(b,x,z,c='Cap',s=.95):RM.stool(b,x,z,c,s)
def eat(b,x,z,food,caps=('Cap','Cap4')):   # a round table with two stools and something to eat
    lathe(b,('Stem',),(x,0,z),[(0,.075),(.02,.055),(.12,.035),(.14,.05)],14);cyl(b,'Wood',(x,.135,z),(x,.155,z),.150,24);ring(b,'Trim',(x,.146,z),.150,.010);[(cyl(b,'White',(x+q,.155,z+w),(x+q,.161,z+w),.052,16),food(b,(x+q,.163,z+w))) for q,w in((-.065,.02),(.070,-.02))];stool(b,x-.235,z+.05,caps[0]);stool(b,x+.235,z-.03,caps[1])
def shelfw(b,n,goods,w=.21,h=.52,gap=4,s=1):   # an open shelf; goods(b, c, i) puts one thing at c
    [block(b,(g*w,h/2,.058),(.012,h/2,.052),'Wood',9) for g in(-1,1)];slab(b,'Bark',(-w,.02,.004),(w,h,.012));k=0
    for i in range(n):
        y=.045+i*h/n;block(b,(0,y,.058),(w,.010,.055),'Trim',9)
        for j in range(gap):goods(b,(-w*.74+w*1.48*j/(gap-1),y+.011,.066),k);k+=1
def orders(k):   # the board with the daily order hangs on the wall
    return lambda b:board(b,(0,.43,.022),.135,(0,0,1),k)
def bunting(b,r,q0,q1,cs,n=9,y=.70):   # little flags along the wall
    Q=[r.at(q0+(q1-q0)*i/n,.05) for i in range(n+1)];P=[V(p[0],min(y,r.hat(q0+(q1-q0)*i/n)-.05)-.035*S(PI*((i/n*2)%1)),p[1]) for i,p in enumerate(Q)];[cyl(b,'Rope',a,c,.005,5) for a,c in zip(P[:-1],P[1:])]
    for i,(a,c) in enumerate(zip(P[:-1],P[1:])):d=c-a;v=np.array([a+d*.12,a+d*.88,(a+c)/2-V(0,.085,0)]);n2=np.cross(v[1]-v[0],v[2]-v[0]);n2/=np.linalg.norm(n2);b.put(np.concatenate([v+n2*.002,v-n2*.002]),np.concatenate([np.tile(n2,(3,1)),np.tile(-n2,(3,1))]),np.array([[0,1,2],[3,5,4]]),cs[i%len(cs)])
def garland(b,r,q1=.9,cs=('Glow','Teal','Violet'),q0=0):
    for g in(-1,1):P=[r.at(g*q,.06) for q in(q0,(q0+q1)/2,q1)];Y=min(.735,r.hat(q1)-.06);[lights(b,(p[0],Y,p[1]),(q[0],Y,q[1]),cs,.05,3,1.25) for p,q in zip(P[:-1],P[1:])]
def hoodstove(b,fire2=True,l=1):   # a stove with a pan, and from level 2 a chimney hood
    b.add(lambda p:np.maximum(boxy(p,(0,.09,.16),(.24,.095,.14),8),-boxy(p,(0,.075,.30),(.085,.055,.10),4)),(-.26,-.02,.0),(.26,.20,.32),'Stone',.0088,None,.28);egg(b,'Fire',(0,.05,.24),(.075,0,0),(0,.030,0),(0,0,.05),12,7);[fire(b,('Fire','Core')[i%2],((i-1)*.035,.05,.255),((i-1)*.04,.115,.26),.018,(.01,0,0)) for i in range(3)];slab(b,'Iron',(-.235,.182,.03),(.235,.196,.295))
    if l>1:lathe(b,('Stone2',),(0,.44,.13),[(0,.215),(.03,.215),(.16,.085),(.44,.070),(.44,.0)],20);ring(b,'Brass',(0,.455,.13),.217,.012)
def pan(b,c,food,r=.075,h=(1,0,.3)):c=V(*c);lathe(b,('Dark',),c,[(0,r*.8),(.022,r),(.022,r*.9),(.008,r*.76),(.008,0)],18);d=V(*h)/np.linalg.norm(h);cyl(b,'Wood',c+d*r+V(0,.018,0),c+d*r*2.3+V(0,.03,0),.008,6);food(b,c+V(0,.02,0))
def potc(b,c,r=.07,soup='Fruit',s='Iron'):c=V(*c);lathe(b,(s,),c,[(0,r*.7),(r*.3,r),(r*1.1,r*.95),(r*1.15,r*1.08),(r*1.25,r*1.08),(r*1.25,r*.86)],18);cyl(b,soup,c+V(0,r*1.0,0),c+V(0,r*1.12,0),r*.88,16);[egg(b,'Steam',c+V(.02*S(i*2),r*1.6+.05*i,.0),(.020+.007*i,0,0),(0,.020+.007*i,0),(0,0,.020+.007*i),9,6) for i in range(3)];[ring(b,s,c+V(g*r*1.1,r*.8,0),r*.2,r*.06,(1,0,.001),8) for g in(-1,1)]
def boards2(b,c,w=.09,d=.06):c=V(*c);slab(b,'Cut',c-V(w,0,d),c+V(w,.012,d))
def knife(b,c,L=.10,r=0):c=V(*c);d=V(C(r),0,S(r));panel(b,'Iron',c,c+d*L,V(-S(r),0,C(r))*.022,.004);cyl(b,'Wood',c+V(-S(r),0,C(r))*.011,c-d*.05+V(-S(r),0,C(r))*.011,.008,6)
# ---------- fish market
def rfish(l):
    b=Bag();r=begin(b,'fish');rug(b,0,.42,.42,.26,c=('Cap4','Cloth2','Cap4'));[on(b,r,q,lambda b:bigpane(b,0,.46,.112,.022)) for q in(-2.08,2.08)];both2(b,r,2.55,walllamp);both2(b,r,r.L-.13,plantcorner,.13)
    desk(b,0,-.50,.80,.135,cl='CapF');slab(b,'Ice',(-.62,.193,-.62),(.30,.212,-.385));[slab(b,'Trim',a,c) for a,c in(((-.64,.19,-.39),(.32,.226,-.375)),((-.64,.19,-.63),(.32,.226,-.615)),((-.64,.19,-.63),(-.625,.226,-.375)),((.305,.19,-.63),(.32,.226,-.375)))]
    [egg(b,'Ice',(-.56+.115*i,.214,-.45-.10*(i%2)),(.05,0,0),(0,.014,0),(0,0,.045),8,5) for i in range(8)];[fish(b,(-.52+.147*i,.236,-.50),(.35,0,1),.082,('Fish','Fish2','Fish3')[i%3],up=(1,.5,-.2)) for i in range(6)];till(b,(.62,.195,-.50));crab(b,(.44,.195,-.48),.040,'Red',.2)
    on(b,r,0,orders('Fish'))
    # the kitchen on the left: where a player pays to have fish cooked
    def cook(b):hoodstove(b,True,l);pan(b,(-.10,.196,.17),lambda b,c:fish(b,c,(1,0,.2),.060,'Fish2',up=(0,.25,1)));potc(b,(.12,.196,.15),.062,'Fruit')
    on(b,r,-1.22,cook,.01);on(b,r,1.22,lambda b:(tabl(b,0,.17,.24,.11),boards2(b,(-.06,.150,.17),.11,.075),fish(b,(-.06,.170,.17),(1,0,0),.075,'Fish',up=(0,.3,1)),knife(b,(.10,.156,.13),.10,.9),lathe(b,('Tin',),(.17,.150,.18),[(0,.035),(.04,.045),(.04,.038),(.01,.03)],12)))
    on(b,r,-2.10,lambda b:(keg(b,(0,.075,.13),.075,.075),[fish(b,(C(a)*.028,.185,.13+S(a)*.028),(C(a)*.3,1,S(a)*.3),.060,('Fish','Fish3','Fish2')[i],up=(S(a),0,-C(a))) for i,a in enumerate((0,2.1,4.2))]));on(b,r,2.12,lambda b:icebox(b,(0,0,.13),.13,.085,.08,('Fish3','Fish','Fish2'),4,.062))
    if l==1:on(b,r,.62,lambda b:hangfish(b,(-.22,.60,.05),(.22,.60,.05),4,.058))
    if l>1:
        for g in(-1,1):on(b,r,g*.62,lambda b:hangfish(b,(-.24,.64,.05),(.24,.64,.05),5,.060,('Fish','Fish2','Fish3') if g>0 else ('Fish3','Fish','Fish2')))
        eat(b,.86,.42,lambda b,c:fish(b,V(*c)+V(0,.012,0),(1,0,.4),.036,'Fish2',up=(0,.3,1)));on(b,r,1.68,lambda b:shelfw(b,3,lambda b,c,i:(lathe(b,(('Cap4','CapF','Cap3')[i%3],),c,[(0,.030),(.05,.034),(.062,.024),(.062,0)],12),cyl(b,'Cut',V(*c)+V(0,.06,0),V(*c)+V(0,.075,0),.022,8)) if i%2 else lathe(b,('White',),c,[(0,.018),(.006,.036),(.05,.042),(.05,.036),(.012,.03)],12)))
        on(b,r,-1.70,lambda b:([cyl(b,'Wood',(g*.13,0,.10),(g*.13,.44,.05),.010,6) for g in(-1,1)],[cyl(b,'Rope',(-.13,.10+.07*i,.09-.008*i),(.13,.10+.07*i,.09-.008*i),.004,5) for i in range(5)],[cyl(b,'Rope',(-.10+.05*i,.06,.095),(-.10+.05*i,.42,.055),.004,5) for i in range(5)],[egg(b,('Red','White')[i%2],(-.10+.10*i,.43,.055),(.022,0,0),(0,.022,0),(0,0,.022),9,6) for i in range(3)]))
    if l>2:   # a great glass tank with living fish, and the rare catch on the wall
        x,z=-.86,.42;lathe(b,('Stone2',),(x,0,z),[(0,.215),(.05,.205),(.06,.225),(.09,.225),(.09,.16)],26);lathe(b,('Teal',),(x,.09,z),[(0,.180),(.17,.192),(.40,.180),(.40,0)],30);[cyl(b,'Brass',(x+C(a)*.196,.08,z+S(a)*.196),(x+C(a)*.186,.50,z+S(a)*.186),.010,6) for a in np.arange(6)*1.047];[ring(b,'Brass',(x,y,z),q,.012,k=26) for y,q in((.10,.193),(.485,.193))]
        for i in range(6):a=i*1.047+.5;fish(b,(x+C(a)*.198,.18+.05*((i*2)%5),z+S(a)*.198),(-S(a),.12,C(a)),.056,('Fish2','Fish3','Gold')[i%3]);
        [leafs(b,(x+C(a)*.190,.095,z+S(a)*.190),3,.11,.013,3.0,('Leaf','Moss')[i%2],i) for i,a in enumerate((0,1.05,2.1,3.14,4.2,5.2))]
        on(b,r,0,lambda b:(egg(b,'Bark',(0,.665,.012),(.17,0,0),(0,.062,0),(0,0,.012),18,5),fish(b,(0,.668,.045),(1,0,0),.105,'Gold','White')));garland(b,r,1.30,q0=.24);on(b,r,2.62,lambda b:chest2(b,0,0,1.0),.17)
    return b,[(.02,-.86,0,'snail','Smirk')]
# ---------- butcher shop
def rbutcher(l):
    b=Bag();r=begin(b,'butcher');rug(b,0,.40,.40,.25,c=('CapM','Cloth2','CapM'));both2(b,r,r.bend+.85,lambda b:bigpane(b,0,.46,.112,.022));both2(b,r,r.bend+.30,walllamp);both2(b,r,r.L-.13,plantcorner,.13)
    desk(b,0,-.46,.66,.13,cl='Red');slab(b,'White',(-.52,.193,-.57),(.24,.202,-.36));[steak(b,(-.45+.115*i,.203,-.52),.048,.4*i) for i in range(4)];links(b,[(-.48+.07*i,.215,-.42+.012*(i%2)) for i in range(9)],.016);ham(b,(.13,.235,-.46),.055,(1,0,.3));till(b,(.50,.195,-.46));on(b,r,0,orders('Meat'))
    on(b,r,-.58,lambda b:hangmeat(b,(-.16,.64,.06),(.16,.64,.06),3,.056,.03));on(b,r,.58,lambda b:hangmeat(b,(-.16,.64,.06),(.16,.64,.06),3,.056,.03))
    # left tower: the smoke oven. Right tower: the chopping block
    on(b,r,-r.bay,lambda b:(RM.forge(b,0,.12),grill(b,(0,.0,.42),1.05) if l>1 else hangmeat(b,(-.16,.50,.30),(.16,.50,.30),3,.040,.02)),.06)
    on(b,r,r.bay,lambda b:(stump(b,(0,0,.24),.105,.15),cleaver(b,(.02,.228,.24),.095,(.1,.1,1),-1.15),steak(b,(-.045,.155,.28),.045,.6),slab(b,'Bark',(-.20,.36,.012),(.20,.60,.030)),[cleaver(b,(-.10+.11*i,.47,.045),.060-.006*i,(0,0,1),1.5708) for i in range(3)]),.02)
    on(b,r,r.bend+.52,lambda b:(keg(b,(0,.075,.12),.070,.075)));on(b,r,-(r.bend+.52),lambda b:logs(b,(0,0,.12),3,.11,.036,(1,0,0)))
    if l>1:
        eat(b,.70,.46,lambda b,c:(steak(b,c,.040,.5),) if c[0]<.70 else [links(b,[V(*c)+V(-.036,.010,q),V(*c)+V(.036,.010,q+.008)],.011) for q in(-.020,.004,.028)],('CapM','Cap3'));both2(b,r,.50,lambda b:shelfw(b,2,lambda b,c,i:(lathe(b,(('Red','Gold','Leaf')[i%3],),c,[(0,.028),(.045,.031),(.058,.02),(.07,.02),(.07,0)],12) if i%2 else ham(b,V(*c)+V(0,.034,0),.034,(.2,-1,0),'Roast')),.17,.27))
    if l>2:
        x,z=-.80,.44;plat(b,'Stone2',(x,0,z),.26,.020,28);[egg(b,'Stone',(x+C(a)*.235,.030,z+S(a)*.235),(.045,0,0),(0,.028,0),(0,0,.040),8,5) for a in np.arange(12)*PI/6];spit(b,(x,.015,z),1.25);garland(b,r,.80,('Glow','Red','Gold'),.22)
        on(b,r,0,lambda b:(cleaver(b,(-.03,.665,.030),.115,(0,0,1),.45),cleaver(b,(.03,.665,.042),.115,(0,0,1),PI-.45)))
    return b,[(.02,-.80,0,'knight','Moustache')]
# ---------- bakery
def rbakery(l):
    b=Bag();r=begin(b,'bakery');rug(b,0,.42,.40,.26,c=('CapB','Cloth2','CapB'));both2(b,r,1.92,lambda b:bigpane(b,0,.46,.112,.022));both2(b,r,2.48,walllamp);both2(b,r,r.L-.13,plantcorner,.13)
    desk(b,.10,-.48,.66,.13,cl='CapB');loaf(b,(-.42,.195,-.48),.060,1.2);loaf(b,(-.29,.195,-.48),.060,1.2);loaf(b,(-.16,.195,-.48),.060,1.2);[bun(b,(-.03+.062*i,.195,-.53+.060*j),.030) for i in range(3) for j in range(2)];cake(b,(.30,.195,-.48),.060,2 if l<3 else 3);till(b,(.62,.195,-.48));on(b,r,.12,orders('Crust'))
    on(b,r,-1.05,lambda b:(oven(b,(0,0,.24),1.55,0,.27),cyl(b,'Wood',(.33,0,.16),(.37,.56,.05),.009,6),egg(b,'Cut',(.375,.60,.045),(.045,0,0),(0,.07,0),(0,0,.007),12,5)),.0)
    # the kneading table on the right
    on(b,r,1.15,lambda b:(tabl(b,0,.18,.27,.13),egg(b,'Crumb',(-.09,.172,.18),(.075,0,0),(0,.035,0),(0,0,.06),14,8),cyl(b,'Cut',(.03,.168,.12),(.13,.168,.24),.017,8),cyl(b,'Wood',(.01,.168,.096),(.15,.168,.264),.007,6),lathe(b,('Cap4',),(.20,.149,.12),[(0,.03),(.05,.052),(.05,.044),(.012,.03)],14),egg(b,'White',(.20,.19,.12),(.042,0,0),(0,.018,0),(0,0,.042),10,5),[egg(b,'White',(.05+.05*S(i*3),.151,.19+.05*C(i*2)),(.022,0,0),(0,.0025,0),(0,0,.018),8,4) for i in range(6)]))
    on(b,r,-1.92,lambda b:(sack(b,(-.09,0,.12),.085),sack(b,(.09,0,.12),.080,top='White'),sack(b,(0,0,.25),.068)));on(b,r,2.28 if l<2 else 2.62,lambda b:wheat(b,(0,0,.12),.26))
    if l>1:
        on(b,r,.66,lambda b:shelfw(b,3,lambda b,c,i:(loaf(b,c,.040,1.2) if i%3==0 else bun(b,c,.026) if i%3==1 else basket(b,c,.036,.032)),.22));on(b,r,-.42,lambda b:pretzel(b,(0,.56,.03),.125));eat(b,.82,.42,lambda b,c:(bun(b,V(*c)+V(-.012,0,0),.020),bun(b,V(*c)+V(.022,0,.012),.016)),('CapB','Cap2'));basket(b,(-.62,0,-.36),.080,.095,'long');on(b,r,-2.42,lambda b:wheat(b,(0,0,.12),.24))
    if l>2:   # the millstone, turned by the windmill on the roof
        x,z=-.80,.44;plat(b,'Wood',(x,0,z),.25,.045,28);lathe(b,('Stone2',),(x,.045,z),[(0,.205),(.055,.205),(.055,0)],26);lathe(b,('Stone',),(x,.106,z),[(0,.185),(.060,.185),(.066,.178),(.066,0)],26);[slab(b,'Stone2',(x-.17,.171,z-.004),(x+.17,.176,z+.004)) if i==0 else slab(b,'Stone2',(x-.004,.171,z-.17),(x+.004,.176,z+.17)) for i in range(2)];cyl(b,'Wood',(x,.16,z),(x,.78,z),.024,10);lathe(b,('Wood',),(x,.20,z),[(0,.028),(.09,.085),(.09,.070)],14);ring(b,'Brass',(x,.60,z),.115,.013,k=20)
        [cyl(b,'Brass',(x,.60,z),(x+C(a)*.115,.60,z+S(a)*.115),.008,5) for a in np.arange(6)*1.047];[cyl(b,'Brass',(x+C(a)*.12,.60,z+S(a)*.12),(x+C(a)*.150,.60,z+S(a)*.150),.012,5) for a in np.arange(12)*PI/6];[egg(b,'White',(x+C(a)*.21,.052,z+S(a)*.21),(.035,0,0),(0,.010,0),(0,0,.030),8,4) for a in np.arange(9)*.7]
        garland(b,r,.95,('Glow','Gold','Pink'));on(b,r,1.66,lambda b:(cyl(b,'Stem',(0,0,.12),(0,.11,.12),.03,10),cyl(b,'White',(0,.11,.12),(0,.12,.12),.12,20),cake(b,(0,.12,.12),.095,3)))
    return b,[(.10,-.83,0,'redcap','Happy')]
# ---------- port
def rport(l):
    b=Bag();r=begin(b,'port');w=r.w;rug(b,0,.40,.46,.27,c=('Navy','Cloth2','Navy'));both2(b,r,w+1.02,lambda b:bigpane(b,0,.46,.112,.022));both2(b,r,w+.30,walllamp);both2(b,r,r.L-.13,plantcorner,.13)
    desk(b,0,-.475,.825,.125,cl='Navy')   # the ships for sale stand on the counter in little bowls of water
    [(turn(b,'Cloth2',(x,.194,-.475),[(0,.172),(.018,.162)],.0066),turn(b,'Water',(x,.205,-.475),[(0,.152),(.013,.150)],.0064)) for x in(-.63,-.21,.21,.63)]
    def chart(b):   # a sea chart with the Arena in the middle and islands around it
        P=lambda sl,u,v0,v1,d:panel(b,sl,(-u,v1,d),(-u,v0,d),(2*u,0,0),.008);P('Trim',.30,.32,.70,.014);P('Map',.275,.340,.68,.021);egg(b,'Dark',(0,.51,.028),(.026,0,0),(0,.026,0),(0,0,.004),12,4);ring(b,'Navy',(0,.51,.026),.045,.004,(0,0,1),16);[egg(b,('Leaf','Gold','Red','Cap2','Cap4','Moss')[i%6],(C(a)*(.13+.05*(i%2)*1.6),.51+S(a)*(.09+.035*(i%2)),.027),(.020,0,0),(0,.014,0),(0,0,.004),9,4) for i,a in enumerate(np.arange(10)*PI/5)];[cyl(b,'Red',(.05+.022*i,.45+.012*i,.029),(.062+.022*i,.457+.012*i,.029),.0035,4) for i in range(4)]
    on(b,r,0,chart);on(b,r,-(w+.62),lambda b:(coil(b,(0,0,.14),.085,5),anchor(b,(.0,.36,.035),.19)));on(b,r,w+.62,lambda b:(crate2(b,(-.07,0,.13),.085,('Red','Fruit','Leaf')),keg(b,(.12,.075,.12),.065,.075)));on(b,r,-.72,lambda b:lifebuoy(b,(0,.50,.03),.088));on(b,r,.72,lambda b:lifebuoy(b,(0,.50,.03),.088) if l<2 else (ring(b,'Wood',(0,.50,.045),.105,.014,(0,0,1),20),[cyl(b,'Wood',(0,.50,.045),(C(a)*.150,.50+S(a)*.150,.045),.010,6) for a in np.arange(8)*PI/4],egg(b,'Gold',(0,.50,.055),(.030,0,0),(0,.030,0),(0,0,.016),12,5)))
    both2(b,r,w-.12,lambda b:([cyl(b,'Wood',(.05*i-.05,0,.05+.03*i),(.05*i-.06,.60,.03),.009,6) for i in range(3)],[egg(b,'Cut',(.05*i-.05,.05,.05+.03*i),(.026,0,0),(0,.07,0),(0,0,.007),9,5) for i in range(3)]) )
    if l>1:   # a boat being built
        x,z=.90,.40
        for i in range(-4,5):t=i/4.6;q=np.sqrt(1-t*t);Q=[V(x+C(a)*.13*q,.12+.10*(1-S(-a)) if 0 else .17+S(a)*.105*q+.03*t*t,z+.30*t) for a in np.linspace(PI,2*PI,9)];[cyl(b,'Cut',a,c,.008,5) for a,c in zip(Q[:-1],Q[1:])]
        [[cyl(b,'Wood',a,c,.010,6) for a,c in zip(Q[:-1],Q[1:])] for Q in([V(x+g*.13*np.sqrt(max(0,1-t*t)),.17+.035*t*t,z+.31*t) for t in np.linspace(-1,1,13)] for g in(-1,1))];[cyl(b,'Wood',a,c,.012,6) for a,c in zip(*(lambda Q:(Q[:-1],Q[1:]))([V(x,.17-.105*np.sqrt(max(0,1-t*t))+.035*t*t,z+.31*t) for t in np.linspace(-1,1,11)]))]
        P=np.array([[V(x+C(a)*.136*np.sqrt(max(0,1-t*t)),.17+S(a)*.111*np.sqrt(max(0,1-t*t))+.03*t*t,z+.302*t) for a in np.linspace(PI,PI+1.0,5)] for t in np.linspace(-.97,.97,11)]);surf(b,'CapP',P,lambda p:p-V(x,.2,z));surf(b,'Wood',P+V(.004,.004,0),lambda p:V(x,.2,z)-p)
        for q in(-.17,.17):[cyl(b,'Bark',(x-.13,0,z+q),(x+.05,.13,z+q),.012,6),cyl(b,'Bark',(x+.13,0,z+q),(x-.05,.13,z+q),.012,6)]
        hammer2(b,(x-.20,.012,z+.18),(x-.27,.015,z+.27),.9);on(b,r,-(w+1.32) if 0 else -(w+1.36),lambda b:chest2(b,0,0,1.0),.17) if l>2 else None
    if l>2:   # a table with a globe and a telescope, flags and the lamp of the lighthouse
        x,z=-.88,.40;tabl(b,x,z,.17,.17,.135);egg(b,'Water',(x-.04,.245,z-.03),(.068,0,0),(0,.068,0),(0,0,.068),18,11);[egg(b,'Leaf',V(x-.04,.245,z-.03)+V(*d)/np.linalg.norm(d)*.062,V(*d)/np.linalg.norm(d)*.010,frame(d)[1]*.032,frame(d)[2]*.040,9,5) for d in((1,.4,1),(-1,.2,.8),(.2,-.5,1),(0,1,.3),(1,-.2,-.6))];ring(b,'Brass',(x-.04,.245,z-.03),.082,.007,(.9,0,.45),20);lathe(b,('Brass',),(x-.04,.149,z-.03),[(0,.045),(.01,.04),(.018,.008),(.03,.008)],12);cyl(b,'Brass',(x+.02,.165,z+.11),(x+.12,.180,z+.02),.018,9,.024);panel(b,'Map',(x+.03,.153,z-.12),(x+.03,.153,z-.02),(.11,0,.02),.003)
        bunting(b,r,-1.30,1.30,('Stripe','White','Navy','CapP'),12,.76);on(b,r,0,lambda b:(lathe(b,('Brass',),(0,.0,.12),[(0,.07),(.02,.07),(.03,.03),(.10,.03),(.11,.075),(.12,.075)],16),cyl(b,'Glow',(0,.12,.12),(0,.23,.12),.055,14),[cyl(b,'Brass',(C(a)*.06,.12,.12+S(a)*.06),(C(a)*.06,.23,.12+S(a)*.06),.006,5) for a in np.arange(6)*1.047],lathe(b,('Stripe',),(0,.23,.12),[(0,.078),(.05,.03),(.06,0)],14)))
    return b,[(1.04,-.50,-.35,'starter','Big beard')]
# ---------- garden
def rgarden(l):
    b=Bag();r=begin(b,'garden');lathe(b,('Moss',),(0,0,.42),[(0,.40),(.007,.395),(.007,0)],36);lathe(b,('Grass2',),(0,.0075,.42),[(0,.345),(.004,.340),(.004,0)],36);both2(b,r,r.L-.13,plantcorner,.13);both2(b,r,2.62,walllamp)
    def arched(b,w2=.19,h=.50):   # a tall greenhouse window with leaves behind it
        A=np.linspace(0,PI,11);O=[(w2,.14),*[(w2*C(a),.14+h-w2+w2*S(a)) for a in A],(-w2,.14)];v=np.array([V(0,.34,.010)]+[V(p[0],p[1],.010) for p in O]);n=len(O);b.put(v,np.tile(V(0,0,1.),(n+1,1)),np.array([[0,1+i,1+(i+1)%n] for i in range(n)]),'Glass');Q=[V(p[0],p[1],.018) for p in O];[cyl(b,'Stem',a,c,.018,7) for a,c in zip(Q,Q[1:]+Q[:1])];cyl(b,'Stem',(0,.14,.016),(0,.14+h,.016),.010,6);cyl(b,'Stem',(-w2,.36,.016),(w2,.36,.016),.010,6);[egg(b,('Leaf','Moss')[i%2],(-w2*.75+w2*1.5*i/6,.20+.03*(i%3),.014),(.018*(-1)**i,.055,0),(.018,-.006*(-1)**i,0),(0,0,.003),7,5) for i in range(7)]
    [on(b,r,q,arched) for q in((-1.275,1.275,-1.925,1.925) if l>1 else (-1.275,1.275))]
    desk(b,0,-.50,.62,.125,cl='CapG');till(b,(.44,.195,-.50));[(potp(b,(x,.195,-.50),.045,.055,s),f(b,(x,.242,-.50),1.35)) for x,s,f in((-.48,'Pot',glowcap),(-.33,'Cap4',redcap),(-.18,'Cap2',moonbell))];can(b,(.10,.195,-.50),.060,'Tin',.4)
    pics=('Teal','Cap','White','Moss','Violet');cs=('CapF','CapP','CapM','CapB','Cap2')   # one packet for each of the realm's five seeds
    on(b,r,0,lambda b:(slab(b,'Wood',(-.30,.335,.004),(.30,.645,.020)),[slab(b,'Trim',(-.29,y,.018),(.29,y+.012,.050)) for y in(.345,.495)],[packet(b,(-.23+.115*i,.422+.150*j,.040),.056,cs[i],pics[i]) for i in range(5) for j in range(2)]))
    def steps(L,s=1.25):   # plants on a stepped stand
        def f(b):
            [slab(b,'Wood',(-.25,.085*(2-i)-.012+.045,.07+.10*i-.05),(.25,.085*(2-i)+.045,.07+.10*i+.05)) for i in range(3)];[slab(b,'Trim',(g*.25-.010,0,.02),(g*.25+.010,.21-.17*0,.05)) for g in(-1,1)];[cyl(b,'Trim',(g*.25,.205,.04),(g*.25,.03,.32),.011,6) for g in(-1,1)]
            for i in range(3):
                for j in range(3):x=-.165+.165*j;y=.085*(2-i)+.045;potp(b,(x,y,.07+.10*i),.036,.044,('Pot','Cap4','Cap2','CapP')[(i*2+j)%4]);L[(i*3+j)%len(L)](b,(x,y+.038,.07+.10*i),s)
        return f
    A=(glowcap,flw('Pink'),redcap,moonbell,mosspuff,flw('Gold'),fairyring,flw('Violet'));on(b,r,-1.40 if l>1 else -1.62,steps(A));on(b,r,2.15,lambda b:(sack(b,(-.10,0,.12),.080,top='Soil'),sack(b,(.09,0,.12),.075),[potp(b,(q,e,w),.045,.06) for q,e,w in((-.02,0,.26),(.10,0,.27),(.04,.06,.265))]))
    on(b,r,1.40 if l>1 else 1.62,lambda b:(tabl(b,0,.17,.26,.12),[(potp(b,(-.18+.12*i,.149,.17),.042,.052),leafs(b,(-.18+.12*i,.195,.17),5,.05,.012,.9,('Leaf','Moss')[i%2],i)) for i in range(3)],egg(b,'Soil',(.17,.155,.17),(.055,0,0),(0,.022,0),(0,0,.05),10,5),knife(b,(.16,.175,.20),.06,.6)))
    if l>1:
        for g in(-1,1):   # hanging baskets, and beds in front
            on(b,r,g*.62,lambda b:([cyl(b,'Rope',(C(a)*.06,.50,.12+S(a)*.06),(0,.68,.10),.004,5) for a in(0,2.1,4.2)],egg(b,'Straw',(0,.485,.12),(.075,0,0),(0,.045,0),(0,0,.075),14,7),leafs(b,(0,.51,.12),9,.12,.018,.1,'Leaf',g),leafs(b,(0,.50,.12),7,.11,.015,-.6,'Moss',.4),[egg(b,('Pink','Violet')[g>0],(C(a)*.085,.50+.02*S(a*3),.12+S(a)*.085),(.018,0,0),(0,.018,0),(0,0,.018),8,5) for a in np.arange(5)*1.257]))
        for x,L in((-.90,(glowcap,redcap,moonbell,flw('Pink'))),(.90,(flw('Gold'),mosspuff,flw('Violet'),fairyring))):
            q=Bag();h=.075;[slab(q,'Wood',(x0,0,z0),(x1,h,z1)) for x0,x1,z0,z1 in((-.13,.13,-.27,-.25),(-.13,.13,.25,.27),(-.13,-.11,-.27,.27),(.11,.13,-.27,.27))];slab(q,'Soil',(-.115,0,-.255),(.115,h*.8,.255));[f(q,(.045*(-1)**i,h*.78,-.18+.12*i),1.6) for i,f in enumerate(L)];move(b,q,(x,0,.36))
    if l>2:   # a pond with a stone rim and a glowing fountain, and vines overhead
        b2=Bag();lathe(b2,('Stone2',),(0,0,0),[(0,.225),(.07,.215),(.08,.195),(.08,.180),(.03,.175)],30);cyl(b2,'Water',(0,.03,0),(0,.058,0),.182,30);lathe(b2,('Stem',),(0,.03,0),[(0,.060),(.10,.035),(.20,.030),(.22,.045)],14);cap(b2,(0,.255,0),.115,.075,'Teal',6,3,.16);[cyl(b2,'Glass',(C(a)*.105,.245,S(a)*.105),(C(a)*.135,.060,S(a)*.135),.006,5) for a in np.arange(8)*PI/4];[egg(b2,'Leaf',(C(a)*.135,.062,S(a)*.135),(.034,0,0),(0,.004,0),(0,0,.030),10,4) for a in(.4,2.4,4.4)];[egg(b2,'Pink',(C(a)*.135,.072,S(a)*.135),(.015,0,0),(0,.012,0),(0,0,.015),8,5) for a in(.4,4.4)];move(b,b2,(0,.008,.42))
        bunting(b,r,-.95,.95,('Leaf','Moss'),12,.74);[on(b,r,q,lambda b:vine(b,[(0,.74,.05),(.02,.50,.05),(-.02,.24,.06)],8)) for q in(-1.38,-.72 if 0 else -2.05,1.38,2.45)];garland(b,r,.95);on(b,r,-2.15,lambda b:chest2(b,0,0,1.0),.17)
    else:on(b,r,-2.15,lambda b:(can(b,(0,0,.14),.085,'Tin',.6),[cyl(b,'Wood',(.12+.04*i,0,.08),(.11+.05*i,.42,.03),.009,6) for i in range(2)],panel(b,'Iron',(.09,.09,.085),(.09,.0,.10),(.06,0,0),.008),[cyl(b,'Iron',(.14+.02*i,.07,.08),(.14+.02*i,.0,.09),.004,5) for i in range(3)],cyl(b,'Iron',(.135,.07,.08),(.185,.07,.08),.005,5)))
    return b,[(0,-.85,0,'wizard','Happy')]
# ---------- decor shop
def rdecor(l):
    b=Bag();r=begin(b,'decor');rug(b,0,.36,.44,.27,c=('CapD','Cloth2','CapD'));both2(b,r,r.L-.13,plantcorner,.13);both2(b,r,r.bend+.22,walllamp)
    desk(b,0,-.52,.42,.115,cl='CapD');till(b,(.27,.195,-.52));vase(b,(-.28,.195,-.52),.070,'Cap4');slab(b,'Cloth',(-.12,.195,-.57),(.08,.203,-.46));[slab(b,sl,(-.10+.045*i,.203,-.55),(-.065+.045*i,.209,-.48)) for i,sl in enumerate(('CapD','Cap4','CapP','Cap2'))]   # cloth samples
    on(b,r,0,lambda b:picture(b,(0,.52,.02),.15,.105,k=1));on(b,r,-.46,lambda b:picture(b,(0,.50,.02),.10,.075,k=0));on(b,r,.46,lambda b:picture(b,(0,.50,.02),.10,.075,k=2))
    m=r.bay
    # two small rooms in the towers: a sitting corner and a dining corner
    on(b,r,-m,lambda b:(lathe(b,('Cap4',),(0,0,.30),[(0,.24),(.008,.235),(.008,0)],28),armchair(b,(-.02,.008,.24),.185,'CapD',.25),flamp(b,(.20,.008,.16),.44,'Cap3')),.03)
    on(b,r,m,lambda b:(lathe(b,('CapP',),(0,0,.30),[(0,.24),(.008,.235),(.008,0)],28),lathe(b,('Stem',),(0,.008,.26),[(0,.07),(.02,.05),(.13,.03),(.145,.05)],14),cyl(b,'Wood',(0,.150,.26),(0,.168,.26),.135,22),vase(b,(0,.168,.26),.050,'Cap2','Gold'),stool(b,-.17,.36,'Cap'),stool(b,.17,.36,'Cap4')),.03)
    on(b,r,r.bend+.62,lambda b:clock(b,(0,0,.10),.50,0));on(b,r,-(r.bend+.62),lambda b:(tabl(b,0,.11,.17,.085,.13),vase(b,(-.09,.144,.11),.065,'CapP','Violet'),vase(b,(.06,.144,.11),.080,'Cap4','Pink')))
    if l>1:
        both2(b,r,.46,lambda b:shelfw(b,2,lambda b,c,i:(vase(b,c,.038,('Cap4','Cap2','CapP','CapD')[i%4],None) if i%3==0 else flamp(b,c,.11,('Cap','CapD')[i%2]) if i%3==1 else (egg(b,('Cloth','CapD','CapP')[i%3],V(*c)+V(0,.022,0),(.038,0,0),(0,.020,0),(0,0,.032),10,6),egg(b,'Gold',V(*c)+V(0,.040,0),(.008,0,0),(0,.005,0),(0,0,.008),6,4))),.17,.30))
        sofa(b,(.84,0,.40),.175,'Cap2',-1.25);move(b,drawn(lambda b:([cyl(b,'Wood',(g*.05,0,-.08),(g*.05,.16,-.02),.010,6) for g in(-1,1)],mirror(b,(0,.27,0),.215,(0,.14,1)))),(-.66,0,-.10),.45)
        lathe(b,('Wood',),(.55,0,.46),[(0,.05),(.015,.045),(.02,.015),(.09,.015),(.095,.075),(.11,.075),(.11,0)],16);fruitb(b,(.55,.11,.46))
    if l>2:   # things for outside: a lamp post, a bench and a golden snail; and a round lamp overhead at the back
        x,z=-.86,.40;lathe(b,('Moss',),(x,0,z),[(0,.27),(.012,.262),(.012,0)],30);RM.snail(b,(x-.02,.012,z),.62);post(b,(x+.16,0,z-.16),.42,.016,'Stem');cap(b,(x+.16,.43,z-.16),.085,.055,'CapD',5,3,.17);lamp(b,(x+.16,.375,z-.095),.8,.02);[flw(sl)(b,(x+C(a)*.21,.01,z+S(a)*.21),1.1) for sl,a in(('Pink',.6),('Gold',1.6),('Violet',2.6),('White',3.6))]
        garland(b,r,.72,('Glow','Pink','Teal'));on(b,r,-(r.bend+1.62) if 0 else r.L-.52,lambda b:chest2(b,0,0,1.0),.17);[on(b,r,g*m,lambda b:lamp(b,(0,.62,.22),1.2,.10)) for g in(-1,1)]
    return b,[(0,-.86,0,'wizard' if 0 else 'redcap','Lashes')]
def post(b,a,h,r=.016,slot='Wood',c=None):a=V(*a);cyl(b,slot,a,a+V(0,h,0),r*1.1,9,r*.92)
N.update(Shell2='#f7d071')
ROOMS=[('fish','Fish market',rfish),('butcher','Butcher shop',rbutcher),('bakery','Bakery',rbakery),('port','The port',rport),('garden','Garden',rgarden),('decor','Decor shop',rdecor)]
def keepers(L):return crew([('mushroom',f,'Bald' if 0 else 'Quiff',face,'#e3a981','#4a2f22',x,0,z,t,.31) for x,z,t,f,face in L])
def publish(only=None):
    f0='beans/shoprooms-mushroom.json';old={q['id']:q for q in json.load(open(f0))} if os.path.exists(f0) else {};o=[]
    for kind,n,f in ROOMS:
        if only and kind not in only and kind in old:o.append(old[kind]);continue
        M=[];K=[];KC=[]
        for l in(1,2,3):
            bean.LIMIT=10**6;b,who=f(l);slim(b,60000);M.append(b.save());cm,cc=keepers(who)
            if kind=='port':cm,cc=with_ships(cm,cc,'mushroom')
            K.append(cm);KC.append(cc);print('room',kind,l,M[-1]['t'],[s for s in M[-1]['slots'] if s not in N],flush=True)
        S0={s for m in M for s in m['slots']};o.append(dict(id=kind,name=n,build=1,room=1,size=2,colors={a:v for a,v in N.items() if a in S0},meshes=M,crew=K,crewc=KC,plan=dict(REC)))
    json.dump(o,open(f0,'w'))
if __name__=='__main__':publish(sys.argv[1:])
