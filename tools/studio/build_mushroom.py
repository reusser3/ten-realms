"""The five buildings of the Mushroom forest, at three levels"""
from build import *
N=dict(Stem='#f0e2c6',Cap='#c8372f',Cap2='#8a4fc0',Cap3='#e08a2f',Cap4='#2f9c8a',Spots='#fff3df',Gills='#e6cfae',Wood='#7a4e30',Trim='#5a3a28',Stone='#a49a90',Stone2='#8a8078',Iron='#59606b',Gold='#e8b53a',Brass='#e8b53a',Glow='#ffd873',Moss='#6f9a3f',Grass='#5f9a4a',Sand='#d8bc84',Path='#b09a7a',Rope='#d9c08a',Cloth='#7a3fb0',Cloth2='#f3e6cf',Emblem='#f3e6cf',Red='#d6452f',White='#fff8ee',Straw='#dcb95e',Bark='#6b4a36',Cut='#d9b27a',Fire='#ff7a1f',Core='#ffe08a',Steam='#f4ece6',Teal='#6af0d0',Violet='#c08aff',Fruit='#f0903a',Leaf='#6fae4a',Snail='#e2c08a',Shell='#e8b53a',Dark='#1a1613')
def stalk(b,c,r,h,wob=.004,g=.0088):turn(b,'Stem',c,[(-.02,r*1.24),(h*.06,r*1.20),(h*.22,r*1.08),(h*.50,r*.93),(h*.80,r*.86),(h,r*.98)],g,wob)
def shroom(b,x,z,r,h,cap='Cap',y=0,seed=3,lean=(0,1,0),n=7,flat2=.62):   # a plain mushroom
    turn(b,'Stem',(x,y,z),[(-.02,r*.42),(h*.2,r*.36),(h*.7,r*.27),(h,r*.32)],.0070,0);mcap(b,(x,y+h,z),r,r*flat2,cap,'Spots','Gills',n,seed,.17,lean)
def glows(b,L):   # little glowing mushrooms: (x, z, size, color)
    for x,z,s,sl in L:rod(b,'Stem',[V(x,-.01,z),V(x+.006*s,.075*s,z)],[.013*s,.010*s],.0054);b.add(lambda p:cut(ell(p,(x+.006*s,.075*s,z),(.042*s,.036*s,.042*s)),p[...,1]-.070*s,.003),(x-.05*s,.06*s,z-.05*s),(x+.06*s,.12*s,z+.05*s),sl,.0056,None,.32)
def roots(b,r,n=7,s=1,skip=.42):
    for i in range(n):
        a=i*2*np.pi/n+.45
        if abs(np.arctan2(np.sin(a-np.pi/2),np.cos(a-np.pi/2)))<skip:continue
        d=V(C(a),0,S(a));rod(b,'Stem',smooth([d*r*.85+V(0,.10*s,0),d*r*1.25+V(0,.045*s,0),d*r*1.62+V(S(a*3)*.03,.004,C(a*3)*.03)],7),list(np.linspace(.058*s,.016*s,7)),.0072)
def hood(b,c,r,sl='Cap3'):mcap(b,c,r,r*.62,sl,'Spots','Gills',4,5,.18,(0,1,.30))   # a little cap above a door
def ringdeck(b,y,r,w,gap=None):   # a round balcony
    b.add(lambda p:np.maximum(np.maximum(abs(p[...,1]-y)-.014,np.hypot(p[...,0],p[...,2])-r-w),r*.8-np.hypot(p[...,0],p[...,2]))+.003*np.clip(1-abs(S(np.arctan2(p[...,2],p[...,0])*16))*6,0,1),(-r-w-.02,y-.03,-r-w-.02),(r+w+.02,y+.03,r+w+.02),'Wood',.0084,None,.3);A=np.linspace(0,2*np.pi,19);q=r+w*.90
    rod(b,'Trim',[V(C(a)*q,y+.075,S(a)*q) for a in A],.010,.0058);[rod(b,'Trim',[V(C(a)*q,y,S(a)*q),V(C(a)*q,y+.078,S(a)*q)],.0085,.0054) for a in A[:-1]]
    for i in range(6):a=i*np.pi/3+.5;rod(b,'Trim',[V(C(a)*r*.92,y-.10,S(a)*r*.92),V(C(a)*q,y-.012,S(a)*q)],.014,.0060)
def vine(b,P,n=6):   # a leafy vine along the points
    Q=smooth(P,22);rod(b,'Moss',Q,.0075,.0052);[fin(b,'Leaf',Q[i],V(*Q[i])+V(.020*(-1)**i,-.026,.020),.013,.005,(0,0,1),.6,g=.0050) for i in range(1,22,max(1,22//n))]
def hall(l):   # half size
    b=Bag();r=[.27,.30,.32][l-1];h=[.44,.66,.80][l-1];R=[.52,.56,.60][l-1];H=[.33,.35,.37][l-1]
    stalk(b,(0,0,0),r,h,.005,.0096);roots(b,r,8,1.05);mcap(b,(0,h+.02,0),R,H,'Cap','Spots','Gills',15,4,.15);door(b,(0,.030,r*1.085),.155,.235);hood(b,(0,.335,r*1.12),.150);[lamp(b,(s*.135,.225,r*1.10),.72,.03) for s in(-1,1)]
    for i in range(3):b.add(lambda p:(np.sqrt((p[...,0]/(.120+.035*i))**2+((p[...,2]-r*1.10)/(.075+.045*i))**2+1e-9)-1)*.08+np.maximum(0,abs(p[...,1]-.012+.012*i)-.014)*2-.0,(-.24,-.03,r*.95),(.24,.05,r*1.1+.20),'Stone' if i%2 else 'Stone2',.0082,None,.3)
    ang=lambda a,y,q:(S(a)*q,y,C(a)*q)
    for s in(-1,1):pane(b,ang(s*.95,.255,r*1.00),ang(s*.95,0,1),.050)
    pebbles(b,[(.03,.50,.045),(-.04,.59,.038),(.05,.655,.030)]);glows(b,[(.44,.30,1.0,'Teal'),(.50,.23,.7,'Violet'),(-.47,.27,1.0,'Violet'),(-.40,.36,.7,'Teal'),(-.53,-.15,.9,'Teal'),(.52,-.2,.8,'Teal')])
    shroom(b,-.42,-.36,.105,.12,'Cap3');shroom(b,.40,-.42,.085,.10,'Cap4');vine(b,[(-.20,h-.02,r*.70),(-.24,h*.62,r*.72),(-.16,h*.40,r*.86)])
    # chimney with smoke
    x,z=-.24,-.10;turn(b,'Stone2',(x,h+H*.55,z),[(0,.052),(.17,.044),(.172,.056),(.20,.056)],.0066,.003);puffs(b,'Steam',[(x-.01,h+H*.55+.25,z,.034),(x-.045,h+H*.55+.31,z+.01,.044),(x-.095,h+H*.55+.375,z,.052)],.02,.0074)
    if l>1:
        ringdeck(b,h*.60,r*.90,.115);[pane(b,ang(a,h*.60+.115,r*.93),ang(a,0,1),.042) for a in(-.75,0,.75,2.3,3.9)]
        for s in(-1,1):   # side towers
            x,z=s*.470,.085;hh=.30 if s>0 else .24;turn(b,'Stem',(x,0,z),[(-.02,.125),(.05,.115),(hh*.7,.092),(hh,.100)],.0076,.003);mcap(b,(x,hh+.01,z),.185,.135,'Cap2' if s<0 else 'Cap3','Spots','Gills',7,6+s,.16);pane(b,(x,.155,z+.100),(0,0,1),.030);lamp(b,(x+s*.115,hh-.055,z+.05),.6,.03)
        banner2(b,(0,h*.60-.03,r*.90+.125),.13,.13,'Cloth',lambda u,v:np.minimum(np.hypot(u,v*1.3-.012)-.030,np.maximum(abs(u)-.010,abs(v+.018)-.022)))
    if l>2:
        y=h+H*.90;turn(b,'Stem',(0,y,0),[(-.05,.135),(.05,.120),(.13,.128)],.0076,.003);[pane(b,ang(a,y+.055,.122),ang(a,0,1),.030) for a in np.arange(5)*1.257];mcap(b,(0,y+.14,0),.235,.155,'Cap2','Spots','Gills',8,2,.15);y2=y+.14+.150;rod(b,'Gold',[V(0,y2-.02,0),V(0,y2+.075,0)],[.022,.008],.0058);b.ball((0,y2+.085,0),(.026,)*3,'Glow',m=14)
        for i in range(12):a=i*np.pi/6+.2;o=V(C(a)*R*.93,h+.005,S(a)*R*.93);rod(b,'Rope',[o,o-V(0,.045,0)],.004,.0046);b.ball(o-V(0,.056,0),(.016,.018,.016),'Glow',m=8)
        for s in(-1,1):   # rope bridges from the balcony to the towers
            A=V(s*.36,h*.60,.03);B2=V(s*.47,.33 if s>0 else .275,.075)
            gem(b,'Teal' if s>0 else 'Violet',(s*.30,-.01,.52),(s*.34,.135,.55),.032);gem(b,'Teal' if s>0 else 'Violet',(s*.345,-.01,.50),(s*.40,.085,.51),.024);post(b,(s*.215,0,.56),.15,.011,'Gold');b.ball((s*.215,.172,.56),(.024,.028,.024),'Glow',m=12)
        shroom(b,.20,.0,.085,.09,'Cap4',h+H*.74,5,(.6,1,.1),5)
    return b
def house(b,x,z,r,h,R,H,cap,seed=4,win=True,dr=True,yaw=0.):   # a round mushroom house
    stalk(b,(x,0,z),r,h,.004);mcap(b,(x,h+.01,z),R,H,cap,'Spots','Gills',11,seed,.16);d=V(S(yaw),0,C(yaw))
    if dr:door(b,V(x,.012,z)+d*r*1.09,.150,.245,d)
    if win:
        for a in(-1.0,1.0):n=V(S(yaw+a),0,C(yaw+a));pane(b,V(x,.225,z)+n*r*1.0,n,.046)
def work(l):
    b=Bag();r=[.23,.245,.255][l-1];h=[.38,.44,.50][l-1];x,z=-.17,-.14;house(b,x,z,r,h,[.40,.43,.45][l-1],[.27,.29,.30][l-1],'Cap3',8);hood(b,(x,.345,z+r*1.14),.125,'Cap4')
    cx,cz=x-.12,z-.18;top=h+.22;turn(b,'Stone2',(cx,h*.6,cz),[(0,.070),(top-h*.6+.10,.056),(top-h*.6+.102,.072),(top-h*.6+.14,.072)],.0074,.004);puffs(b,'Steam',[(cx,top+.19,cz,.044),(cx-.04,top+.27,cz+.01,.058),(cx-.10,top+.36,cz,.070)],.03,.0088)
    # anvil on a stump, bench and logs
    turn(b,'Bark',(.33,0,.33),[(-.01,.085),(.02,.075),(.115,.070)],.0066,.003);turn(b,'Cut',(.33,.112,.33),[(0,.066),(.008,.064)],.0060);anvil2(b,(.32,.118,.33),.95);hammer2(b,(.43,.02,.44),(.375,.25,.385),1.1);logs(b,(-.44,0,.27),3,.11,.034,(1,0,.35));pebbles(b,[(-.13,.30,.055),(-.06,.42,.050),(-.12,.54,.045)]);glows(b,[(-.56,.0,.9,'Teal'),(-.52,-.35,1.0,'Violet'),(.10,-.50,.9,'Teal')])
    if l==1:rod(b,'Wood',[V(.18,.0,-.02),V(.18,.24,-.02)],.016,.006);rod(b,'Wood',[V(.50,.0,-.02),V(.50,.24,-.02)],.016,.006);rod(b,'Wood',[V(.16,.24,-.02),V(.52,.24,-.02)],.016,.006);[hammer2(b,(.24+.09*i,.225,.005),(.24+.09*i,.115,.005),.9) if i%2 else fin(b,'Iron',(.24+.09*i,.215,.008),(.24+.09*i,.09,.008),.022,.006,(0,0,1),.4) for i in range(3)]
    if l>1:   # an open forge under its own cap
        fx,fz=.33,-.12;b.add(lambda p:np.maximum(boxy(p,(fx,.10,fz),(.145,.115,.115),6)+.004*S(p[...,0]*60)*S(p[...,1]*70+p[...,2]*50),-boxy(p,(fx,.120,fz+.075),(.085,.062,.09),4)),(fx-.17,-.02,fz-.14),(fx+.17,.23,fz+.14),'Stone',.0076,None,.28);b.ball((fx,.085,fz+.03),(.080,.045,.060),'Fire',m=14);[fire(b,('Fire','Core','Fire')[i],(fx+(i-1)*.038,.08,fz+.055),(fx+(i-1)*.045,.185-.03*abs(i-1),fz+.06),.026,(.01,0,0)) for i in range(3)]
        for a,c in((-1,-1),(1,-1),(-1,1),(1,1)):post(b,(fx+a*.175,0,fz+c*.15),.36,.017,'Stem')
        mcap(b,(fx,.375,fz),.275,.165,'Cap4','Spots','Gills',8,3,.16);turn(b,'Stone2',(fx+.02,.46,fz-.05),[(0,.045),(.14,.038),(.142,.050),(.17,.050)],.0066,.003);[b.add(lambda p:boxy(p,(.52,.018+.030*k,.12+.055*i+.02*k),(.045,.014,.020),5),(.46,-.01,.05),(.58,.12,.30),'Gold' if (i+k)%2 else 'Iron',.0060,None,.3) for k in range(2) for i in range(3-k)]
    if l>2:   # turning gears, a second cap and a crane
        from ships_volcano import gear as G
        for (gx,gy,gr,n) in((x-.01,h*.60+.10,.105,11),(x+.135,h*.60+.015,.066,9)):G(b,(gx,gy+.0,z+r*.96),gr,1,'Gold',n,.013)
        y=h+.265;turn(b,'Stem',(x+.03,y,z),[(-.06,.130),(.06,.112),(.15,.120)],.0076,.003);[pane(b,(x+.03+S(a)*.114,y+.065,z+C(a)*.114),(S(a),0,C(a)),.034) for a in(-.8,.35,1.5,3.2)];mcap(b,(x+.03,y+.16,z),.230,.155,'Cap','Spots','Gills',8,5,.16)
        rod(b,'Wood',[V(.03,h+.02,.02),V(.03,h+.42,.05),V(.36,h+.47,.22)],.018,.0062) if 0 else None
        A=V(.545,0,.31);rod(b,'Wood',[A,A+V(0,.50,0)],[.024,.018],.0064);rod(b,'Wood',[A+V(.03,.47,.02),A+V(-.24,.52,.03)],.016,.0060);rod(b,'Wood',[A+V(0,.30,0),A+V(-.13,.49,.015)],.012,.0056);rod(b,'Rope',[A+V(-.225,.50,.03),A+V(-.225,.345,.03)],.005,.0048);b.add(lambda p:boxy(p,A+V(-.225,.315,.03),(.045,.030,.034),6),A+V(-.29,.27,-.02),A+V(-.16,.36,.08),'Iron',.0060,None,.3)
        gem(b,'Teal',(.50,-.01,-.36),(.54,.15,-.39),.036);gem(b,'Teal',(.44,-.01,-.38),(.41,.10,-.42),.028)
    return b
def awning(b,x,z,w,d,y,c1,c2,front=.06):   # a striped cloth roof on four posts with a counter below
    for a,c in((-1,-1),(1,-1),(-1,1),(1,1)):post(b,(x+a*w*.46,0,z+c*d*.44),y-(front if c>0 else -.02),.013)
    f=lambda p,k=0:(lambda u,v:np.maximum(np.maximum(abs(p[...,1]-(y+.035-front*(v+1)*.75-.012*C(u*np.pi*3)))-.011-k,abs(u)*w*.5-w*.54),np.where(p[...,1]<-9,0,abs(v)*d*.5-d*.60)))((p[...,0]-x)/(w*.5),(p[...,2]-z)/(d*.5))*.8
    lo,hi=(x-w*.62,y-front*1.8-.05,z-d*.68),(x+w*.62,y+.08,z+d*.68);b.add(f,lo,hi,c1,.0070,None,.30);b.add(lambda p:np.maximum(f(p,.0045),(abs((((p[...,0]-x)/(w/3)+.5)%1)-.5)-.25)*w/3),lo,hi,c2,.0064,None,.32)
    for i in range(7):q=x+w*.54*(i/3-1)*.93;b.ball((q,y+.030-front*1.72,z+d*.60),(w*.082,.026,.010),c1 if i%2 else c2,(0,0,1),m=12)
    block(b,(x,.075,z+d*.28),(w*.44,.075,d*.12),'Wood',8);block(b,(x,.155,z+d*.28),(w*.49,.012,d*.17),'Trim',8)
def market(l):
    b=Bag();r=[.20,.215,.225][l-1];h=[.40,.48,.52][l-1];x,z=(-.02,-.24);house(b,x,z,r,h,[.42,.45,.48][l-1],[.26,.28,.30][l-1],'Cap2',12,True,l>1)
    if l==1:pane(b,(x,.25,z+r*1.0),(0,0,1),.05)
    # stalls
    L=[(-.16,.20,.46,.26,'Cloth','Cloth2')] if l==1 else [(-.36,.20,.42,.26,'Cloth','Cloth2'),(.36,.17,.42,.26,'Red','Cloth2')]
    for sx,sz,w,d,c1,c2 in L:awning(b,sx,sz,w,d,.30,c1,c2);[crate2(b,(sx+(i-1)*w*.30,.166,sz+d*.27),.042,(('Fruit','Red'),('Leaf',),('Cap2','Gold'))[(i+(sx>0))%3]) for i in range(3)]
    # sign with a coin, barrels
    sx=.33 if l==1 else 0.;sz=.30 if l==1 else .52
    if l==1:post(b,(sx,0,sz),.36,.016,'Wood','Gold');rod(b,'Wood',[V(sx,.33,sz),V(sx+.15,.33,sz)],.011,.0056);[rod(b,'Rope',[V(sx+q,.325,sz),V(sx+q,.285,sz)],.004,.0046) for q in(.045,.125)];b.ball((sx+.085,.225,sz),(.062,.062,.014),'Gold',m=22);b.ball((sx+.085,.225,sz+.012),(.040,.040,.008),'Brass',m=16);keg(b,(.36,.062,.06),.055,.062);crate2(b,(.23,.0,.40),.055,('Fruit','Gold'),.3)
    pebbles(b,[(.10,.47,.05),(.02,.58,.045)] if l==1 else [(0,.12,.05),(.03,.24,.05),(-.02,.36,.05),(.02,.60,.045)]);glows(b,[(-.50,-.18,1.0,'Teal'),(.46,-.24,1.0,'Violet'),(.38,-.36,.7,'Teal')])
    if l>1:keg(b,(.22,.062,-.02) if 0 else (.57,.062,-.05),.052,.062);keg(b,(-.575,.062,-.04),.048,.058);hood(b,(x,.355,z+r*1.15),.13,'Cap3');b.ball((x,h*.90+.02,z+r*1.05),(.060,.060,.014),'Gold',(0,0,1),m=20);b.ball((x,h*.90+.02,z+r*1.05+.013),(.036,.036,.008),'Brass',(0,0,1),m=14)
    if l>1:   # a costume on show
        o=V(.11,0,.42);rod(b,'Wood',[o,o+V(0,.20,0)],.010,.0056);turn(b,'Red',o+V(0,.055,0),[(0,.060),(.04,.050),(.11,.030),(.13,.018)],.0060);mcap(b,o+V(0,.205,0),.062,.042,'Cap4','Spots','Gills',5,2,.17)
    if l>2:
        for s in(-1,1):   # two side caps and strings of lanterns
            X,Z=s*.40,-.27;turn(b,'Stem',(X,0,Z),[(-.02,.120),(.05,.108),(.25,.088),(.36,.098)],.0074,.003);mcap(b,(X,.37,Z),.225,.150,'Cap3' if s>0 else 'Cap4','Spots','Gills',8,7+s,.16);pane(b,(X,.20,Z+.098),(0,0,1),.034)
            A=V(s*.20,h+.0,.10);B2=V(s*.53,.36,.38);Q=[A*(1-t)+B2*t-V(0,.10*4*t*(1-t),0) for t in np.linspace(0,1,13)];rod(b,'Rope',Q,.0045,.0048);[b.ball(Q[i]-V(0,.022,0),(.020,.023,.020),('Glow','Teal','Violet')[(i//3)%3],m=10) for i in(2,5,8,11)];post(b,(s*.545,0,.39),.36,.013,'Wood','Gold')
        y=h+.265;turn(b,'Stem',(x,y,z),[(-.06,.120),(.05,.104),(.12,.112)],.0074,.003);[pane(b,(x+S(a)*.108,y+.05,z+C(a)*.108),(S(a),0,C(a)),.030) for a in(-.9,0,.9)];mcap(b,(x,y+.13,z),.215,.145,'Cap','Spots','Gills',8,9,.16);b.ball((x,y+.30,z),(.030,)*3,'Gold',m=12)
    return b
def yard(l):
    b=Bag();disc(b,'Sand',.60,.016);R=.60
    for i in range(15):   # a fence of pointed posts, open at the front
        a=np.pi/2+.52+i*(2*np.pi-1.04)/14;o=V(C(a)*R,0,S(a)*R);h=.15+.02*(i%2);rod(b,'Wood',[o-V(0,.02,0),o+V(0,h,0),o+V(0,h+.045,0)],[.022,.020,.003],.0060)
    for y in(.06,.115):rod(b,'Rope',[V(C(a)*R,y,S(a)*R) for a in np.linspace(np.pi/2+.52,np.pi/2+2*np.pi-.52,33)],.0075,.0054)
    if l==1:   # a small cap to rest under
        shroom(b,-.24,-.30,.26,.34,'Cap',0,4,(0,1,0),9);turn(b,'Bark',(-.05,0,-.26),[(-.01,.05),(.08,.045)],.0062,.002);turn(b,'Cut',(-.05,.079,-.26),[(0,.043),(.007,.042)],.0058)
    target(b,(.26,.17,-.30),.115,(-.45,0,1));dummy(b,(-.30,0,.14) if l<3 else (-.24,0,.06),1.05,.3);rod(b,'Wood',[V(.36,.0,.08),V(.36,.02,.08)],.03,.006);sword(b,(.36,.02,.10),(.31,.27,.13),1.1);b.ball((.42,.05,.20),(.075,.075,.016),'Red',(.3,.8,.5),m=18);b.ball((.425,.065,.21),(.026,.026,.016),'Gold',(.3,.8,.5),m=12)
    if l>1:
        # pavilion with a weapon rack
        stalk(b,(-.20,0,-.32),.125,.42,.003,.0078);mcap(b,(-.20,.43,-.32),.36,.22,'Cap','Spots','Gills',10,4,.16);X0=.05
        for q in(-1,1):post(b,(X0+q*.13,0,-.42),.24,.014)
        for y in(.10,.21):rod(b,'Wood',[V(X0-.145,y,-.42),V(X0+.145,y,-.42)],.011,.0056)
        for i in range(4):o=V(X0-.09+.06*i,0,-.39);sword(b,o+V(0,.03,.01),o+V(0,.25,-.01),.9) if i%2 else (rod(b,'Wood',[o+V(0,.0,.01),o+V(0,.32,-.02)],.007,.0050),fin(b,'Iron',o+V(0,.31,-.02),o+V(0,.385,-.025),.017,.007,(0,0,1),.6,g=.0050))
        target(b,(.46,.15,-.10),.095,(-1,0,.45));dummy(b,(.02,0,.14) if l<3 else (.10,0,.02),.95,-.4);banner2(b,(-.20,.385,-.18),.12,.17,'Red',lambda u,v:np.minimum(np.hypot(u,v*1.3-.012)-.028,np.maximum(abs(u)-.009,abs(v+.016)-.020)))
        for s in(-1,1):post(b,(s*.29,0,.525),.30,.022,'Stem');shroom(b,s*.29,.525,.080,.02,'Cap3',.29,4+s,(0,1,0),5)
    if l>2:   # a gate, two watchtowers and a drum
        for s in(-1,1):
            X,Z=s*.44,-.40 if s>0 else -.36
            if s<0:X,Z=-.50,-.06
            turn(b,'Stem',(X,0,Z),[(-.02,.095),(.06,.080),(.40,.062),(.56,.070)],.0074,.003);y=.56;b.add(lambda p:np.maximum(np.hypot(p[...,0]-X,p[...,2]-Z)-.125,abs(p[...,1]-y)-.014),(X-.14,y-.03,Z-.14),(X+.14,y+.03,Z+.14),'Wood',.0070,None,.3);[rod(b,'Trim',[V(X+C(a)*.115,y,Z+S(a)*.115),V(X+C(a)*.115,y+.17,Z+S(a)*.115)],.009,.0056) for a in np.arange(6)*1.047];rod(b,'Trim',[V(X+C(a)*.117,y+.065,Z+S(a)*.117) for a in np.linspace(0,2*np.pi,17)],.008,.0054);mcap(b,(X,y+.18,Z),.180,.125,'Cap2' if s>0 else 'Cap4','Spots','Gills',7,8+s,.17);lamp(b,(X,y+.105,Z),.6,.03)
            d=V(-X,0,-Z);d/=np.linalg.norm(d);e=np.cross(d,V(0,1,0));A=V(X,0,Z)+d*.135;[rod(b,'Wood',[A+e*q*.032,A+e*q*.032+V(0,.60,0)-d*.02],.008,.0054) for q in(-1,1)];[rod(b,'Wood',[A-e*.032+V(0,.07+.075*i,0)-d*.02*i/8,A+e*.032+V(0,.07+.075*i,0)-d*.02*i/8],.0065,.0050) for i in range(7)]
        rod(b,'Wood',[V(-.36,.40,.525),V(0,.435,.525),V(.36,.40,.525)],.020,.0062);sword(b,(-.11,.355,.555),(.10,.545,.555),1.25);sword(b,(.11,.355,.555),(-.10,.545,.555),1.25);b.ball((0,.445,.550),(.066,.066,.018),'Red',m=20);b.ball((0,.445,.566),(.026,.026,.014),'Gold',m=12)
        for s in(-1,1):rod(b,'Stem',[V(s*.29,.30,.525),V(s*.29,.40,.525)],.022,.006)
        turn(b,'Red',(.30,0,.24),[(0,.070),(.05,.078),(.10,.078),(.14,.070)],.0066) if 0 else None;keg(b,(.40,.055,.31),.050,.055);b.ball((.40,.112,.31),(.047,.047,.010),'White',(0,1,0),m=16)
    return b
def snail(b,o,s):   # a golden snail that looks toward +z
    o=V(*o);Z=lambda x,y,z:o+V(z,y,x)*s   # sculpted along +x, then turned
    b.add(lambda p:sm(.045*s,cone(p,Z(-.30,.035,0),Z(-.05,.050,0),.020*s,.062*s),cone(p,Z(-.05,.050,0),Z(.16,.055,0),.062*s,.066*s),cone(p,Z(.16,.055,0),Z(.235,.17,0),.062*s,.048*s),ell(p,Z(.250,.200,0),(.052*s,.050*s,.056*s))),o+V(-.09,-.03,-.34)*s,o+V(.09,.28,.33)*s,'Gold',.0076,None,.28)
    c=Z(-.055,.205,0);Q=[];R=[]
    for t in np.linspace(0,1,44):a=-1.9-t*4.2*np.pi;r=.125*s*np.exp(-2.05*t);Q.append(c+V(0,S(a)*-r,-C(a)*r));R.append(.070*s*np.exp(-1.75*t))
    b.add(lambda p:sm(.003,*[cone(p*V(.80,1,1),x*V(.80,1,1),y*V(.80,1,1),r0,r1) for x,y,r0,r1 in zip(Q[:-1],Q[1:],R[:-1],R[1:])]),c-V(.13,.21,.21)*s,c+V(.13,.21,.21)*s,'Shell2',.0078,None,.28)
    for q in(-1,1):rod(b,'Gold',[Z(.255,.23,.022*q),Z(.275,.30,.045*q)],[.013*s,.010*s],.0056);b.ball(Z(.278,.312,.047*q),(.020*s,)*3,'White',m=12);b.ball(Z(.292,.314,.049*q),(.010*s,.012*s,.008*s),'Dark',(0,0,1),m=8);rod(b,'Gold',[q0+V(q*r/.80*.93,0,0) for q0,r in zip(Q,R)],[r*.22+.003 for r in R],.0056)
def mon(l):
    b=Bag();y=0
    for i in range(l+1):   # round steps
        r=.56-.105*i+(.0 if l<3 else .02);h=.075;b.add(lambda p:np.maximum(np.hypot(p[...,0],p[...,2])-r+.006*np.clip(1-abs(S(np.arctan2(p[...,2],p[...,0])*(9-i)))*9,0,1),abs(p[...,1]-y-h/2)-h/2),(-r-.02,y-.01,-r-.02),(r+.02,y+h+.01,r+.02),('Stone','Stone2')[i%2],.0086,None,.28);rod(b,'Moss' if i%2==0 else 'Gold',[V(C(a)*(r-.004),y+h-.006,S(a)*(r-.004)) for a in np.linspace(0,2*np.pi,35)],.010,.0062);y+=h
    if l==1:   # a glowing mushroom on a stone
        turn(b,'Stem',(0,y,0),[(-.02,.085),(.05,.070),(.20,.050),(.30,.060)],.0074,.003);mcap(b,(0,y+.31,0),.215,.155,'Teal','White','Gills',8,4,.15);[shroom(b,x,z,.085,.09,c,y,3) for x,z,c in((.15,.09,'Violet'),(-.14,.12,'Teal'))]
    else:
        s=1.25 if l==2 else 1.45;turn(b,'Stone2',(0,y,0),[(0,.21),(.04,.19),(.12,.185),(.13,.215),(.17,.215)],.0080,.003);b.ball((0,y+.085,.190),(.050,.050,.012),'Gold',m=16);y+=.165;snail(b,(0,y,-.02),s)
    n=4 if l>1 else 0
    for i in range(n):a=i*np.pi/2+np.pi/4;o=V(C(a)*(.50),0,S(a)*(.50));turn(b,'Stem',o,[(-.01,.040),(.03,.034),(.20+.05*l,.028),(.22+.05*l,.034)],.0062,.002);mcap(b,o+V(0,.225+.05*l,0),.085,.055,'Cap' if i%2 else 'Cap2','Spots','Gills',5,3+i,.17);b.ball(o+V(-C(a)*.0,.17+.05*l,0)+V(-C(a)*.040,0,-S(a)*.040),(.020,)*3,'Glow',m=10)
    if l==3:   # a giant crystal mushroom shades the snail
        for i in range(5):a=np.pi*1.5+(i-2)*.42;q=.27;gem(b,('Teal','Violet')[i%2],(C(a)*q,.20,S(a)*q),(C(a)*(q+.09),.62+.22*(2-abs(i-2)),S(a)*(q+.09)),.052-.004*abs(i-2))
        k=V(0,y+.310,.335);rod(b,'Brass',[k+V(C(a)*.050,0,S(a)*.050) for a in np.linspace(0,2*np.pi,21)],.013,.0056);[(rod(b,'Brass',[k+V(C(a)*.050,0,S(a)*.050),k+V(C(a)*.060,.052,S(a)*.060)],[.013,.004],.0054),b.ball(k+V(C(a)*.061,.058,S(a)*.061),(.011,)*3,'Red',m=8)) for a in np.arange(6)*1.047]
    glows(b,[(.60,.10,.8,'Teal'),(-.60,.05,.8,'Violet')] if l<3 else []);pebbles(b,[(.03,.60,.045)]);return b
BUILDS=[('hall','Elder Mushroom',hall,N,('wizard',.16,.52)),('work','Workshop',work,N,('starter',.10,.44)),('market','Market',market,N,('starter',.30,.52)),('yard','Training yard',yard,N,('starter',.05,.34)),('mon','Monument',mon,{**N,'Shell2':'#f7d071'},('starter',.36,.56))]
if __name__=='__main__':publish_builds(BUILDS,'mushroom')
